# [Moving integer slots in hypergeometric systems and three diagonal certificates](paper.pdf)

[M0085](../../CONTENTS.md#m0085) · Preprint · 31 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

The paper allows motion of the integral lower slots in the torus test for nonresonant hypergeometric series.

A construction using jumps supplies auxiliary characters. Three upper lists with denominator 24 and lower parameters $1/4,1,1$ satisfy the resulting test for diagonality in four variables.

The argument uses M0084. The accompanying computation tests precisely three certificates. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [short_certificates.py](../../checks/short_certificates.py)

## Related work

- [M0083 · Two Kummer twists and hypergeometric diagonals of height three](../../preprints/two-kummer-twists-and-hypergeometric-diagonals-of-height-three-2026-12-31/README.md)
- [M0084 · Torus deformations and rational diagonals of hypergeometric series](../../preprints/torus-deformations-and-rational-diagonals-of-hypergeometric-series-2026-12-31/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
