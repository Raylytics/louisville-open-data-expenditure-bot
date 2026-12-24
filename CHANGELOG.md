# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Entries are generated from Conventional Commits by [git-cliff](https://git-cliff.org).


## [1.1.1] - 2026-12-24

### Fixed

- **release:** Cut releases through a PR and flag unreleased deploys (#32) ([9535dd5](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/9535dd5bcb9d52cf5863e4ef4951335c5854ce75))
- **agent:** Count ARPA money booked under Grant Fund cost centers (#33) ([5a9e5bf](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/5a9e5bfad4580d50c4b1376a2432a9da99bfa268))
- **agent:** Give the prompt's data dictionary the eras the data has (#40) ([eda5fa0](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/eda5fa059e4b8a55b9eef12066c94098fa4884e4))
- **grounding:** Count a thin search over the values it matched (#34) ([dfb867f](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/dfb867f33dcef1399bdd5a7ee6095b75319c5b24))
- **grounding:** Look leads up as whole-word names, not topics (#39) ([fd361a7](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/fd361a75a876edbc7f4c106800437a9c719e3cdb))
- **data:** Format capital project allocations as dollars (#41) ([d1504b5](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/d1504b5f2f279a949aec642c11dce55ac6012a71))
- **infra:** Refuse untracked image files and unpreviewed data (#42) ([449877b](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/449877bba266241b388b0782f5ff035873966f0d))
- **release:** Match change types the way git-cliff does (#37) ([307b926](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/307b9261a1590094f06d358f43c0d150580b6b66))
- **release:** Read CHANGELOG.md once in release.sh tag (#38) ([d567344](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/d56734449a7d16b5cdac7aae82e4cd572218be98))
- **agent:** Confine generated SQL and the request history (#43) ([b30ed63](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/b30ed6320a701fa043ea328873a888caec00d21c))

[1.1.1]: https://github.com/Raylytics/louisville-open-data-expenditure-bot/compare/v1.1.0...v1.1.1

## [1.1.0] - 2026-12-18

### Added

- **api:** Answer-id report email, health provider, /static edge cache ([c984995](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/c9849954f73020f58c0d8229117381b41c737ddd))
- **eval:** Add the review judge, weekly report and golden drafts (#15) ([1e8eebe](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/1e8eebe90289f19adefb8c738504aaccf3d3b011))
- **grounding:** Look under related names when a name finds nothing (#18) ([f48873f](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/f48873ffd70d0737231d498b7896b61ac162e918))

### Fixed

- **eval:** Tell the judge which periods were in progress (#17) ([fdc2e22](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/fdc2e22ad056375ff40790706acba50410766c6d))
- **grounding:** Add up ORed name variants before judging a thin search (#19) ([4663de1](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/4663de1d160bd0eb0ba7c4d21fa284a832c28502))
- **eval:** Accept a caveat on a year that just closed (#20) ([95a48d0](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/95a48d0e65a4e3b4c009b98713be1be82685a8cf))
- **grounding:** Judge a thin search from the parsed WHERE tree (#21) ([89a8dd8](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/89a8dd81b5f14b5e910bffb9dbc40649a45a400c))
- **grounding:** Read a name wrapped in LOWER/UPPER/TRIM as a name (#22) ([2222786](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/22227862ea9213027afac78741a274c71d376695))
- **infra:** Wait for DynamoDB Local before creating preview tables (#23) ([ca3c7ac](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/ca3c7ac7a8c55263eaa1923278bf201b4d79bbee))
- **infra:** Run deploy.sh with the repo venv's python3 (#24) ([bdb64c3](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/bdb64c3372a0298a3aa71bdf42a112ca22ecd718))
- **infra:** Refresh the deployed commit's data, never unpreviewed main (#25) ([99e8524](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/99e85243ff0725f203970573de3c790a61a2c3af))
- **agent:** Keep totals in the cells and name the latest year (#27) ([944bfa7](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/944bfa7666a06fb442349e0665ffa0313dd6fafe))
- **agent:** Name no table's column in the overall-total template (#29) ([1cb95b5](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/1cb95b59eb958f5f3abb95c61aa9ef562863ced7))

### Changed

- **data:** Pull ArcGIS layers in 32,000-row pages (#14) ([4e6787a](https://github.com/Raylytics/louisville-open-data-expenditure-bot/commit/4e6787a91a0df39dca26401b819e9c368dbb6e72))

[1.1.0]: https://github.com/Raylytics/louisville-open-data-expenditure-bot/compare/v1.0.0...v1.1.0

## [1.0.0] - 2026-10-28

First tagged release. Lou has been in production at https://louisville.raylytics.io since 2026-09-23 (AWS Lambda behind CloudFront) after a self-hosted Docker run; this version marks the state of the 425-commit history on 2026-10-28, when the repo adopted the Raylytics Version Control Standard. Earlier work landed without Conventional Commit subjects, so nothing from before this date is listed; from here on every entry is generated from the commits.

[1.0.0]: https://github.com/Raylytics/louisville-open-data-expenditure-bot/releases/tag/v1.0.0
