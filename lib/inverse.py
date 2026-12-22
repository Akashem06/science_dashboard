"""
Inversion and fitting utilities.

Planned functions:
  - least_squares_with_uncertainty()  Covariance-aware LS  (E1)
  - power_law_mle()                   Maximum-likelihood power-law fit (E3)
  - nonlinear_ls()                    Levenberg–Marquardt with Jacobian (S4)
"""


def least_squares_with_uncertainty(A, d, Cd=None):
    """Solve A x = d with optional data-covariance matrix Cd.

    Returns x, Cx (model covariance), residuals.

    Implemented in: E1-locate-earthquake
    """
    raise NotImplementedError("Implement in E1-locate-earthquake")
