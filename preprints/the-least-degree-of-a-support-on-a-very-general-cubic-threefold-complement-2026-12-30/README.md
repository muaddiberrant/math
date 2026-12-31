# [The least degree of a support on a very general cubic threefold complement](paper.pdf)

[M0058](../../CONTENTS.md#m0058) · Preprint · 30 December 2026

**Hodge classes and algebraic support** · The geometric support of a rational class and its realization by an algebraic cycle can be tested separately on an open variety.

## Abstract

A cone over a discriminant quintic supports the fourth cohomology of the complement of a smooth cubic threefold.

The paper proposes that for a very general complex cubic threefold every hypersurface of degree at most four supports only the zero class. This would make five the minimum for each nonzero rational class.

The lower bound uses the geometry of the intermediate Jacobian and the Fano surface. It is stated for very general cubic threefolds. The finite checks concern the Hilbert function and ruling bounds. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [cubic_support.py](../../checks/cubic_support.py)

## Related work

- [M0052 · Weight reduction, geometric coniveau, and the Hodge conjecture for projective complements](../../preprints/weight-reduction-geometric-coniveau-and-the-hodge-conjecture-for-projective-complements-2026-12-30/README.md)
- [M0057 · Dense variation of higher Chow images on a fixed fourfold](../../preprints/dense-variation-of-higher-chow-images-on-a-fixed-fourfold-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
