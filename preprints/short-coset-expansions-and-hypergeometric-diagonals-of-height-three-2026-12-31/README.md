# [Short coset expansions and hypergeometric diagonals of height three](paper.pdf)

[M0086](../../CONTENTS.md#m0086) · Preprint · 31 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

The paper bounds the number of signed arithmetic cosets required to present a residue divisor of bounded sawtooth energy, independently of rank and denominator.

Using the arc criterion of M0083, the height-three application reduces every rank to a single computable finite set of normalized primitive series, up to integral shifts and inverse images under multiplication on the circle.

The exceptional set is neither enumerated nor settled. The energy estimates and the finite-family construction are independent of the geometric input. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [coset_identities.py](../../checks/coset_identities.py), [coset_example.py](../../checks/coset_example.py), [coset_example.json](../../checks/coset_example.json)

## Related work

- [M0083 · Two Kummer twists and hypergeometric diagonals of height three](../../preprints/two-kummer-twists-and-hypergeometric-diagonals-of-height-three-2026-12-31/README.md)
- [M0084 · Torus deformations and rational diagonals of hypergeometric series](../../preprints/torus-deformations-and-rational-diagonals-of-hypergeometric-series-2026-12-31/README.md)
- [M0085 · Moving integer slots in hypergeometric systems and three diagonal certificates](../../preprints/moving-integer-slots-in-hypergeometric-systems-and-three-diagonal-certificates-2026-12-31/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
