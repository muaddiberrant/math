# [A surface for the exterior cube of a cyclic triple cover](paper.pdf)

[M0079](../../CONTENTS.md#m0079) · Preprint · 31 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

The paper gives equations for a surface and a correspondence for the exterior cube of a rank-six character space in a family of cyclic triple covers.

A one-parameter example has connected monodromy $\mathrm{SL}_6$ on the generating piece and a square-zero logarithm of rank two. A normalized period determinant has order twenty and a proposed rational diagonal in exactly four variables. A separate construction uses uniruledness for a specified exterior power of cyclic covers of orders three, four and six.

The surface addresses the first missing representation in M0077 for this family. It does not give a surface for every unitary variation of signature $(2,4)$ or an explicit rational function for the determinant. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [exterior_cube.py](../../checks/exterior_cube.py)

## Related work

- [M0077 · Rational diagonals for tensor constructions on abelian schemes](../../preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0047 · Divisor support and hypergeometric diagonals](../../preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md)
- [M0078 · A rank-four family of rational diagonals of height three](../../preprints/a-rank-four-family-of-rational-diagonals-of-height-three-2026-12-31/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
