# A diffuse ergodic solution of the lognormal star equation in case 3 of the Rhodes-Vargas conjecture

Yitzchak Shmalo, December 2026.

DOI: https://doi.org/10.5281/zenodo.24843445

Rhodes and Vargas conjecture that every nontrivial ergodic lognormal star-scale invariant random measure on R^d
belongs, up to a constant factor, to one of four families. In case 3 (alpha < 1 and gamma^2 < 2d) the predicted family
is the atomic Gaussian multiplicative chaos of the dual phase, and they add that a stronger decay of dependence than
ergodicity must be imposed, without specifying it. The paper shows that for every d >= 2, 0 < alpha < 1 and
0 < sigma < 1 there is a nonzero, stationary, isotropic, ergodic and atomless solution with gamma = alpha sigma < alpha,
whose generator has a smooth compactly supported scale kernel. It is a Poisson superposition of one-dimensional
multiplicative chaoses on random segments. For two balls of fixed radius at distance R, the total variation distance
between the joint law of the restrictions and the product law is O(R^(-2(d-1))), which is integrable for d >= 3, and it
is positive whenever the closed balls are disjoint. The atomic chaos predicted by the conjecture solves the same
equation with the same generator, so this equation has two ergodic solutions that are not multiples of each other. The
mass of a unit ball of the solution has a tail of exact order v^(-beta) with beta < alpha, with an explicit constant.
The supercritical part (gamma/alpha)^2 > 2d of case 3 is not reached. The paper also removes the moment assumption from
the first case of the conjecture for the same kernels: for alpha = 1 and gamma^2 < 2d every stationary ergodic nonzero
solution is a deterministic multiple of the subcritical chaos.

## Files

- `main.tex`, `main.pdf`: the paper.
- `code/check_exponents.py`: checks the exponent identities of Lemma 4.1 in exact arithmetic and the constant of the
  Laplace exponent of Section 6 by quadrature; see `code/README.md`. Python 3 standard library only.

## License

Text: CC BY 4.0. Code: MIT.
