# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Entries are generated from Conventional Commits by [git-cliff](https://git-cliff.org).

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
