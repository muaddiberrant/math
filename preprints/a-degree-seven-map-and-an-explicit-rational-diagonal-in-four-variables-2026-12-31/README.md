# [A degree-seven map and an explicit rational diagonal in four variables](paper.pdf)

[M0082](../../CONTENTS.md#m0082) · Preprint · 31 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

An explicit trace gives a four-variable rational diagonal for ${}_4F_3(2/15,6/15,8/15,9/15;1/3,1,1;t)$.

Theorem 1.1 treats the upper parameters $b-\delta,b+\delta,2\delta,1-2\delta$ with lower parameters $b,1,1$, for $b=1/3,2/3$ and every rational $\delta$. The trace for the displayed example has size 24. The surface statement has additional hypotheses.

The evaluator uses exact arithmetic. Its coefficient tests are finite. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [degree_seven.py](../../checks/degree_seven.py)

## Related work

- [M0078 · A rank-four family of rational diagonals of height three](../../preprints/a-rank-four-family-of-rational-diagonals-of-height-three-2026-12-31/README.md)
- [M0076 · Surface realizations of a rank-four hypergeometric series](../../preprints/surface-realizations-of-a-rank-four-hypergeometric-series-2026-12-30/README.md)
- [M0059 · One middle convolution and a binomial factor of a hypergeometric series](../../preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md)
- [M0081 · An explicit three-variable rational diagonal for Christol's ninths](../../preprints/an-explicit-three-variable-rational-diagonal-for-christols-ninths-2026-12-31/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
