"""
Diagnostic tests module for VAR residuals.

This module implements diagnostic tests for VAR model residuals as used in
Hatemi-J's causality testing framework:
- Multivariate Normality Test (Doornik-Hansen, 2008)
- Multivariate ARCH Test (Hacker-Hatemi-J, 2005)
- Multivariate Autocorrelation Test (Hatemi-J, 2004)
"""

import numpy as np
from typing import Dict, Optional, Tuple
from scipy.stats import chi2


def doornik_hansen_test(residuals: np.ndarray) -> Dict:
    """
    Multivariate normality test (Doornik and Hansen, 2008).
    
    Tests the null hypothesis that residuals follow a multivariate normal distribution.
    
    Parameters
    ----------
    residuals : np.ndarray
        Residuals matrix with shape (T, n) where T is number of observations
        and n is number of variables.
        
    Returns
    -------
    dict
        Dictionary containing:
        - 'test_statistic': Overall test statistic
        - 'p_value': P-value for the test
        - 'df': Degrees of freedom
        - 'reject_null_5pct': Boolean indicating rejection at 5% level
        - 'individual_stats': Dict with per-variable statistics
        
    References
    ----------
    Doornik, J.A. and Hansen, H. (2008). An omnibus test for univariate and
    multivariate normality. Oxford Bulletin of Economics and Statistics, 70, 927-939.
    """
    T, n = residuals.shape
    
    if T < 4:
        raise ValueError("Need at least 4 observations for normality test")
    
    # Standardize residuals
    means = np.mean(residuals, axis=0)
    stds = np.std(residuals, axis=0, ddof=1)
    z = (residuals - means) / stds
    
    # Compute skewness and kurtosis for each variable
    skewness = np.zeros(n)
    kurtosis = np.zeros(n)
    
    for i in range(n):
        m3 = np.mean(z[:, i]**3)
        m4 = np.mean(z[:, i]**4)
        skewness[i] = m3
        kurtosis[i] = m4 - 3  # Excess kurtosis
    
    # Transformation for skewness
    beta = (3 * (T**2 + 27*T - 70) * (T+1) * (T+3)) / ((T-2) * (T+5) * (T+7) * (T+9))
    w2 = -1 + np.sqrt(2 * (beta - 1))
    delta = 1 / np.sqrt(np.log(w2))
    alpha = np.sqrt(2 / (w2 - 1))
    
    z_skew = np.zeros(n)
    for i in range(n):
        y = skewness[i] * alpha
        z_skew[i] = delta * np.log(y + np.sqrt(y**2 + 1))
    
    # Transformation for kurtosis
    delta_k = (T - 3) * (T + 1) * (T**2 + 15*T - 4)
    a = ((T-2) * (T+5) * (T+7) * (T**2 + 27*T - 70)) / (6 * delta_k)
    c = ((T-7) * (T+5) * (T+7) * (T**2 + 2*T - 5)) / (6 * delta_k)
    k = ((T+5) * (T+7) * (T**3 + 37*T**2 + 11*T - 313)) / (12 * delta_k)
    
    z_kurt = np.zeros(n)
    for i in range(n):
        x = kurtosis[i] / np.sqrt(8 / T)
        z_kurt[i] = (np.power(1 - 2*c, 0.5) / np.sqrt(2*a)) * \
                    (np.power(x / (2*a) + 1 + k, 1/3) - 1)
    
    # Combine statistics
    individual_stats = {}
    omnibus_stat = 0
    
    for i in range(n):
        var_stat = z_skew[i]**2 + z_kurt[i]**2
        omnibus_stat += var_stat
        individual_stats[f'variable_{i+1}'] = {
            'statistic': var_stat,
            'skewness': skewness[i],
            'kurtosis': kurtosis[i]
        }
    
    # Degrees of freedom: 2 * n (2 per variable for skewness and kurtosis)
    df = 2 * n
    p_value = 1 - chi2.cdf(omnibus_stat, df)
    
    return {
        'test_statistic': float(omnibus_stat),
        'p_value': float(p_value),
        'df': df,
        'reject_null_5pct': p_value < 0.05,
        'individual_stats': individual_stats,
        'test_name': 'Doornik-Hansen Multivariate Normality Test'
    }


