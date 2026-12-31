# [A Chow-action test without a given parity projector](paper.pdf)

[M0050](../../CONTENTS.md#m0050) · Preprint · December 30, 2026 (revision 1)

**Chow motives** · Permutation projectors and the action of correspondences on cycles give criteria for Kimura finite-dimensionality.

## Abstract

For a smooth complex projective variety the paper tests Kimura finiteness by the action of a correspondence on low-dimensional cycles on one power. It gives an explicit parity projector and a nilpotence bound in terms of the Betti dimensions.

A weaker test on the Abel–Jacobi kernel detects finiteness via factorization through curves and M0051. For odd tensor degrees, numerical classes detect the obstruction to parity recovery and allow a smaller test after removing Tate summands. For K3 surfaces the paper reduces a mixed zero-cycle relation to a condition on one generic tuple and gives a formal obstruction to deriving it from individual point identities.

Existence of the required correspondence in general remains open. The model is a formal example outside Chow motives. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [chow_parity.py](../../checks/chow_parity.py)

## Related work

- [M0049 · Spectral multiplicities and Chow identities for K3 surfaces](../../preprints/spectral-multiplicities-and-chow-identities-for-k3-surfaces-2026-12-30/README.md)
- [M0051 · Detecting Kimura finiteness with a single hook Schur functor](../../preprints/detecting-kimura-finiteness-with-a-single-hook-schur-functor-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```

## Archived files

PDF snapshots include presentation changes. Only revisions stated above count as manuscript revisions.

[12d24189](https://github.com/muaddiberrant/math/blob/12d2418930b8a0ef43488170679a4c14e69276f6/preprints/a-chow-action-test-without-a-given-parity-projector-2026-12-30/paper.pdf)
