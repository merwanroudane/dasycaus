# Contributing to DASYCAUS

Thank you for your interest in contributing to DASYCAUS! This document provides guidelines for contributing to the project.

## Code of Conduct

This project adheres to a code of conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to merwanroudane920@gmail.com.

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the problem
- **Expected behavior** vs **actual behavior**
- **Python version** and **package versions**
- **Code sample** or **test case** that demonstrates the issue

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title and description**
- **Use case** for the enhancement
- **Expected behavior** of the enhancement
- **Possible implementation** (if you have ideas)

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following the coding standards below
3. **Add tests** for your changes
4. **Ensure tests pass**: `pytest tests/ -v`
5. **Update documentation** as needed
6. **Commit your changes** with clear commit messages
7. **Push to your fork** and submit a pull request

#### Pull Request Guidelines

- Follow the existing code style
- Write clear, concise commit messages
- Include tests for new functionality
- Update documentation for new features
- Keep pull requests focused on a single issue/feature

## Development Setup

### Clone and Install

```bash
git clone https://github.com/merwanroudane/dasycaus.git
cd dasycaus
pip install -e ".[dev,full]"
```

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=dasycaus --cov-report=html

# Run specific test file
pytest tests/test_core.py -v
```

### Code Style

This project uses:

- **Black** for code formatting: `black dasycaus/`
- **Flake8** for linting: `flake8 dasycaus/`
- **Type hints** where appropriate

Run before committing:

```bash
black dasycaus/ tests/ examples/
flake8 dasycaus/ tests/
```

### Documentation

- Use **NumPy-style docstrings**
- Include **type hints** in function signatures
- Provide **examples** in docstrings where helpful
- Update **README.md** for user-facing changes

Example docstring:

```python
def my_function(param1: np.ndarray, param2: int = 5) -> Dict:
    """
    Brief description of the function.
    
    Longer description if needed, explaining the purpose
    and behavior in more detail.
    
    Parameters
    ----------
    param1 : np.ndarray
        Description of param1.
    param2 : int, default=5
        Description of param2.
        
    Returns
    -------
    dict
        Description of return value.
        
    Examples
    --------
    >>> result = my_function(data, param2=10)
    >>> print(result['key'])
    value
    """
    pass
```

## Testing Guidelines

### Writing Tests

- Use **pytest** framework
- Organize tests by module: `test_<module>.py`
- Use descriptive test names: `test_<functionality>_<condition>`
- Use **fixtures** for common setup
- Test **edge cases** and **error conditions**

Example test:

```python
def test_function_with_valid_input():
    """Test function with valid input."""
    data = np.random.normal(0, 1, (100, 2))
    result = my_function(data)
    assert 'key' in result
    assert result['key'] > 0
```

### Test Coverage

- Aim for **>80% code coverage**
- Focus on **critical functionality**
- Include tests for **error handling**

## Project Structure

```
dasycaus/
├── dasycaus/              # Main package
│   ├── __init__.py       # Package initialization
│   ├── core.py           # Core causality functions
│   ├── bootstrap.py      # Bootstrap procedures
│   ├── data_transform.py # Data transformation
│   ├── lag_selection.py  # Lag selection
│   └── utils.py          # Utility functions
├── tests/                # Test suite
│   ├── test_core.py
│   ├── test_bootstrap.py
│   └── ...
├── examples/             # Usage examples
├── docs/                 # Documentation
├── README.md
├── LICENSE
└── pyproject.toml
```

## Commit Message Guidelines

Follow these conventions:

- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, etc.)
- **refactor**: Code refactoring
- **test**: Adding or updating tests
- **chore**: Maintenance tasks

Example:

```
feat: add rolling window method for dynamic tests

- Implement rolling window subsample generation
- Add tests for rolling window method
- Update documentation with examples
```

## Release Process

Releases are managed by the maintainers. The process includes:

1. Update version number in `pyproject.toml`
2. Update `CHANGELOG.md`
3. Create git tag: `git tag v1.0.0`
4. Push tag: `git push origin v1.0.0`
5. Build and publish to PyPI

## Questions?

If you have questions, feel free to:

- Open an issue on GitHub
- Contact Dr. Merwan Roudane: merwanroudane920@gmail.com

## Attribution

This contributing guide is adapted from open source contribution guidelines.

Thank you for contributing to DASYCAUS!