def multivariate_arch_test(
    residuals: np.ndarray,
    lags: int = 1
) -> Dict:
    """
    Multivariate ARCH test (Hacker and Hatemi-J, 2005).
    
    Tests the null hypothesis of no ARCH effects in VAR residuals.
    
    Parameters
    ----------
    residuals : np.ndarray
        Residuals matrix with shape (T, n).
    lags : int, default=1
        Number of lags to test for ARCH effects.
        
    Returns
    -------
    dict
        Dictionary containing:
        - 'test_statistic': Test statistic
        - 'p_value': P-value for the test
        - 'df': Degrees of freedom
        - 'reject_null_5pct': Boolean indicating rejection at 5% level
        
    References
    ----------
    Hacker, S. and Hatemi-J, A. (2005). A multivariate test for ARCH effects.
    Applied Economics Letters, 12(7), 411-417.
    """
    T, n = residuals.shape
    
    if T <= lags:
        raise ValueError(f"Need more than {lags} observations for ARCH test")
    
    # Compute squared residuals
    e_squared = residuals ** 2
    
    # Stack into vector
    e_vec = e_squared.flatten('F')  # Column-major order
    
    # Create lagged matrix for regression
    Y = e_vec[n*lags:]  # Dependent variable
    
    # Create X matrix with lags
    X_list = []
    for lag in range(1, lags + 1):
        start_idx = n*(lags - lag)
        end_idx = start_idx + (T - lags)*n
        X_list.append(e_vec[start_idx:end_idx].reshape(-1, 1))
    
    if not X_list:
        raise ValueError("Could not create lagged matrix")
    
    X = np.hstack(X_list)
    X = np.column_stack([np.ones(len(Y)), X])  # Add intercept
    
    # OLS regression
    try:
        beta_hat = np.linalg.lstsq(X, Y, rcond=None)[0]
        residuals_ols = Y - X @ beta_hat
        SSR = np.sum(residuals_ols ** 2)
        SST = np.sum((Y - np.mean(Y)) ** 2)
        R_squared = 1 - SSR / SST
    except np.linalg.LinAlgError:
        # If singular matrix, return conservative result
        return {
            'test_statistic': 0.0,
            'p_value': 1.0,
            'df': n * lags,
            'reject_null_5pct': False,
            'test_name': 'Multivariate ARCH Test',
            'warning': 'Singular matrix encountered'
        }
    
    # Test statistic: T * R^2
    test_stat = (T - lags) * R_squared
    df = n * lags
    p_value = 1 - chi2.cdf(test_stat, df)
    
    return {
        'test_statistic': float(test_stat),
        'p_value': float(p_value),
        'df': df,
        'reject_null_5pct': p_value < 0.05,
        'R_squared': float(R_squared),
        'test_name': 'Multivariate ARCH Test'
    }


def multivariate_autocorrelation_test(
    residuals: np.ndarray,
    lags: int
) -> Dict:
    """
    Multivariate autocorrelation test (Hatemi-J, 2004).
    
    Tests the null hypothesis of no autocorrelation in VAR residuals.
    
    Parameters
    ----------
    residuals : np.ndarray
        Residuals matrix with shape (T, n).
    lags : int
        Number of lags to test for autocorrelation.
        
    Returns
    -------
    dict
        Dictionary containing:
        - 'test_statistic': Test statistic
        - 'p_value': P-value for the test
        - 'df': Degrees of freedom
        - 'reject_null_5pct': Boolean indicating rejection at 5% level
        
    References
    ----------
    Hatemi-J, A. (2004). Multivariate tests for autocorrelation in the stable
    and unstable VAR models. Economic Modelling, 21, 661-683.
    """
    T, n = residuals.shape
    
    if T <= lags:
        raise ValueError(f"Need more than {lags} observations for autocorrelation test")
    
    # Compute residual covariance matrix
    Sigma_0 = (residuals.T @ residuals) / T
    
    # Compute autocov matrices and test statistic
    test_stat = 0
    
    for h in range(1, lags + 1):
        # Autocovariance at lag h
        Gamma_h = np.zeros((n, n))
        for t in range(h, T):
            Gamma_h += np.outer(residuals[t], residuals[t - h])
        Gamma_h /= T
        
        # Correlation matrix at lag h
        try:
            Sigma_0_inv = np.linalg.inv(Sigma_0)
            D_h = Gamma_h @ Sigma_0_inv
            
            # Add to test statistic
            test_stat += T * np.trace(D_h.T @ D_h)
        except np.linalg.LinAlgError:
            # If singular, skip this lag
            continue
    
    # Degrees of freedom
    df = n * n * lags
    p_value = 1 - chi2.cdf(test_stat, df)
    
    return {
        'test_statistic': float(test_stat),
        'p_value': float(p_value),
        'df': df,
        'reject_null_5pct': p_value < 0.05,
        'test_name': 'Multivariate Autocorrelation Test'
    }


