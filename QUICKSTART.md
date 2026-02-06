# DASYCAUS: Quick Start Guide

## Installation

### Option 1: Direct Installation (after unzipping)

```bash
# Navigate to the package directory
cd dasycaus

# Install in development mode
pip install -e .

# Or install with all features
pip install -e ".[full]"
```

### Option 2: From GitHub (when available)

```bash
pip install git+https://github.com/merwanroudane/dasycaus.git
```

## Quick Test

After installation, verify everything works:

```bash
# Run tests
pytest tests/ -v

# Run examples
cd examples
python example_usage.py
```

## 5-Minute Tutorial

### 1. Import the library

```python
import numpy as np
from dasycaus import dynamic_asymmetric_causality_test
from dasycaus.utils import plot_dynamic_causality
```

### 2. Load your data

```python
# Your data should be a (T x 2) matrix
# Column 1: dependent variable (effect)
# Column 2: independent variable (cause)
data = np.loadtxt('your_data.txt')

# Or create sample data
np.random.seed(42)
T = 50
x1 = np.cumsum(np.random.normal(0, 1, T))
x2 = np.cumsum(np.random.normal(0, 1, T))
data = np.column_stack([x1, x2])
```

### 3. Run the test

```python
# Test positive asymmetric causality
results = dynamic_asymmetric_causality_test(
    data=data,
    maxlags=4,
    component='positive',
    bootstrap_sims=1000,
    subsample_method='recursive'
)
```

### 4. Visualize results

```python
plot_dynamic_causality(
    results,
    significance_level=0.05,
    save_path='results.png'
)
```

### 5. Interpret results

```python
from dasycaus.utils import create_summary_table

print(create_summary_table(results))
```

## Data Format

Your data file should look like this:

```
# Optional header (use skiprows=1 to skip)
10.5  8.3
10.7  8.5
10.6  8.4
...
```

Or comma-separated:

```
10.5,8.3
10.7,8.5
10.6,8.4
...
```

## Common Use Cases

### Case 1: Oil Prices → Stock Market

```python
# Load data (log of prices)
data = np.loadtxt('oil_stock_data.txt')

# Test if oil increases cause stock increases
results = dynamic_asymmetric_causality_test(
    data=data,
    maxlags=4,
    component='positive',
    bootstrap_sims=1000
)
```

### Case 2: Interest Rates → Exchange Rates

```python
data = np.loadtxt('interest_exchange_data.txt')

# Test both directions
results_pos = dynamic_asymmetric_causality_test(
    data=data,
    component='positive',
    maxlags=6
)

results_neg = dynamic_asymmetric_causality_test(
    data=data,
    component='negative',
    maxlags=6
)
```

### Case 3: GDP → Unemployment

```python
data = np.loadtxt('gdp_unemployment_data.txt')

# Comprehensive analysis
from examples.comprehensive_analysis import analyze_causality_comprehensive

analyze_causality_comprehensive(
    data,
    var_names=['Unemployment', 'GDP'],
    maxlags=8
)
```

## Key Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `maxlags` | Maximum lag order to consider | Required |
| `component` | 'positive' or 'negative' for asymmetric tests | 'positive' |
| `integration_order` | 0=stationary, 1=I(1), 2=I(2) | 1 |
| `info_criterion` | 'aic', 'aicc', 'sbc', 'hqc', 'hjc' | 'hjc' |
| `bootstrap_sims` | Number of bootstrap simulations | 1000 |
| `subsample_method` | 'recursive' or 'rolling' | 'recursive' |
| `significance_levels` | List of α levels to test | [0.05, 0.10] |

## Interpreting Results

### Test Ratio (TVpCV)

- **TVpCV > 1**: Reject null hypothesis (causality detected)
- **TVpCV < 1**: Do not reject (no causality)

### Example Output

```
Dynamic Causality Test Summary
========================================
Significance Level: 0.05
  Number of Subsamples: 20
  Number of Rejections: 8
  Rejection Rate: 40.00%
  Rejection at subsamples: [10, 11, 12, 13, 14, 15, 16, 17]
```

This means causality was detected in subsamples 10-17, indicating time-varying causality that emerged later in the sample period.

## Troubleshooting

### "Sample size too small"

Increase your sample size or reduce `maxlags`.

### "Singular matrix"

Your data may have perfect collinearity. Check for:
- Duplicate columns
- Linear combinations
- Too many lags for sample size

### "No causality detected"

This could mean:
- No true causal relationship
- Sample size too small
- Wrong lag order
- Try asymmetric tests instead

## Getting Help

1. Check the [README.md](README.md) for detailed documentation
2. See [examples/](examples/) for more code examples
3. Open an issue on GitHub
4. Contact: merwanroudane920@gmail.com

## Next Steps

1. Read the full [README.md](README.md)
2. Explore [examples/example_usage.py](examples/example_usage.py)
3. Try [examples/comprehensive_analysis.py](examples/comprehensive_analysis.py)
4. Check the paper: Hatemi-J (2021), arXiv:2106.07612

## Citation

```bibtex
@software{roudane2024dasycaus,
  author = {Roudane, Merwan},
  title = {DASYCAUS: Dynamic Asymmetric Causality Tests in Python},
  year = {2024},
  url = {https://github.com/merwanroudane/dasycaus}
}
```

Happy testing! 🚀
