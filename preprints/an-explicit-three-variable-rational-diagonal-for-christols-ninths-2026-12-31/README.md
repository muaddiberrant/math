# [An explicit three-variable rational diagonal for Christol's ninths](paper.pdf)

[M0081](../../CONTENTS.md#m0081) · Preprint · 31 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

The paper gives a rational function over $\mathbb Q$ whose full Taylor diagonal is Christol’s ${}_3F_2(1/9,4/9,5/9;1/3,1;t)$. Three variables are minimal.

Theorem 1.1 gives the function by a trace of size six. A cubic map and a change of residue coordinates give the full coefficient identity. Theorem 1.2 treats upper parameters $\rho-1/3,\rho,1-\rho$ with the same lower parameters for every rational $\rho$. The accompanying program generates the full numerator and denominator for the ninths.

Jordan previously established existence for the ninths. The program expands the explicit quotient. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

A self-contained edition is available as a [print](../../prints/an-explicit-rational-diagonal-for-christols-series-2027-01-01/README.md).

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [christol_ninths.py](../../checks/christol_ninths.py)

## Related work

- [M0077 · Rational diagonals for tensor constructions on abelian schemes](../../preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/README.md)
- [M0078 · A rank-four family of rational diagonals of height three](../../preprints/a-rank-four-family-of-rational-diagonals-of-height-three-2026-12-31/README.md)
- [M0073 · Frobenius jumps and Galois groups of two hypergeometric series](../../preprints/frobenius-jumps-and-galois-groups-of-two-hypergeometric-series-2026-12-30/README.md)
- [M0075 · Full linear groups from hypergeometric Frobenius graphs](../../preprints/full-linear-groups-from-hypergeometric-frobenius-graphs-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
