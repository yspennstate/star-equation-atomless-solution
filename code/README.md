# Scripts for "A diffuse ergodic solution of the lognormal star equation in case 3 of the Rhodes-Vargas conjecture"

Repository: https://github.com/yspennstate/star-equation-atomless-solution

Requirements: Python 3, standard library only (`fractions`, `math`). Runtime: about one second.

## `check_exponents.py`

Run: `python3 check_exponents.py`

For four parameter choices `(d, alpha, sigma)` = `(3, 1/2, 1/2)`, `(2, 2/3, 3/4)`, `(4, 1/3, 2/5)`, `(7, 3/4, 1/8)`
it checks, in exact rational arithmetic (assertions), the identities of Lemma 4.1 of the paper:

- both `alpha` and `2d/(alpha*sigma^2)` are roots of `q*(H + sigma^2/2) - (q*sigma)^2/2 = d`, i.e. of
  `E[exp(q*omega_t)] = exp(-d*t)`;
- `H > d` and `0 < beta < alpha < 1 < 2d/(alpha*sigma^2)`, where `beta = (d-1)/(H-1)`.

It then computes `∫_0^∞ r^(-d) (1 - exp(-r^(H-1))) dr` by the trapezoidal rule on a logarithmic grid and asserts that it
agrees to relative accuracy 1e-8 with `Gamma(1-beta)/(d-1)`, the constant in the Laplace exponent of Section 6
(Remark 6.3).

It prints one tab-separated header line and one line per parameter choice with the columns

| column | meaning |
|---|---|
| `d`, `alpha`, `sigma` | parameters |
| `H` | `(d + gamma^2/2)/alpha - sigma^2/2` with `gamma = alpha*sigma` (exact fraction) |
| `mass_tail_beta` | tail exponent `beta = (d-1)/(H-1)` of Theorem 1.4 (exact fraction) |
| `second_root` | the second root `2d/(alpha*sigma^2)` (exact fraction) |
| `quadrature` | numerical value of the integral above |
| `analytic` | `Gamma(1-beta)/(d-1)` |

`expected_output.tsv` is the output of the script. The first line after the header,
`3  1/2  1/2  95/16  32/79  48  0.7504622782  0.7504622782`, is the example `d = 3`, `alpha = sigma = 1/2` used in the
paper (`H = 95/16`, `beta = 32/79`, second root `48`).
