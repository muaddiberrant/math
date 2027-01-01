# [Logarithms, rational diagonals and algebraic independence of lattice Green functions](paper.pdf)

[M0044](../../CONTENTS.md#m0044) · Preprint · 30 December 2026 (revision 2)

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

A diagonal of a rational function is algebraic if its minimal linear differential equation has finite local monodromy at the expansion point. Its global monodromy is then finite as well. For a nonrational diagonal the proposed minimum number of rational variables is two plus the largest logarithm exponent at zero. Section 5.3 gives minimal three-variable rational presentations for both hypergeometric examples questioned by Hassani, Maillard and Zenine. Section 6 gives another realization of [Newton’s quaternionic counterexample](https://doi.org/10.5281/zenodo.24543947) to their separate parity prediction.

The paper proposes joint algebraic independence of three families of normalized lattice Green functions, the Apéry series and their translates, with the square-lattice duplicate removed. It gives degree growth of order $p^q$ for sums of $q$ distinct standard series modulo large primes at the origin. For each of six series it deduces algebraic independence of the value and first derivative at any positive algebraic argument inside the convergence disk.

The result on André’s conjecture covers globally bounded D-finite series in towers of algebraic extensions and primitives over the differential field of Taylor diagonals. The unrestricted case remains open here. Section 15 assumes rational descent and a period bound for joint values on different elliptic curves. The individual result in Theorem 12.1 uses Chudnovsky’s theorem. Short extracts cover [functions and reductions](https://github.com/muaddiberrant/math/blob/main/preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/extracts/series/paper.pdf) and [values and derivatives](https://github.com/muaddiberrant/math/blob/main/preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/extracts/values/paper.pdf). ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

A self-contained edition is available as a [print](../../prints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2027-01-01/README.md).

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [diagonal_examples.py](../../checks/diagonal_examples.py), [parity_diagonal.py](../../checks/parity_diagonal.py), [green_series.py](../../checks/green_series.py), [green_degrees.py](../../checks/green_degrees.py), [green_values.py](../../checks/green_values.py)

## Related work

- [M0045 · Minimal rational diagonals for symmetric powers and the four-puncture recurrence](../../preprints/minimal-rational-diagonals-for-symmetric-powers-and-the-four-puncture-recurrence-2026-12-30/README.md)
- [M0042 · Spectral words and bounded Frobenius matrices for a Heun equation](../../preprints/spectral-words-and-bounded-frobenius-matrices-for-a-heun-equation-2026-12-30/README.md)
- [M0069 · Integral horizontal germs at a semistable limit of abelian type](../../preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```

## Archived files

PDF snapshots include presentation changes. Only revisions stated above count as manuscript revisions.

[4d966a48](https://github.com/muaddiberrant/math/blob/4d966a4833978f3f019780e07119b9a60bd3517c/preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/paper.pdf) · [eef06887](https://github.com/muaddiberrant/math/blob/eef06887d2b38ba2a397d552622bcd321afa2a02/preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/paper.pdf)
