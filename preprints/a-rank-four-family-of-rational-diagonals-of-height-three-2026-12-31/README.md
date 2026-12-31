# [A rank-four family of rational diagonals of height three](paper.pdf)

[M0078](../../CONTENTS.md#m0078) · Preprint · 31 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

The paper proposes that the series $K={}_4F_3(2/15,6/15,8/15,9/15;1/3,1,1;t)$ is the full Taylor diagonal of a rational function over $\mathbb Q$ in exactly four variables.

Theorem 1.1 treats upper residues $b-\delta,b+\delta,2\delta,-2\delta$ for rational $\delta$ and lower residues $b,0,0,0$ including the factorial, with $b=1/3$ or $2/3$, under nonresonance and the stated lower-parameter conditions. A plane compactification of a coupled fourfold gives a negative canonical intersection. Uniruledness then gives a surface realization, and the image of the logarithm square retains the Taylor solution.

This supplies a proposed existence proof for the rank-four test in M0059 and M0076. It gives no explicit rational function for $K$. Christol’s conjecture in general remains open here. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [height_three.py](../../checks/height_three.py)

## Related work

- [M0076 · Surface realizations of a rank-four hypergeometric series](../../preprints/surface-realizations-of-a-rank-four-hypergeometric-series-2026-12-30/README.md)
- [M0059 · One middle convolution and a binomial factor of a hypergeometric series](../../preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md)
- [M0047 · Divisor support and hypergeometric diagonals](../../preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0073 · Frobenius jumps and Galois groups of two hypergeometric series](../../preprints/frobenius-jumps-and-galois-groups-of-two-hypergeometric-series-2026-12-30/README.md)
- [M0079 · A surface for the exterior cube of a cyclic triple cover](../../preprints/a-surface-for-the-exterior-cube-of-a-cyclic-triple-cover-2026-12-31/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
