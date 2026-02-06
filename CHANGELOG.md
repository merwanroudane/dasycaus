# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.1] - 2026-02-06

### 🚨 Breaking Changes

#### Changed Default Parameters
- **Bootstrap simulations**: Default changed from 1000 to **10,000** to match paper recommendation (Hatemi-J, 2021, page 9)
  - **Impact**: Tests will take ~10x longer by default
  - **Migration**: Explicitly set `bootstrap_sims=1000` for faster (but less accurate) results
  
- **Trend inclusion**: Default `include_trend` changed from `True` to **`False`** in asymmetric causality tests
  - **Impact**: Results will differ from v1.0.0 for asymmetric tests
  - **Reason**: Matches GAUSS reference implementation (lines 143-144)
  - **Migration**: Set `include_trend=True` explicitly to restore v1.0.0 behavior

### Added

#### New Diagnostics Module
- **Doornik-Hansen Multivariate Normality Test** (2008)
- **Multivariate ARCH Test** (Hacker-Hatemi-J, 2005)
- **Multivariate Autocorrelation Test** (Hatemi-J, 2004)
- `run_all_diagnostics()` and `print_diagnostic_results()` convenience functions

### Fixed
- Variance-covariance matrix calculation now matches GAUSS exactly
- Documentation improvements

---

## [1.0.0] - 2026-02-05
Initial release with core functionality.
