# [Torus deformations and rational diagonals of hypergeometric series](paper.pdf)

[M0084](../../CONTENTS.md#m0084) · Preprint · 31 December 2026

**Diagonals and monodromy** · Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

## Abstract

A sufficient condition at arbitrary height $h\ge2$ asks for $h-2$ independent simultaneous deformations preserving all unit ordering inequalities.

Theorem 1.1 proposes a realization in cohomological degree $h-1$ and a rational diagonal in exactly $h+1$ variables. The proof uses a signed strip lemma and the support of a perverse sheaf of Euler characteristic one.

For each fixed rank and height $h\ge3$, the possible exceptions lie in an effective finite union of torsion cosets of dimension at most $h-3$. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

## Verification

- No associated Lean proof.

## Related work

- [M0083 · Two Kummer twists and hypergeometric diagonals of height three](../../preprints/two-kummer-twists-and-hypergeometric-diagonals-of-height-three-2026-12-31/README.md)
- [M0047 · Divisor support and hypergeometric diagonals](../../preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md)
- [M0078 · A rank-four family of rational diagonals of height three](../../preprints/a-rank-four-family-of-rational-diagonals-of-height-three-2026-12-31/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
