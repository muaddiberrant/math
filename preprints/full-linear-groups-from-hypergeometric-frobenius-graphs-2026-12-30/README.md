# [Full linear groups from hypergeometric Frobenius graphs](paper.pdf)

[M0075](../../CONTENTS.md#m0075) · Preprint · 30 December 2026

**Arithmetic of flat sections** · Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

## Abstract

Consider globally bounded rational hypergeometric lists with disjoint upper and lower residues, height at least two, connected monodromy $\mathrm{SL}_n$ for $n\ge3$, and no two distinct coefficient rows identified by simultaneous translation.

For all sufficiently large primes the paper proposes degree $p^{\ell w}-1$, where $\ell$ is the coefficient cycle length and $w$ the minimum level size. The geometric splitting group contains $\mathrm{SL}_w(\mathbb F_{p^\ell})$ and is the full linear group at height at least three. The argument allows rectangular transitions and distinguishes the minimum of the level counts from the number of persistent integral branches.

For balanced dual rows in height two the determinant is left unspecified. No effective exceptional-prime cutoff or general rational diagonal theorem is claimed. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [hypergeometric_graphs.py](../../checks/hypergeometric_graphs.py)

## Related work

- [M0073 · Frobenius jumps and Galois groups of two hypergeometric series](../../preprints/frobenius-jumps-and-galois-groups-of-two-hypergeometric-series-2026-12-30/README.md)
- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0070 · Exact Taylor denominators at a Hodge–Tate limit](../../preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
