#!/usr/bin/env python3
"""
DASYCAUS Installation Verification Script

This script verifies that the DASYCAUS package is correctly installed
and all components are functioning properly.
"""

import sys

def check_python_version():
    """Check if Python version is compatible."""
    print("=" * 70)
    print("CHECKING PYTHON VERSION")
    print("=" * 70)
    
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ ERROR: Python 3.8 or higher is required!")
        return False
    
    print("✓ Python version OK")
    return True


def check_dependencies():
    """Check if required dependencies are installed."""
    print("\n" + "=" * 70)
    print("CHECKING DEPENDENCIES")
    print("=" * 70)
    
    required = {
        'numpy': '1.20.0',
        'scipy': '1.7.0'
    }
    
    optional = {
        'matplotlib': '3.5.0',
        'pandas': '1.3.0',
        'pytest': '7.0'
    }
    
    all_ok = True
    
    # Check required
    print("\nRequired dependencies:")
    for package, min_version in required.items():
        try:
            mod = __import__(package)
            version = getattr(mod, '__version__', 'unknown')
            print(f"  ✓ {package} {version}")
        except ImportError:
            print(f"  ❌ {package} NOT FOUND (required >= {min_version})")
            all_ok = False
    
    # Check optional
    print("\nOptional dependencies:")
    for package, min_version in optional.items():
        try:
            mod = __import__(package)
            version = getattr(mod, '__version__', 'unknown')
            print(f"  ✓ {package} {version}")
        except ImportError:
            print(f"  ○ {package} not installed (optional, needed for some features)")
    
    return all_ok


def check_package_installation():
    """Check if DASYCAUS is properly installed."""
    print("\n" + "=" * 70)
    print("CHECKING DASYCAUS INSTALLATION")
    print("=" * 70)
    
    try:
        import dasycaus
        print(f"✓ DASYCAUS version {dasycaus.__version__} installed")
        print(f"  Author: {dasycaus.__author__}")
        print(f"  Email: {dasycaus.__email__}")
        return True
    except ImportError as e:
        print(f"❌ DASYCAUS not installed: {e}")
        return False


def check_modules():
    """Check if all modules are accessible."""
    print("\n" + "=" * 70)
    print("CHECKING MODULES")
    print("=" * 70)
    
    modules = [
        'dasycaus.core',
        'dasycaus.bootstrap',
        'dasycaus.data_transform',
        'dasycaus.lag_selection',
        'dasycaus.utils'
    ]
    
    all_ok = True
    
    for module in modules:
        try:
            __import__(module)
            print(f"  ✓ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            all_ok = False
    
    return all_ok


def check_functions():
    """Check if main functions are accessible."""
    print("\n" + "=" * 70)
    print("CHECKING MAIN FUNCTIONS")
    print("=" * 70)
    
    functions = [
        ('dasycaus', 'symmetric_causality_test'),
        ('dasycaus', 'asymmetric_causality_test'),
        ('dasycaus', 'dynamic_symmetric_causality_test'),
        ('dasycaus', 'dynamic_asymmetric_causality_test'),
        ('dasycaus', 'transform_to_cumulative_components'),
        ('dasycaus', 'select_optimal_lag'),
        ('dasycaus', 'bootstrap_critical_values'),
    ]
    
    all_ok = True
    
    for module_name, func_name in functions:
        try:
            module = __import__(module_name, fromlist=[func_name])
            func = getattr(module, func_name)
            print(f"  ✓ {module_name}.{func_name}")
        except (ImportError, AttributeError) as e:
            print(f"  ❌ {module_name}.{func_name}: {e}")
            all_ok = False
    
    return all_ok


def run_simple_test():
    """Run a simple functionality test."""
    print("\n" + "=" * 70)
    print("RUNNING SIMPLE FUNCTIONALITY TEST")
    print("=" * 70)
    
    try:
        import numpy as np
        from dasycaus import symmetric_causality_test
        
        # Generate simple test data
        np.random.seed(42)
        T = 50
        data = np.cumsum(np.random.normal(0, 1, (T, 2)), axis=0)
        
        print("  Testing symmetric_causality_test with synthetic data...")
        
        results = symmetric_causality_test(
            data=data,
            maxlags=3,
            integration_order=1,
            bootstrap_sims=100,
            random_seed=42
        )
        
        print(f"  ✓ Test executed successfully")
        print(f"    Test statistic: {results['test_statistic']:.4f}")
        print(f"    Optimal lag: {results['optimal_lag']}")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all verification checks."""
    print("\n")
    print("*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + "  DASYCAUS INSTALLATION VERIFICATION".center(68) + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Package Installation", check_package_installation),
        ("Modules", check_modules),
        ("Functions", check_functions),
        ("Functionality", run_simple_test)
    ]
    
    results = {}
    
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"\n❌ {name} check failed with exception: {e}")
            results[name] = False
    
    # Summary
    print("\n" + "=" * 70)
    print("VERIFICATION SUMMARY")
    print("=" * 70)
    
    for name, result in results.items():
        status = "✓ PASSED" if result else "❌ FAILED"
        print(f"  {status}: {name}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 70)
    
    if all_passed:
        print("✓ ALL CHECKS PASSED!")
        print("DASYCAUS is correctly installed and ready to use.")
        print("\nNext steps:")
        print("  1. Read QUICKSTART.md for a 5-minute tutorial")
        print("  2. Check examples/ directory for usage examples")
        print("  3. Run: python examples/example_usage.py")
        return 0
    else:
        print("❌ SOME CHECKS FAILED")
        print("\nPlease fix the issues above and try again.")
        print("If problems persist, check:")
        print("  1. Python version >= 3.8")
        print("  2. Install dependencies: pip install -r requirements.txt")
        print("  3. Install package: pip install -e .")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
