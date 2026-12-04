"""Check parameter roots exactly and the Poisson Laplace coefficient by quadrature."""

from fractions import Fraction as F
from math import exp, expm1, gamma


def check(d, alpha, sigma):
    slope = (F(d) + (alpha * sigma) ** 2 / 2) / alpha
    height = slope - sigma**2 / 2
    beta = F(d - 1) / (height - 1)
    other = 2 * d / (alpha * sigma**2)
    for root in (alpha, other):
        assert root * slope - (root * sigma) ** 2 / 2 == d
    assert height > d and 0 < beta < alpha < 1 < other
    # Substitute v = log(r^(H-1)) and use unit chord mass and Laplace parameter.
    # Trapezoidal rule on a logarithmic grid. Both omitted tails are exponential.
    step = 0.0125
    limit = 120.0
    half_steps = round(limit / step)
    b = float(beta)
    integral = 0.0
    for j in range(-half_steps, half_steps + 1):
        v = step * j
        weight = 0.5 if abs(j) == half_steps else 1.0
        integral += weight * (-expm1(-exp(v))) * exp(-b * v)
    integral *= step / float(height - 1)
    exact = gamma(1 - b) / (d - 1)
    assert abs(integral / exact - 1) < 1e-8
    print(d, alpha, sigma, height, beta, other, f"{integral:.10f}", f"{exact:.10f}", sep="\t")


print("d", "alpha", "sigma", "H", "mass_tail_beta", "second_root", "quadrature", "analytic", sep="\t")
for case in [(3, F(1, 2), F(1, 2)), (2, F(2, 3), F(3, 4)),
             (4, F(1, 3), F(2, 5)), (7, F(3, 4), F(1, 8))]:
    check(*case)
