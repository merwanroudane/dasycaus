# Installation and Testing Guide for DASYCAUS v1.0.1

## Quick Installation

```bash
# From the package directory
cd dasycaus_v1.0.1
pip install -e .

# Or install directly
pip install .
```

## Verify Installation

```python
import dasycaus as dc

# Check version
print(f"DASYCAUS version: {dc.__version__}")
# Should print: 1.0.1

# Check available functions
print("\nAvailable functions:")
print(dc.__all__)

# Verify diagnostic tests are available
from dasycaus import (
    doornik_hansen_test,
    multivariate_arch_test,
    multivariate_autocorrelation_test
)
print("\n✓ Diagnostic tests imported successfully!")
```

## Quick Test

```python
import numpy as np
import dasycaus as dc

# Generate synthetic data
np.random.seed(42)
T, n = 50, 2
data = np.cumsum(np.random.randn(T, n), axis=0)

# Run a quick test with reduced bootstrap sims
results = dc.asymmetric_causality_test(
    data=data,
    maxlags=2,
    bootstrap_sims=100,  # Reduced for quick test
    component='positive'
)

print("\n✓ Causality test completed successfully!")
print(f"Test statistic: {results['test_statistic']:.4f}")
print(f"Optimal lag: {results['optimal_lag']}")
print(f"Critical values: {results['critical_values']}")
```

## Full Test with Diagnostics

```python
import numpy as np
from dasycaus import (
    asymmetric_causality_test,
    run_all_diagnostics,
    print_diagnostic_results
)

# Synthetic data
np.random.seed(42)
T = 100
data = np.cumsum(np.random.randn(T, 2), axis=0)

# Run causality test
results = asymmetric_causality_test(
    data=data,
    maxlags=4,
    bootstrap_sims=1000,  # Use 1000 for testing, 10000 for production
    component='positive'
)

print("Causality Test Results:")
print(f"  Test statistic: {results['test_statistic']:.4f}")
print(f"  Optimal lag: {results['optimal_lag']}")

# Generate some residuals for diagnostic testing
# (In practice, extract these from your VAR model)
residuals = np.random.randn(T-4, 2)  # Simplified example

# Run diagnostic tests
diagnostics = run_all_diagnostics(residuals, arch_lags=1)
print("\nDiagnostic Tests:")
print_diagnostic_results(diagnostics)
```

## Common Issues and Solutions

### Issue 1: Import Error
```
ImportError: cannot import name 'doornik_hansen_test'
```
**Solution**: Make sure you have v1.0.1 installed
```bash
pip install --upgrade --force-reinstall .
```

### Issue 2: Slow Performance
```
Tests taking too long to run
```
**Solution**: Reduce bootstrap simulations for development
```python
results = dc.asymmetric_causality_test(
    data=data,
    maxlags=4,
    bootstrap_sims=1000,  # Instead of 10000
    component='positive'
)
```

### Issue 3: Numerical Issues
```
LinAlgError: Singular matrix
```
**Solution**: Check your data for:
- Insufficient observations
- Perfect collinearity
- All zeros in a column

## Performance Benchmarks

With default settings (bootstrap_sims=10000):
- Small dataset (T=50): ~10-20 seconds
- Medium dataset (T=100): ~20-40 seconds
- Large dataset (T=500): ~1-2 minutes

With bootstrap_sims=1000:
- Small dataset (T=50): ~1-2 seconds
- Medium dataset (T=100): ~2-4 seconds
- Large dataset (T=500): ~10-20 seconds

## Next Steps

1. Read the full documentation in README.md
2. Check CHANGELOG.md for all changes
3. Review VERSION_1.0.1_SUMMARY.md for migration guide
4. See examples/ directory for complete examples
5. Run tests: `pytest tests/` (if pytest installed)

## Support

If you encounter issues:
1. Check this guide
2. Review the examples
3. Open an issue on GitHub
4. Contact: merwanroudane920@gmail.com
