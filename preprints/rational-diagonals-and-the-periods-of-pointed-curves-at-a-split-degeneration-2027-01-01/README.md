# [Rational diagonals and the periods of pointed curves at a split degeneration](paper.pdf)

[M0089](../../CONTENTS.md#m0089) · Preprint · 1 January 2027

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

We study D-finite series over a number field that are algebraic over fields of absolute and relative periods of curves, allowing punctures and moving algebraic endpoints. If the coefficients are integral at infinitely many finite places, the series is a rational diagonal under the geometric hypotheses below.

The smooth projective curve must have full symplectic monodromy and admit a split semistable limit with rational normalization components after finite base change. We identify the subfield integral away from finitely many of the specified places. Its D-finite elements are polynomial in normalized integrals around nodes and their pairings with paths, with algebraic coefficients. For positive degree $d$ in the resulting graded algebra the least number of rational diagonal variables is $d+2$. Independent mixed coordinates remain algebraically independent over semisimple period fields. Examples include families with arbitrarily many independent paths in every positive genus and a pencil of plane quartics.

The result requires a presentation over the specified period field. The general Christol conjecture remains open here. ChatGPT generated the mathematical arguments, manuscript and finite checks. Internal AI review only. No independent human peer review, formal verification or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [quartic_pencil.py](../../checks/quartic_pencil.py), [curve_period_orders.py](../../checks/curve_period_orders.py), [nodal_character.py](../../checks/nodal_character.py)

## Related work

- [M0077 · Rational diagonals for tensor constructions on abelian schemes](../../preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0047 · Divisor support and hypergeometric diagonals](../../preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
