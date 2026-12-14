# Changelog

## [2026.12.1] - 2026-12-14

### Changed

- Convert README (English and Vietnamese) to Markdown because PyPI stops rendering reStructuredText.

## [2026.12.0] - 2026-12-09

### Fixed

- Preserve the best legacy ward source in name searches.
- Keep data in JSON in sync with Python one.

## [2026.9.0] - 2026-09-20

### Changed

- Upgrade Quảng Ninh, Bắc Ninh and Đồng Nai.

## [2026.3.0] - 2026-03-28

### Added

- Support for narrowing down ward searches by province (contemporary class), by district / province (legacy class).
  This narrowing is also applied for legacy `District` class.

### Fixed

- Fix a case where searching for "tan h" got nothing.

## [2026.2.3] - 2026-02-21

### Fixed

- Fix the rule of stripping division type prefix when searching.

## [2026.2.2] - 2026-02-21

### Fixed

- Fix the apostrophes in the scraped data.
- Fix the matching rule for searching.

## [2026.2.0] - 2026-02-21

### Changed

- Support pre-2025 data.

## [2026.1.0] - 2026-01-07

### Changed

- Use official data from https://danhmuchanhchinh.nso.gov.vn/

## [2025.10.1] - 2025-10-18

### Fixed
- Fix name for these wards: 6172, 6187, 16609, 23954, 29857.

## [2025.8.1] - 2025-08-09

### Changed
- Use new data after the rearrangement of July 2025, where district level is dropped.
- Switch to date-base version.
- No longer represent `Province`, `Ward` types as `enum`. We instead have `Province`, `Ward` as dataclasses,
and use `ProvinceCode`, `WardCode` as enum to define valid data.

## [0.6.0] - 2025-01-04

### Changed
- Update data with the form of new towns.


[2026.12.1]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2026.12.1
[2026.12.0]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2026.12.0
[2026.9.0]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2026.9.0
[2026.3.0]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2026.3.0
[2026.2.3]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2026.2.3
[2026.2.2]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2026.2.2
[2026.2.0]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2026.2.0
[2026.1.0]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2026.01.0
[2025.10.1]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2025.10.1
[2025.8.1]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v2025.8.1
[0.6.0]: https://github.com/sunshine-tech/VietnamProvinces/releases/tag/v0.6.0
