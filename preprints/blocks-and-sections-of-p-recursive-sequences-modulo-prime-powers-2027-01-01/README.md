# [Blocks and sections of $P$-recursive sequences modulo prime powers](paper.pdf)

[M0087](../../CONTENTS.md#m0087) · Preprint · 1 January 2027

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

Every integer $P$-recursive sequence has linear subword complexity modulo a fixed prime power.

For modulus $M$ the sharp general upper bound is $O(n^{\omega(M)})$, where $\omega(M)$ counts distinct prime divisors. In particular this answers the parity growth question of Garrabrant and Pak. We give a uniform bound on the number of generators of the module spanned by all sections at a single depth. It is linear in the precision and independent of the prime and depth. The proof combines polynomial approximations to residue classes with an elementary differential operator dimension count. The argument also gives an optimal order bound for cubic patterns in multivariate $D$-finite series. We bound the number of nonzero finite poles in rational reductions by the recurrence width and explain the additional uniformity needed for Christol's conjecture.

ChatGPT generated the arguments and manuscript. No independent human peer review, formal verification or priority claim.

## Verification

- No associated Lean proof.

## Related work

- [M0075 · Full linear groups from hypergeometric Frobenius graphs](../../preprints/full-linear-groups-from-hypergeometric-frobenius-graphs-2026-12-30/README.md)
- [M0073 · Frobenius jumps and Galois groups of two hypergeometric series](../../preprints/frobenius-jumps-and-galois-groups-of-two-hypergeometric-series-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
