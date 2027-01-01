# [Euler factors from sparse Taylor coefficients of differential forms](paper.pdf)

[M0093](../../CONTENTS.md#m0093) · Preprint · 1 January 2027

**Frobenius and point counts** · Sparse coefficients of differential forms and counts of lattice walks give finite ways to recover zeta functions over finite fields.

## Abstract

For a smooth projective curve of genus $g$ over $\mathbb F_q$, a determinant formed from Taylor coefficients of regular differentials on a smooth lift recovers the zeta numerator. The point may lie over an extension. The construction works at nonordinary primes.

For $q=p^f>16g^2$, the method uses at most $g^2(fg+1)$ coefficients modulo $p^{fg}$. Truncation of the determinant at degree $g-1$ can fail for infinitely many genera. Degree $\max(g,20)$ suffices over every finite field. Under the integral hypotheses in degree $k<p$, the matrices recover a lattice on crystalline slopes above $k-1$ with its divided Frobenius to prescribed precision. The determinant identifies every rational factor with a reciprocal root of slope below one, including its multiplicity.

The sample count gives no running-time estimate for obtaining large Taylor coefficients. The determinant congruences alone can miss entire factors in higher degree. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No independent human peer review, formal verification or priority claim.

## Verification

- No associated Lean proof.
- [Finite checks and commands](../../checks/README.md) · [sparse_curve.py](../../checks/sparse_curve.py), [sparse_binary.py](../../checks/sparse_binary.py)

## Related work

- [M0064 · A rank bound for the conjugate filtration on abelian varieties](../../preprints/a-rank-bound-for-the-conjugate-filtration-on-abelian-varieties-2026-12-30/README.md)
- [M0065 · Taylor denominators for Gauss–Manin connections with a fibre of abelian type](../../preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/README.md)
- [M0070 · Exact Taylor denominators at a Hodge–Tate limit](../../preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/README.md)

## Manuscript files

[PDF](paper.pdf) · [LaTeX](build/main.tex) · [Attribution and citation](../../PUBLICATION.md)

The source includes its bibliography and figures. With TeX Live and Latin Modern installed, run from this directory

```sh
cd build
latexmk -pdf -halt-on-error main.tex
```
