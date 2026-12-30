# Changelog

## [0.4.1](https://github.com/clevercanary/hca-ingest-tools/compare/hca-smart-sync-v0.4.0...hca-smart-sync-v0.4.1) (2026-12-30)


### Bug Fixes

* **smart-sync:** add `latin-cells-v1` to the atlas map, under `genetic-diversity` ([#77](https://github.com/clevercanary/hca-ingest-tools/issues/77)) ([9bca461](https://github.com/clevercanary/hca-ingest-tools/commit/9bca461a9955e04dba3deccecf29ee6adb2960d6))


### Documentation

* **smart-sync:** make `smart-sync/README.md` the one user document, with install, upgrade, commands and troubleshooting ([#80](https://github.com/clevercanary/hca-ingest-tools/issues/80)) ([ddcd41d](https://github.com/clevercanary/hca-ingest-tools/commit/ddcd41d3a44cac39eabed4327526cae71de2c0d1))
* **smart-sync:** remove the step count from "How an upload works" in the README ([#88](https://github.com/clevercanary/hca-ingest-tools/issues/88)) ([2bda623](https://github.com/clevercanary/hca-ingest-tools/commit/2bda623d7f98e07f75d1bd16efcd690f22cf8173))


### Code Refactoring

* **smart-sync:** remove the settings and methods that no code uses from the `config` module ([#82](https://github.com/clevercanary/hca-ingest-tools/issues/82)) ([18701b7](https://github.com/clevercanary/hca-ingest-tools/commit/18701b71c72662dc62d9837cf15e2559ecd38055))


### Build System

* **smart-sync:** migrate from Poetry to uv ([#67](https://github.com/clevercanary/hca-ingest-tools/issues/67)) ([855bd4e](https://github.com/clevercanary/hca-ingest-tools/commit/855bd4eb3644e91b13f5885e5f51120063683e47))
* **smart-sync:** remove Black, `pytest-asyncio` and `pytest-xdist`, which nothing uses ([#86](https://github.com/clevercanary/hca-ingest-tools/issues/86)) ([66fce10](https://github.com/clevercanary/hca-ingest-tools/commit/66fce10241d86a6a7d9061bd0cdd3db79fe46b86))


### Continuous Integration

* measure `smart-sync` test coverage with a floor, and check changed lines with diff-cover ([#99](https://github.com/clevercanary/hca-ingest-tools/issues/99)) ([be92dba](https://github.com/clevercanary/hca-ingest-tools/commit/be92dba306114ec4105f68f57202c25bf6e5a1f9))

## [0.4.0](https://github.com/clevercanary/hca-ingest-tools/compare/hca-smart-sync-v0.3.0...hca-smart-sync-v0.4.0) (2025-12-01)


### Features

* limit to known atlas names and derive bionetwork from mapping ([#27](https://github.com/clevercanary/hca-ingest-tools/issues/27)) ([#28](https://github.com/clevercanary/hca-ingest-tools/issues/28)) ([89d7b4a](https://github.com/clevercanary/hca-ingest-tools/commit/89d7b4a3ff873ff9def2cd803f9f02f525eb0593))

## [0.3.0](https://github.com/clevercanary/hca-ingest-tools/compare/hca-smart-sync-v0.2.3...hca-smart-sync-v0.3.0) (2025-10-12)


### Features

* add --version command ([#20](https://github.com/clevercanary/hca-ingest-tools/issues/20)) ([#21](https://github.com/clevercanary/hca-ingest-tools/issues/21)) ([43af8c0](https://github.com/clevercanary/hca-ingest-tools/commit/43af8c09a3ad1505620c09927979c45f1fc57f69))
* add config store for profile and atlas ([#26](https://github.com/clevercanary/hca-ingest-tools/issues/26)) ([90c919d](https://github.com/clevercanary/hca-ingest-tools/commit/90c919de582db7b2afbd3a6bd057f198699ef3a8))


### Code Refactoring

* convert folder to argument from flag ([#22](https://github.com/clevercanary/hca-ingest-tools/issues/22)) ([#24](https://github.com/clevercanary/hca-ingest-tools/issues/24)) ([ab151e0](https://github.com/clevercanary/hca-ingest-tools/commit/ab151e07d9414a56ef24d0cb47df657319618d61))

## [0.2.3](https://github.com/clevercanary/hca-ingest-tools/compare/hca-smart-sync-v0.2.2...hca-smart-sync-v0.2.3) (2025-10-07)


### Bug Fixes

* don't crash on launch with no args and switch to explicit commands ([#18](https://github.com/clevercanary/hca-ingest-tools/issues/18)) ([2fe8b47](https://github.com/clevercanary/hca-ingest-tools/commit/2fe8b472da06c54b5a3aaf0008effb7bb1a87ca0))

## [0.2.2](https://github.com/clevercanary/hca-ingest-tools/compare/hca-smart-sync-v0.2.1...hca-smart-sync-v0.2.2) (2025-09-22)


### Bug Fixes

* update release please action version ([#13](https://github.com/clevercanary/hca-ingest-tools/issues/13)) ([#14](https://github.com/clevercanary/hca-ingest-tools/issues/14)) ([9c8211f](https://github.com/clevercanary/hca-ingest-tools/commit/9c8211f242c2e986759889c398c9536d2c7ce3b7))


### Chores

* use latest v1 pypi publishing workflow ([#8](https://github.com/clevercanary/hca-ingest-tools/issues/8)) ([#12](https://github.com/clevercanary/hca-ingest-tools/issues/12)) ([fca7ab6](https://github.com/clevercanary/hca-ingest-tools/commit/fca7ab68b8621101e6608ed80e27e049324e590f))

## [0.2.1](https://github.com/clevercanary/hca-ingest-tools/compare/hca-smart-sync-v0.2.0...hca-smart-sync-v0.2.1) (2025-09-21)


### Bug Fixes

* specify recent twine version in publish workflow ([#8](https://github.com/clevercanary/hca-ingest-tools/issues/8)) ([#10](https://github.com/clevercanary/hca-ingest-tools/issues/10)) ([8593f40](https://github.com/clevercanary/hca-ingest-tools/commit/8593f40d1c4cfe149685fa7cb49c648cbdc4f238))

## [0.2.0](https://github.com/clevercanary/hca-ingest-tools/compare/hca-smart-sync-v0.1.0...hca-smart-sync-v0.2.0) (2025-09-21)


### Features

* add publishing and test run workflows ([#5](https://github.com/clevercanary/hca-ingest-tools/issues/5)) ([0da707b](https://github.com/clevercanary/hca-ingest-tools/commit/0da707bcbbbc6e759472445e26cd4bbdf6a5aec9))
* add publishing and test run workflows ([#5](https://github.com/clevercanary/hca-ingest-tools/issues/5)) ([0da707b](https://github.com/clevercanary/hca-ingest-tools/commit/0da707bcbbbc6e759472445e26cd4bbdf6a5aec9))


### Bug Fixes

* correct ruff errors ([#5](https://github.com/clevercanary/hca-ingest-tools/issues/5)) ([89fc582](https://github.com/clevercanary/hca-ingest-tools/commit/89fc5822caca19fdfeccae70c7486a52d187da90))
* strip ANSI colors in test assertions ([#5](https://github.com/clevercanary/hca-ingest-tools/issues/5)) ([92c9e4c](https://github.com/clevercanary/hca-ingest-tools/commit/92c9e4ce2d2a1b44eebaaf3a39091515fb295f4b))