def run_all_diagnostics(
    residuals: np.ndarray,
    arch_lags: int = 1,
    autocorr_lags: Optional[int] = None
) -> Dict:
    """
    Run all diagnostic tests on VAR residuals.
    
    Parameters
    ----------
    residuals : np.ndarray
        Residuals matrix with shape (T, n).
    arch_lags : int, default=1
        Number of lags for ARCH test.
    autocorr_lags : int, optional
        Number of lags for autocorrelation test. If None, uses arch_lags.
        
    Returns
    -------
    dict
        Dictionary containing results from all tests:
        - 'normality': Results from Doornik-Hansen test
        - 'arch': Results from multivariate ARCH test
        - 'autocorrelation': Results from autocorrelation test
        - 'summary': Overall summary
    """
    if autocorr_lags is None:
        autocorr_lags = arch_lags
    
    results = {}
    
    # Run normality test
    try:
        results['normality'] = doornik_hansen_test(residuals)
    except Exception as e:
        results['normality'] = {
            'error': str(e),
            'test_name': 'Doornik-Hansen Multivariate Normality Test'
        }
    
    # Run ARCH test
    try:
        results['arch'] = multivariate_arch_test(residuals, arch_lags)
    except Exception as e:
        results['arch'] = {
            'error': str(e),
            'test_name': 'Multivariate ARCH Test'
        }
    
    # Run autocorrelation test
    try:
        results['autocorrelation'] = multivariate_autocorrelation_test(
            residuals, autocorr_lags
        )
    except Exception as e:
        results['autocorrelation'] = {
            'error': str(e),
            'test_name': 'Multivariate Autocorrelation Test'
        }
    
    # Create summary
    summary = []
    for test_name, test_result in results.items():
        if 'error' in test_result:
            summary.append(f"{test_name}: ERROR - {test_result['error']}")
        else:
            reject = test_result.get('reject_null_5pct', False)
            p_val = test_result.get('p_value', np.nan)
            summary.append(
                f"{test_name}: p-value={p_val:.4f}, "
                f"reject_5%={reject}"
            )
    
    results['summary'] = '\n'.join(summary)
    
    return results


def print_diagnostic_results(results: Dict) -> None:
    """
    Print diagnostic test results in a formatted table.
    
    Parameters
    ----------
    results : dict
        Results from run_all_diagnostics function.
    """
    print("\n" + "="*70)
    print("DIAGNOSTIC TESTS FOR VAR RESIDUALS")
    print("="*70)
    
    for test_key in ['normality', 'arch', 'autocorrelation']:
        if test_key not in results:
            continue
            
        test_result = results[test_key]
        test_name = test_result.get('test_name', test_key.upper())
        
        print(f"\n{test_name}:")
        print("-" * 70)
        
        if 'error' in test_result:
            print(f"  ERROR: {test_result['error']}")
            continue
        
        print(f"  Test Statistic: {test_result['test_statistic']:.4f}")
        print(f"  Degrees of Freedom: {test_result['df']}")
        print(f"  P-value: {test_result['p_value']:.4f}")
        print(f"  Reject H0 at 5%: {test_result['reject_null_5pct']}")
        
        # Additional info for specific tests
        if test_key == 'arch' and 'R_squared' in test_result:
            print(f"  R-squared: {test_result['R_squared']:.4f}")
    
    print("\n" + "="*70)
    print("INTERPRETATION:")
    print("-" * 70)
    print("Normality: H0 = Residuals are multivariate normal")
    print("ARCH: H0 = No ARCH effects (constant variance)")
    print("Autocorrelation: H0 = No autocorrelation")
    print("="*70 + "\n")
