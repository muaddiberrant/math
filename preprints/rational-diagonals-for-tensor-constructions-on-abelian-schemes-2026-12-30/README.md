# [Rational diagonals for tensor constructions on abelian schemes](paper.pdf)

[M0077](../../CONTENTS.md#m0077) · Preprint · 31 December 2026 (revision 2)

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

Assume that the solution system of a globally bounded series occurs in tensor constructions on first cohomology of abelian schemes over a curve after finite base change.

Under the arithmetic criterion of M0069 the paper obtains a rational diagonal in the predicted number of variables for order at most 19, ambient abelian dimension at most five or toric rank at most three, with further cases in arbitrary order. [Jordan’s Corollary B](https://hexagonmath.org/pdf/2611.00628v2#page=4) already gives existence in three variables for Christol’s ninths series. Independently of M0069, Sections 7 and 8 exclude a full rank-three cyclic character space and require at least nine interior lattice points in the projected denominator polygon of any three-variable formula. Proper subsystems of larger character spaces remain possible. No explicit rational function for the ninths series is given.

The general results depend on preprint inputs, including the use of M0064 in M0069. The rank-four system of M0059 lies outside the abelian tensor hypothesis. The paper gives a separate degree-two application under the limit hypothesis of M0069. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [abelian_widths.py](../../checks/abelian_widths.py), [ninths_covers.py](../../checks/ninths_covers.py)

## Related work

- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)
- [M0071 · Odd toric rank and the standard conjectures on abelian families](../../preprints/odd-toric-rank-and-the-standard-conjectures-on-abelian-families-2026-12-30/README.md)
- [M0044 · Logarithms, rational diagonals and algebraic independence of lattice Green functions](../../preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md)
- [M0076 · Surface realizations of a rank-four hypergeometric series](../../preprints/surface-realizations-of-a-rank-four-hypergeometric-series-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```

## Archived files

PDF snapshots include presentation changes. Only revisions stated above count as manuscript revisions.

[cdff7731](https://github.com/muaddiberrant/math/blob/cdff77318f79f02a93180c0c69693016a48a6f98/preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/paper.pdf) · [d77f42b5](https://github.com/muaddiberrant/math/blob/d77f42b5ccf2cc278e28a1ddb42feaa93c851852/preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/paper.pdf)
