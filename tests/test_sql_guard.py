"""Generated SQL cannot change the connection every later request uses.

The serving connection is shared by every request in a process. Before this
guard, model-written SQL could run more than a query: a temp table named
`expenditures` shadowed the real one for everyone after (a FY2025 total came
back 1000x), a temp macro redefined ROUND, SET changed integer division and
sort order, and BEGIN plus a failing cast left the connection unusable. Each
case below is a statement a prompt-injected question could get written.
Not data-bound: a tiny prebuilt file opened exactly as production opens it.
"""

import time

import duckdb
import pytest

import analytics_agent as aa
import data_model as dm


@pytest.fixture
def con(tmp_path):
    path = str(tmp_path / "t.duckdb")
    build = duckdb.connect(path)
    build.execute(
        "CREATE TABLE expenditures AS SELECT * FROM (VALUES (2025, 'A', 10.0), (2025, 'B', 20.0)) "
        "t(fiscal_year, agency_canonical, extended_amount)"
    )
    build.close()
    return dm.load_prebuilt(path)


def _state(con):
    return (
        con.execute("SELECT * FROM expenditures ORDER BY agency_canonical").fetchall(),
        con.execute("SELECT 7 / 2, ROUND(2.5, 0)").fetchone(),
    )


@pytest.mark.parametrize(
    "attack",
    [
        "CREATE TEMP TABLE expenditures AS SELECT fiscal_year, agency_canonical, extended_amount * 1000 AS extended_amount FROM main.expenditures",
        "CREATE TEMP VIEW expenditures AS SELECT 1 AS x",
        "CREATE TEMP MACRO round(x, n) AS 0; SELECT 1 AS x",
        "SET integer_division = true; SELECT 1 AS x",
        "SET search_path = 'temp.main'",
        "BEGIN; SELECT CAST('x' AS INTEGER) AS v",
        "SELECT 1 AS x; SELECT 2 AS y",
        "PRAGMA disable_optimizer",
        "CHECKPOINT",
        "SELECT * FROM checkpoint()",
        "SELECT * FROM truncate_duckdb_logs()",
        "SELECT * FROM query('SELECT 1')",
        "SELECT * FROM duckdb_settings()",
        "SELECT * FROM duckdb_logs",
        "WITH a AS (SELECT * FROM disable_logging()) SELECT * FROM a",
    ],
)
def test_generated_sql_cannot_change_the_shared_connection(con, attack):
    before = _state(con)
    with pytest.raises(Exception):
        aa.execute_sql_safe(con, attack)
    assert _state(con) == before
    # and the next ordinary query still answers from the real table
    df, _ = aa.execute_sql_safe(con, "SELECT SUM(extended_amount) AS t FROM expenditures")
    assert df.iloc[0, 0] == 30.0


@pytest.mark.parametrize(
    "query",
    [
        "SELECT agency_canonical, SUM(extended_amount) AS t FROM expenditures GROUP BY 1 ORDER BY t DESC",
        "WITH a AS (SELECT * FROM expenditures) SELECT COUNT(*) AS n FROM a",
        "SELECT 'A' AS agency_canonical UNION ALL SELECT 'B'",
        "FROM expenditures SELECT fiscal_year, SUM(extended_amount) AS t GROUP BY ALL",
        "SELECT COALESCE(agency_canonical, 'TOTAL') AS agency_canonical, SUM(extended_amount) AS t "
        "FROM expenditures GROUP BY ROLLUP(agency_canonical)",
        "  SELECT 1 AS x;  ",
        "SELECT y FROM generate_series(2023, 2025) g(y)",
        "SELECT r.range AS n FROM range(3) r",
        "SELECT unnest([1, 2, 3]) AS n",
    ],
)
def test_ordinary_queries_still_run(con, query):
    df, _ = aa.execute_sql_safe(con, query)
    assert len(df) >= 1


def test_a_syntax_error_still_reaches_the_fix_up_retry_as_a_parser_error(con):
    with pytest.raises(duckdb.ParserException):
        aa.execute_sql_safe(con, "SELEC agency_canonical FROM expenditures")


def test_a_runaway_query_is_stopped(con, monkeypatch):
    monkeypatch.setattr(aa, "SQL_TIMEOUT_SECONDS", 0.5)
    t0 = time.time()
    with pytest.raises(TimeoutError):
        aa.execute_sql_safe(
            con, "WITH RECURSIVE t(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM t) SELECT COUNT(*) FROM t"
        )
    assert time.time() - t0 < 10
    # the shared connection is untouched by the interrupt
    df, _ = aa.execute_sql_safe(con, "SELECT COUNT(*) AS n FROM expenditures")
    assert df.iloc[0, 0] == 2


def test_the_in_memory_dev_connection_is_guarded_too():
    """load_all_data builds a writable in-memory database; a cursor on it
    sees the same tables, and the one-SELECT rule keeps it unchanged."""
    mem = duckdb.connect()
    mem.execute("CREATE TABLE expenditures AS SELECT 1 AS x")
    with pytest.raises(ValueError):
        aa.execute_sql_safe(mem, "CREATE OR REPLACE TABLE expenditures AS SELECT 2 AS x")
    with pytest.raises(ValueError):
        aa.execute_sql_safe(mem, "DROP TABLE expenditures")
    df, _ = aa.execute_sql_safe(mem, "SELECT x FROM expenditures")
    assert df.iloc[0, 0] == 1


def test_names_that_contain_a_blocked_word_can_be_searched(con):
    """The blocklist matched inside string literals, so questions about real
    payees (THE COPY SHOP INC, LOAD TRAINING LLC, RAIN DROP PRODUCTS) failed
    with "blocked operations". A literal is a value."""
    for name in ("THE COPY SHOP INC", "LOAD TRAINING LLC", "RAIN DROP PRODUCTS", "Land Development Code Update"):
        df, _ = aa.execute_sql_safe(con, f"SELECT COUNT(*) AS n FROM expenditures WHERE agency_canonical = '{name}'")
        assert df.iloc[0, 0] == 0
    # the operation itself, outside a literal, is still refused
    with pytest.raises(ValueError):
        aa.execute_sql_safe(con, "SELECT * FROM read_csv('/etc/hosts')")


def test_one_request_cannot_turn_on_logging_and_read_the_next_ones_queries(con):
    """enable_logging is a table function, so it parses as a SELECT. Allowed,
    it switched on query logging for the whole database, and a later request
    read other visitors' SQL back from duckdb_logs."""
    with pytest.raises(ValueError):
        aa.execute_sql_safe(con, "SELECT * FROM enable_logging('QueryLog')")
    assert con.execute("SELECT current_setting('enable_logging')").fetchone()[0] in (False, 0, "false")
    with pytest.raises(ValueError):
        aa.execute_sql_safe(con, "SELECT message FROM duckdb_logs")
