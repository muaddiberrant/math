# Research catalogue

[Archive](README.md) · [Title index](preprints/README.md) · [Prints](prints/README.md) · [Revision history](HISTORY.md) · [Path index](MIGRATION.md)

Titles open the published PDF. Each permanent identifier links to a record with build instructions and edition history. Dates refer to first publication here and revisions stated in the source.

Lean labels describe the [recorded checks](lean/README.md) for individual statements. Finite calculations cover only the indicated cases. The Agoh–Giuga conjecture remains open.

- [Logarithmic connections](#logarithmic-connections) (5)
- [Cyclotomic rings and Frobenius](#cyclotomic-rings-and-frobenius) (3)
- [Lattices and cyclic symmetry](#lattices-and-cyclic-symmetry) (4)
- [Prime products and digit permutations](#prime-products-and-digit-permutations) (3)
- [Counting by reciprocal sums](#counting-by-reciprocal-sums) (2)
- [Square classes and multiplicative rank](#square-classes-and-multiplicative-rank) (3)
- [Cyclotomic contact and trace](#cyclotomic-contact-and-trace) (5)
- [Prime factors and divisibility](#prime-factors-and-divisibility) (4)
- [Conditional constructions](#conditional-constructions) (1)
- [Computational reports](#computational-reports) (2)
- [Collatz dynamics](#collatz-dynamics) (4)
- [Harmonic analysis](#harmonic-analysis) (4)
- [Fractal geometry](#fractal-geometry) (2)
- [Polynomial congruences over finite fields](#polynomial-congruences-over-finite-fields) (1)
- [Free algebra](#free-algebra) (1)
- [Diagonals and monodromy](#diagonals-and-monodromy) (20)
- [Chow motives](#chow-motives) (14)
- [Hodge classes and algebraic support](#hodge-classes-and-algebraic-support) (4)
- [Arithmetic of flat sections](#arithmetic-of-flat-sections) (8)
- [Computability and mathematical logic](#computability-and-mathematical-logic) (3)
- [Frobenius and point counts](#frobenius-and-point-counts) (1)

## Logarithmic connections

Curvature controls convergence and the growth of denominators.

### M0001

**[A curvature criterion for extremal denominators of logarithmic jets](preprints/a-curvature-criterion-for-extremal-denominators-of-logarithmic-jets-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

For an integral logarithmic connection with nilpotent residue of index $m\ge2$, a coefficient of the $m$th power of logarithmic $p$-curvature detects both the minimum radius $p^{-m/(p-1)}$ and maximal projector denominator growth. If the induced map is nilpotent of index $h$, the sharp radius gain is a factor $p^{1/(p(h+1))}$ in general and $p^{1/(ph)}$ for integral Jordan blocks all of size $m$.

ChatGPT generated the arguments and manuscript. Review was internal.

[M0001 record and build](preprints/a-curvature-criterion-for-extremal-denominators-of-logarithmic-jets-2026-12-29/README.md) · [LaTeX](preprints/a-curvature-criterion-for-extremal-denominators-of-logarithmic-jets-2026-12-29/build/main.tex) · Related [M0002](#m0002)

- No associated Lean proof.

### M0040

**[Frobenius shifts and dyadic rigidity in an Apéry-like recurrence](preprints/frobenius-shifts-and-dyadic-rigidity-in-an-apery-like-recurrence-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For the recurrence of Beukers and Zagier at odd primes with simple residue spectrum, deleting the first spectral symbol relates coefficients at $mp^{s+1}$ and $mp^s$ modulo $p^{s+1}$ after Frobenius. This precision is sharp in general. The paper classifies the integral locus in $\mathbb Z_2^3$. Over the ordinary integers it classifies the case of odd $A,B$ and determines the accessory parameter at each of Zagier’s seven fixed sporadic pairs.

The continuous extension outside the spectrum depends on choices. The full global classification and the general rational parameter problem remain open here. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0040 record and build](preprints/frobenius-shifts-and-dyadic-rigidity-in-an-apery-like-recurrence-2026-12-30/README.md) · [LaTeX](preprints/frobenius-shifts-and-dyadic-rigidity-in-an-apery-like-recurrence-2026-12-30/build/main.tex) · Related [M0001](#m0001)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [dyadic_checks.py](checks/dyadic_checks.py), [recurrence_roots.py](checks/recurrence_roots.py), [shift_checks.py](checks/shift_checks.py), [exp_checks.py](checks/exp_checks.py), [height_check.py](checks/height_check.py)

### M0042

**[Spectral words and bounded Frobenius matrices for a Heun equation](preprints/spectral-words-and-bounded-frobenius-matrices-for-a-heun-equation-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For a Heun equation at an odd prime with simple residue spectrum, the paper characterizes bounded comparisons with a Frobenius pullback by eventual agreement of the two spectral words after a shift. An integral solution admits a bounded self-comparison at some positive order precisely when its word is eventually periodic. This is equivalent to algebraicity modulo $p$ and to automaticity at every finite precision.

The bound concerns the open unit disc at zero. No overconvergence or global classification is asserted. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0042 record and build](preprints/spectral-words-and-bounded-frobenius-matrices-for-a-heun-equation-2026-12-30/README.md) · [LaTeX](preprints/spectral-words-and-bounded-frobenius-matrices-for-a-heun-equation-2026-12-30/build/main.tex) · Related [M0040](#m0040) · [M0043](#m0043)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [heun_comparison.py](checks/heun_comparison.py)

### M0043

**[Cartier invariance does not determine the canonical coordinate](preprints/cartier-invariance-does-not-determine-the-canonical-coordinate-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For order-two equations with maximal unipotent monodromy at zero, the paper gives proposed counterexamples to the conjecture following Theorem 1.3 of Vargas-Montoya on $p$-integrality of canonical coordinates. The paper identifies an exceptional case in part (2) of that theorem and proposes a corrected equivalence. At each odd prime a change of cyclic vector in the Legendre equation preserves the first solution modulo $p$ and destroys integrality of the coordinate.

The comparison uses formal integral Frobenius matrices under Definition 1.2 of the cited paper. The change of cyclic vector may depend on the prime. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0043 record and build](preprints/cartier-invariance-does-not-determine-the-canonical-coordinate-2026-12-30/README.md) · [LaTeX](preprints/cartier-invariance-does-not-determine-the-canonical-coordinate-2026-12-30/build/main.tex) · Related [M0040](#m0040) · [M0042](#m0042)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [cartier_comparison.py](checks/cartier_comparison.py)

### M0046

**[Recovering spectral periods from Heun reductions](preprints/recovering-spectral-periods-from-heun-reductions-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For the Beukers–Zagier recurrence at an odd prime of good reduction, assume the solution is integral and its reduction is algebraic. Let $H$ and $D$ be the degrees in the variable and the unknown of its irreducible equation. The least preperiod and period of the word of coefficients at prime powers are $\lceil\log_p(H/D)\rceil$ and the multiplicative order of $p$ modulo $D$. The reduction need not have simple accessory roots.

The paper reduces a Galois uniformity conjecture in this family to a condition on residue fields. It does not prove that condition or deduce algebraic reduction from global boundedness. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0046 record and build](preprints/recovering-spectral-periods-from-heun-reductions-2026-12-30/README.md) · [LaTeX](preprints/recovering-spectral-periods-from-heun-reductions-2026-12-30/build/main.tex) · Related [M0042](#m0042) · [M0040](#m0040) · [M0045](#m0045)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [heun_periods.py](checks/heun_periods.py)

## Cyclotomic rings and Frobenius

Compare Smith exponents with the thickness required to lift Frobenius for common and independent multiplicities.

### M0002

**[Smith forms and Frobenius lifts for cyclotomic jets](preprints/smith-forms-and-frobenius-lifts-for-cyclotomic-jets-2026-12-28/paper.pdf)**

Preprint · December 28, 2026. Revised December 29, 2026 (second revision)

For squarefree $N$, binomial minors determine the Smith forms of Chinese remainder maps for independently chosen powers of the cyclotomic factors of $X^N-1$. For common power $n$ and $p\mid N$, positive Smith exponents divided by $n$ converge in distribution to the uniform law on $[1-1/(p-1),1+1/(p-1)]$. The limiting Frobenius lift thickness ratio is its upper endpoint.

Only Proposition 7.2 has Lean bindings. The Agoh–Giuga application assumes Frobenius order at most five. The zero-location discussion invokes the extended Riemann hypothesis.

[M0002 record and build](preprints/smith-forms-and-frobenius-lifts-for-cyclotomic-jets-2026-12-28/README.md) · [LaTeX](preprints/smith-forms-and-frobenius-lifts-for-cyclotomic-jets-2026-12-28/build/main.tex) · Related [M0003](#m0003)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled and replayed · [Rows](lean/STATEMENTS.md#rows)
- [Finite checks and commands](checks/README.md) · [jets.py](checks/jets.py)

### M0003

**[Frobenius lifting between unequal cyclotomic thickenings](preprints/frobenius-lifting-between-unequal-cyclotomic-thickenings-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

For two cyclotomic components of independent multiplicities at an odd prime, the lift threshold minus the base-$p$ logarithm of the additive exponent takes every integer value. Positive extremes grow logarithmically and negative extremes doubly logarithmically in magnitude. At most $p^{6p-3}$ substitutions suffice for odd $p$, independent of the multiplicities. Three quadratic tests suffice at two.

[M0003 record and build](preprints/frobenius-lifting-between-unequal-cyclotomic-thickenings-2026-12-29/README.md) · [LaTeX](preprints/frobenius-lifting-between-unequal-cyclotomic-thickenings-2026-12-29/build/main.tex) · Related [M0002](#m0002)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [unequal_jets.py](checks/unequal_jets.py)

### M0041

**[Smith spectra of ramified jets and the cyclotomic Chinese remainder theorem](preprints/smith-spectra-of-ramified-jets-and-the-cyclotomic-chinese-remainder-theorem-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For each fixed $N>1$, the paper gives the limiting distribution of the positive Smith exponents at each prime dividing $N$ for the integral Chinese remainder map on the cyclotomic factors of $X^N-1$, all raised to the same growing power $n$. The exponents are divided by $n$. At odd primes the law is a mixture of uniform distributions. When $4\mid N$, two components at the prime two interact and contribute a piecewise linear quantile function.

The more general estimate for a single block assumes a fixed positive gap between weights. A counterexample shows why the gap matters. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0041 record and build](preprints/smith-spectra-of-ramified-jets-and-the-cyclotomic-chinese-remainder-theorem-2026-12-30/README.md) · [LaTeX](preprints/smith-spectra-of-ramified-jets-and-the-cyclotomic-chinese-remainder-theorem-2026-12-30/build/main.tex) · Related [M0002](#m0002) · [M0003](#m0003)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [ramified_jets.py](checks/ramified_jets.py)

## Lattices and cyclic symmetry

Denominators, norm conditions and integral realizations constrain symmetries of rational configurations.

### M0004

**[Denominators of rational cyclic Gram matrices with long orthonormal windows](preprints/denominators-of-rational-cyclic-gram-matrices-with-long-orthonormal-windows-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For a rational cyclic Gram matrix of rank below odd squarefree $N$, suppose every $h$ consecutive vectors are orthonormal. The length of the window imposes a parity constraint on clearing denominators. If $w=N-2h$ satisfies $0<w<N/2$ and $bw\tan(\pi w/N)<1$, the positive clearing denominator $b$ must be even.

[M0004 record and build](preprints/denominators-of-rational-cyclic-gram-matrices-with-long-orthonormal-windows-2026-12-28/README.md) · [LaTeX](preprints/denominators-of-rational-cyclic-gram-matrices-with-long-orthonormal-windows-2026-12-28/build/main.tex) · Related [M0006](#m0006)

- No associated Lean proof.

### M0005

**[Positive trace twists and a single reflection in cyclotomic unitary groups](preprints/positive-trace-twists-and-a-single-reflection-in-cyclotomic-unitary-groups-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For odd squarefree $d$ with at least two prime factors and odd prime $q\nmid d$, a totally positive trace twist gives a unitary action of order $q$ in dimension $q-1$ over $K=\mathbb Q(\zeta_d)$. Requiring the reflection $i\mapsto-i$ to conjugate the matrix to its inverse makes existence equivalent to $q$ being a norm from $K$ to its real subfield.

[M0005 record and build](preprints/positive-trace-twists-and-a-single-reflection-in-cyclotomic-unitary-groups-2026-12-28/README.md) · [LaTeX](preprints/positive-trace-twists-and-a-single-reflection-in-cyclotomic-unitary-groups-2026-12-28/build/main.tex) · Related [M0007](#m0007)

- No associated Lean proof.

### M0006

**[Rigidity of unit vectors in integral lattices of residue classes](preprints/rigidity-of-unit-vectors-in-integral-lattices-of-residue-classes-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For odd squarefree composite $N$ with signed cofactor congruences, the residue-class configuration has an integral realization of rank $1+\sum_{p\mid N}(p-1)$. In a positive integral lattice containing the configuration, transitive isometries and a unit pairing nontrivially with the vector sum force a standard orthogonal summand of rank $N$.

[M0006 record and build](preprints/rigidity-of-unit-vectors-in-integral-lattices-of-residue-classes-2026-12-28/README.md) · [LaTeX](preprints/rigidity-of-unit-vectors-in-integral-lattices-of-residue-classes-2026-12-28/build/main.tex) · Related [M0007](#m0007)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled · [Transitive](lean/STATEMENTS.md#transitive), [Moments](lean/STATEMENTS.md#moments)

### M0007

**[Rational translations on products of prime digit sets](preprints/rational-translations-on-products-of-prime-digit-sets-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

Let $N$ be a product of at least three distinct odd primes satisfying the Giuga cofactor congruences, and fix a prime divisor $q$. The paper minimizes squared error between retained slices under rational period-$q$ isometries commuting with the complementary translations and their simultaneous negation, in rank below $N$. At minimum rank, dropping periodicity allows exact consecutive transitions with order $q(q-1)$ or $2q(q-1)$.

[M0007 record and build](preprints/rational-translations-on-products-of-prime-digit-sets-2026-12-28/README.md) · [LaTeX](preprints/rational-translations-on-products-of-prime-digit-sets-2026-12-28/build/main.tex) · Related [M0005](#m0005)

- No associated Lean proof.

## Prime products and digit permutations

Short products enter collision tests modulo shifted primes and questions of uniqueness over the integers.

### M0008

**[Short product collisions in normal sets of primes](preprints/short-product-collisions-in-normal-sets-of-primes-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

In a finite set of at least three odd primes with no member dividing another minus one, consider products of at most two distinct members other than $p$, including the empty product. The primes $p$ for which the residue modulo $p-1$ always determines the residue modulo $p$ have reciprocal sum below $1/2$.

[M0008 record and build](preprints/short-product-collisions-in-normal-sets-of-primes-2026-12-28/README.md) · [LaTeX](preprints/short-product-collisions-in-normal-sets-of-primes-2026-12-28/build/main.tex) · Related [M0009](#m0009)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled · [Normal](lean/STATEMENTS.md#normal)

### M0009

**[Mixed-radix shuffles, integral projections and fixed-site tests](preprints/mixed-radix-shuffles-integral-projections-and-fixed-site-tests-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For squarefree composite $N$, a positive power of the matrix comparing residue and interval readings of mixed-radix digits is integral exactly when that power is idempotent. The matrix itself is integral exactly when $N/p\equiv1\pmod p$ for every prime divisor. The fixed-site comparison uses the companion bound on exceptional primes in normal sets.

[M0009 record and build](preprints/mixed-radix-shuffles-integral-projections-and-fixed-site-tests-2026-12-28/README.md) · [LaTeX](preprints/mixed-radix-shuffles-integral-projections-and-fixed-site-tests-2026-12-28/build/main.tex) · Related [M0008](#m0008)

- No associated Lean proof.

### M0010

**[Unique pair products of primes and Giuga numbers](preprints/unique-pair-products-of-primes-and-giuga-numbers-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

A product of two elements of the union of primes and Giuga numbers determines the unordered pair with multiplicity, even for factors sharing primes. Uniqueness fails for triples. For $t=ab$, the arithmetic derivative of $t$ reduced modulo $t$ to the interval $[1,t]$ equals $a+b$.

[M0010 record and build](preprints/unique-pair-products-of-primes-and-giuga-numbers-2026-12-28/README.md) · [LaTeX](preprints/unique-pair-products-of-primes-and-giuga-numbers-2026-12-28/build/main.tex) · Related [M0008](#m0008)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [giuga.py](checks/giuga.py)

## Counting by reciprocal sums

Two estimates for near-integral reciprocal sums lead to a shared theorem under additional congruences.

### M0011

**[Counting integers with near-integral sums of prime reciprocals](preprints/counting-integers-with-near-integral-sums-of-prime-reciprocals-2026-12-28/paper.pdf)**

Preprint · December 28, 2026. Revised December 29, 2026

Let $H(x,B)$ count integers $2\le n\le x$ whose sum of distinct prime-divisor reciprocals lies within $B/n$ of a positive integer. The estimate is uniform for $B\ge1$ and applies to both signs of the cofactor congruences. For some absolute $c>0$, $H(x,B)\ll B\sqrt{x}\exp(-c(\log x)^{1/3}(\log\log x)^{2/3})$.

[M0011 record and build](preprints/counting-integers-with-near-integral-sums-of-prime-reciprocals-2026-12-28/README.md) · [LaTeX](preprints/counting-integers-with-near-integral-sums-of-prime-reciprocals-2026-12-28/build/main.tex) · Related [M0012](#m0012)

- No associated Lean proof.

### M0012

**[An alternative bound using a four-prime transition](preprints/an-alternative-bound-using-a-four-prime-transition-2026-12-28/paper.pdf)**

Preprint · December 28, 2026. Revised December 29, 2026

A cubic surface controls a transition between two runs of skipped primes when counting $2\le n\le x$ whose distinct prime-divisor reciprocals sum to within $B/n$ of a positive integer. With $r=\log\log x$, the count is at most $B\sqrt{x}\exp(-3r^2/(2\log 7)+O(r\log r))$ uniformly for $B\ge1$. The full-congruence theorem and proof are shared with the companion counting paper.

[M0012 record and build](preprints/an-alternative-bound-using-a-four-prime-transition-2026-12-28/README.md) · [LaTeX](preprints/an-alternative-bound-using-a-four-prime-transition-2026-12-28/build/main.tex) · Related [M0011](#m0011)

- No associated Lean proof.

## Square classes and multiplicative rank

Valuations and quadratic characters detect independence among sums of prime cofactors.

### M0013

**[Independent square classes in shifted sums of prime cofactors](preprints/independent-square-classes-in-shifted-sums-of-prime-cofactors-2026-12-28/paper.pdf)**

Preprint · December 28, 2026. Revised December 29, 2026

For $N$ with $k$ distinct prime factors, the valuations of nonempty shifted sums $\sum_{p\in T}N/p-1$ outside $N(N-1)$ have exponential rank modulo two for large $k$ assuming a uniform linear height bound for rational points on quintic hyperelliptic curves. When $\log N=o(k^{3/2})$, an unconditional identity submatrix gives rank at least $\exp(c k\log k/(\log N)^{2/3})$ over every field for some $c>0$.

Theorem 1.1 is conditional. Section 2 discusses the moving binary forms estimate as an alternative input.

[M0013 record and build](preprints/independent-square-classes-in-shifted-sums-of-prime-cofactors-2026-12-28/README.md) · [LaTeX](preprints/independent-square-classes-in-shifted-sums-of-prime-cofactors-2026-12-28/build/main.tex) · Related [M0015](#m0015)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [parity.py](checks/parity.py)

### M0014

**[Multiplicative rank of subset sums from the Giuga congruences](preprints/multiplicative-rank-of-subset-sums-from-the-giuga-congruences-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For an odd Giuga number $N$ with $k\ge128$ prime factors, no one dividing another minus one, the shifted nonempty cofactor sums have multiplicative rank greater than $(6/25)2^{\lfloor k/2\rfloor}$. The bound survives deletion of all prime powers supported on $NM$ for any fixed integer $1\le M\le N^{2^{40}}$.

[M0014 record and build](preprints/multiplicative-rank-of-subset-sums-from-the-giuga-congruences-2026-12-28/README.md) · [LaTeX](preprints/multiplicative-rank-of-subset-sums-from-the-giuga-congruences-2026-12-28/build/main.tex) · Related [M0013](#m0013)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [giuga.py](checks/giuga.py)

### M0015

**[Square classes from one and two prime divisors of a Giuga number](preprints/square-classes-from-one-and-two-prime-divisors-of-a-giuga-number-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For a Giuga number with $t>0$ prime divisors congruent to three modulo four, singletons and pairs sharing a fixed prime give at least $\lfloor t/2\rfloor-1$ independent square classes outside the prime support. The construction uses at most $t$ integers and combines quadratic reciprocity with linear algebra over $\mathbb F_2$.

[M0015 record and build](preprints/square-classes-from-one-and-two-prime-divisors-of-a-giuga-number-2026-12-28/README.md) · [LaTeX](preprints/square-classes-from-one-and-two-prime-divisors-of-a-giuga-number-2026-12-28/build/main.tex) · Related [M0013](#m0013)

- No associated Lean proof.

## Cyclotomic contact and trace

These tests express prime-divisor conditions through interpolation, reflection, traces and denominators.

### M0016

**[Cyclotomic contact and a quadratic form for the Agoh–Giuga congruences](preprints/cyclotomic-contact-and-a-quadratic-form-for-the-agoh-giuga-congruences-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For $N\ge2$, cyclotomic contact of order $r$ is equivalent to $p^r(p-1)\mid N-p$ at every prime divisor. Order two gives the Agoh–Giuga congruences and order three gives primality. The implication from two to three remains open. The associated positive definite integral form represents one exactly at contact of order at least two, then by a single pair of opposite vectors.

[M0016 record and build](preprints/cyclotomic-contact-and-a-quadratic-form-for-the-agoh-giuga-congruences-2026-12-28/README.md) · [LaTeX](preprints/cyclotomic-contact-and-a-quadratic-form-for-the-agoh-giuga-congruences-2026-12-28/build/main.tex) · Related [M0020](#m0020)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled · [Contact](lean/STATEMENTS.md#contact), [Rounded](lean/STATEMENTS.md#rounded)

### M0017

**[Reflection and cyclotomic contact for Giuga numbers](preprints/reflection-and-cyclotomic-contact-for-giuga-numbers-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For squarefree $N$, the mean reflection defect of the Chinese remainder height has reduced denominator equal to the product of primes where the Giuga congruence fails. If the largest prime factor $q$ satisfies $q-1\mid N-1$, one equally spaced sample detects every failure.

[M0017 record and build](preprints/reflection-and-cyclotomic-contact-for-giuga-numbers-2026-12-28/README.md) · [LaTeX](preprints/reflection-and-cyclotomic-contact-for-giuga-numbers-2026-12-28/build/main.tex) · Related [M0016](#m0016)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled · [Reflection](lean/STATEMENTS.md#reflection), [PairHeights](lean/STATEMENTS.md#pairheights)
- [Finite checks and commands](checks/README.md) · [giuga.py](checks/giuga.py)

### M0018

**[Sharp trace inequalities for cyclotomic periods with prescribed local coefficients](preprints/sharp-trace-inequalities-for-cyclotomic-periods-with-prescribed-local-coefficients-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For odd squarefree composite $N$, prescribed local coefficients constrain traces in the compositum of the degree-$p$ subfields of $\mathbb Q(\zeta_{p^2})$ for $p\mid N$. At each attainable trace the mean-square minimizers form one Galois orbit. With additional scalar conditions, trace $N$ is attainable exactly when Giuga’s power-sum congruence holds.

[M0018 record and build](preprints/sharp-trace-inequalities-for-cyclotomic-periods-with-prescribed-local-coefficients-2026-12-28/README.md) · [LaTeX](preprints/sharp-trace-inequalities-for-cyclotomic-periods-with-prescribed-local-coefficients-2026-12-28/build/main.tex) · Related [M0016](#m0016)

- No associated Lean proof.

### M0019

**[Denominators of logarithmic derivatives at a product of primes](preprints/denominators-of-logarithmic-derivatives-at-a-product-of-primes-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For a product $N$ of $k$ distinct odd primes satisfying the Agoh–Giuga conditions, let $f$ be monic with those simple roots. The reduced denominator of $N^2(N-1)f'(N)/f(N)$ has logarithm at least $(1-o(1))k\log\log k$. For $k\ge8146$ the denominator exceeds $\exp(5Pkm/9)$, where $P$ is the least prime factor and $m=\sum_{p\mid N}1/p-1/N$.

[M0019 record and build](preprints/denominators-of-logarithmic-derivatives-at-a-product-of-primes-2026-12-28/README.md) · [LaTeX](preprints/denominators-of-logarithmic-derivatives-at-a-product-of-primes-2026-12-28/build/main.tex) · Related [M0020](#m0020)

- No associated Lean proof.

### M0020

**[A nonintegral weighted residue under the Agoh–Giuga conditions](preprints/a-nonintegral-weighted-residue-under-the-agoh-giuga-conditions-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For a squarefree composite $N$ satisfying both Agoh–Giuga prime-divisor conditions, the specified weighted residue sum is integral at powers one and three but nonintegral at power $4k+1$, where $k$ counts prime factors. A stationary Laurent interpolant gives integral sums at every odd power but changes the third-power sum.

[M0020 record and build](preprints/a-nonintegral-weighted-residue-under-the-agoh-giuga-conditions-2026-12-28/README.md) · [LaTeX](preprints/a-nonintegral-weighted-residue-under-the-agoh-giuga-conditions-2026-12-28/build/main.tex) · Related [M0016](#m0016)

- No associated Lean proof.

## Prime factors and divisibility

Bounds on individual primes and pairs complement restrictions on fixed patterns of offsets.

### M0021

**[Prime factor bounds for the Agoh–Giuga conjecture](preprints/prime-factor-bounds-for-the-agoh-giuga-conjecture-2026-12-28/paper.pdf)**

Preprint · December 28, 2026. Revised December 29, 2026

A composite solution $N$ of Giuga’s power-sum congruence requires at least 8,146 distinct prime factors, and its Carmichael exponent requires at least 375. For prime divisors $p<q$ the paper gives $(pq)^{27}<10^{13}N^{16}$ and the paper-only refinement $(pq)^{76}<10^{51}N^{45}$.

The 8,146 bound also appears in [Lin, Theorem 1](https://github.com/dogoragaofficial/giuga-counterexample-bounds/blob/7609002dd0505fc751a9494bf814c2c54ba03d9c/paper/README.md). The 375 bound has a separate C++ check.

[M0021 record and build](preprints/prime-factor-bounds-for-the-agoh-giuga-conjecture-2026-12-28/README.md) · [LaTeX](preprints/prime-factor-bounds-for-the-agoh-giuga-conjecture-2026-12-28/build/main.tex) · Related [M0026](#m0026)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Prior compilation, hash matched · [Count8146](lean/STATEMENTS.md#count8146), [Largest](lean/STATEMENTS.md#largest), [Second](lean/STATEMENTS.md#second), [Third](lean/STATEMENTS.md#third), [Fourth](lean/STATEMENTS.md#fourth), [Height](lean/STATEMENTS.md#height)
- Compiled · [Pairs](lean/STATEMENTS.md#pairs)
- [Finite checks and commands](checks/README.md) · [factor_certificate.py](checks/factor_certificate.py), [tight/check.py](checks/tight/check.py), [tight/combined.py](checks/tight/combined.py), [support/high.cpp](checks/support/high.cpp)

### M0022

**[Two divisibilities and a trace at zero and one](preprints/two-divisibilities-and-a-trace-at-zero-and-one-2026-12-28/paper.pdf)**

Preprint · December 28, 2026. Revised December 29, 2026

For integers $2\le p<q$ and $t\ge1$ satisfying $p^2\mid1+t(q-1)(p+q)$ and $p-1\mid(q-1)(1+tq^2)$, traces over zero and one give $p\le(2t)^{C_\varepsilon}q^{3/4+\varepsilon}$ for every $\varepsilon>0$. For prime factors of an Agoh–Giuga counterexample $N$ with fixed $t=(N/q-1)/(q(q-1))$, this yields $pq=O_{t,\varepsilon}(N^{7/12+\varepsilon})$.

[M0022 record and build](preprints/two-divisibilities-and-a-trace-at-zero-and-one-2026-12-28/README.md) · [LaTeX](preprints/two-divisibilities-and-a-trace-at-zero-and-one-2026-12-28/build/main.tex) · Related [M0023](#m0023)

- No associated Lean proof.

### M0023

**[A common-divisor bound for two Agoh–Giuga congruences](preprints/a-common-divisor-bound-for-two-agoh-giuga-congruences-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

For prime divisors $p<q$ of a composite solution $N$ of Giuga’s power-sum congruence, fixing $t=(N/q-1)/(q(q-1))$ gives $p\le q^{3/4+o(1)}$. The exponent improves as $\log\gcd(p-1,q-1)/\log p$ moves away from $1/3$.

[M0023 record and build](preprints/a-common-divisor-bound-for-two-agoh-giuga-congruences-2026-12-28/README.md) · [LaTeX](preprints/a-common-divisor-bound-for-two-agoh-giuga-congruences-2026-12-28/build/main.tex) · Related [M0022](#m0022)

- No associated Lean proof.

### M0024

**[Prime divisors at fixed gaps in Giuga's congruence](preprints/prime-divisors-at-fixed-gaps-in-giugas-congruence-2026-12-28/paper.pdf)**

Preprint · December 28, 2026

If $k$ prime divisors of a composite solution $N$ of Giuga’s power-sum congruence have fixed offsets from the smallest of them, $p$, then $N\gg p^{3k}$ for every triple, every arithmetic progression and almost all patterns of fixed length. Among even offset patterns starting at zero and ending at most at $H$, at most $H^{k-2+o(1)}$ can fail the bound.

[M0024 record and build](preprints/prime-divisors-at-fixed-gaps-in-giugas-congruence-2026-12-28/README.md) · [LaTeX](preprints/prime-divisors-at-fixed-gaps-in-giugas-congruence-2026-12-28/build/main.tex) · Related [M0021](#m0021)

- No associated Lean proof.

## Conditional constructions

Relaxing a fraction of the congruences allows a conditional approach to constructing near misses.

### M0025

**[Carmichael numbers satisfying almost all Giuga congruences](preprints/carmichael-numbers-satisfying-almost-all-giuga-congruences-2026-12-28/paper.pdf)**

Preprint · December 28, 2026. Revised December 29, 2026

Assuming (S) on primes with smooth predecessor and (G) on uniform square-root cancellation after the main term in prime character sums, the construction sketch allows between one and $\varepsilon k$ failed Giuga congruences for Carmichael numbers with $k$ prime factors tending to infinity. For fixed integer $m\ge1$, real $A\ge1$ and $0<\varepsilon<1$, the target reciprocal sum $\mu$ satisfies $1/N<\mu-m<k^{-A}$. Neither analytic input is proved.

[M0025 record and build](preprints/carmichael-numbers-satisfying-almost-all-giuga-congruences-2026-12-28/README.md) · [LaTeX](preprints/carmichael-numbers-satisfying-almost-all-giuga-congruences-2026-12-28/build/main.tex) · Related [M0017](#m0017)

- No associated Lean proof.

## Computational reports

The stronger numerical bounds depend on missing interpolation and coverage witnesses.

### M0026

**[Size and prime divisors of an Agoh–Giuga counterexample](preprints/size-and-prime-divisors-of-an-agoh-giuga-counterexample-2026-12-28/paper.pdf)**

Computational report · December 28, 2026. Revised December 29, 2026

Combining companion factor bounds with finite computations, the report gives $N>2\cdot10^{67550}$ for a composite Agoh–Giuga solution and $N>10^{93000}$ below 8,154 prime factors. Full interpolation and coverage witnesses are missing. The Lean height result gives only $N>10^{90200}$ under the hypothesis of fewer than 8,154 prime factors. Independent replication of the full report remains pending.

[M0026 record and build](preprints/size-and-prime-divisors-of-an-agoh-giuga-counterexample-2026-12-28/README.md) · [LaTeX](preprints/size-and-prime-divisors-of-an-agoh-giuga-counterexample-2026-12-28/build/main.tex) · Related [M0021](#m0021)

- **Lean** · Earlier inputs only · [Reproduction](lean/README.md)
- Prior compilation, hash matched · [Count8146](lean/STATEMENTS.md#count8146), [Largest](lean/STATEMENTS.md#largest), [Second](lean/STATEMENTS.md#second), [Third](lean/STATEMENTS.md#third), [Fourth](lean/STATEMENTS.md#fourth), [Height](lean/STATEMENTS.md#height)
- Compiled · [Pairs](lean/STATEMENTS.md#pairs)
- Full certificate unavailable.

### M0027

**[Five large primes in the first remaining case of Agoh–Giuga](preprints/five-large-primes-in-the-first-remaining-case-of-agoh-giuga-2026-12-28/paper.pdf)**

Computational report · December 28, 2026

For a composite Agoh–Giuga solution with exactly 8,146 prime factors, this computational report gives a minimum of 93,108 decimal digits and a fifth largest prime exceeding $10^{71.05}$. Full interpolation and coverage witnesses are missing. The reported separation between distinct such solutions exceeds $10^{91751}$. Independent replication remains pending.

The stronger size input comes from the companion computational report.

[M0027 record and build](preprints/five-large-primes-in-the-first-remaining-case-of-agoh-giuga-2026-12-28/README.md) · [LaTeX](preprints/five-large-primes-in-the-first-remaining-case-of-agoh-giuga-2026-12-28/build/main.tex) · Related [M0026](#m0026)

- **Lean** · Earlier inputs only · [Reproduction](lean/README.md)
- Prior compilation, hash matched · [Count8146](lean/STATEMENTS.md#count8146), [Largest](lean/STATEMENTS.md#largest), [Second](lean/STATEMENTS.md#second), [Third](lean/STATEMENTS.md#third), [Fourth](lean/STATEMENTS.md#fourth), [Height](lean/STATEMENTS.md#height)
- Full certificate unavailable.

## Collatz dynamics

Edit distance constrains pairs of trajectories. Short intervals give a test for universal convergence. A count of confined trajectories bounds the number of starts in a fixed logarithmic strip.

### M0028

**[Edit distance between Collatz trajectories](preprints/edit-distance-between-collatz-trajectories-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

For the shortcut $3x+q$ map with $q$ prime to six, an alignment whose free columns compare distinct integers costs at least $c\log L\log\log L$ for large $L$, the column count divided by one plus the initial binary log-height. On a sufficiently long positive cycle for fixed $q$, every nonidentity rotation of the parity word has at least this order of separation in the period. At small cyclic distance $r$ the minimum edit cost is exactly $2r$.

The proof uses the quantitative Subspace Theorem. The Lean file checks two dimension inequalities. No particular cycle is excluded by the asymptotic bound.

[M0028 record and build](preprints/edit-distance-between-collatz-trajectories-2026-12-29/README.md) · [LaTeX](preprints/edit-distance-between-collatz-trajectories-2026-12-29/build/main.tex) · Related [M0029](#m0029)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled and replayed · [OrbitCuts](lean/STATEMENTS.md#orbitcuts)

### M0029

**[Predicting Collatz labels from leading digits](preprints/predicting-collatz-labels-from-leading-digits-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

The successive leading-digit predictions of a finite orbit label converge in law to a Gaussian average of the continuous-space voter model. The label may have finitely many defects. For windows of length $2^m$ with origins below $4^m$, the fraction reaching one by a specified shortcut deadline has a uniform limiting law exactly when the Collatz conjecture holds. A single median inequality suffices.

The median inequality remains open. The proof uses Tao’s Syracuse offset estimate and results on coalescing Brownian motions. The numerical illustration is finite.

[M0029 record and build](preprints/predicting-collatz-labels-from-leading-digits-2026-12-29/README.md) · [LaTeX](preprints/predicting-collatz-labels-from-leading-digits-2026-12-29/build/main.tex) · Related [M0028](#m0028)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [collatz_windows.py](checks/collatz_windows.py), [collatz_windows.csv](checks/collatz_windows.csv)

### M0030

**[A Sub-Square-Root Counting Theorem for Confined Collatz Trajectories](preprints/a-sub-square-root-counting-theorem-for-confined-collatz-trajectories-2026-12-29/paper.pdf)**

Preprint · December 29, 2026 (second edition)

In every interval of $Y$ consecutive integers, at most $O(Y^{0.4986})$ positive odd starts have cumulative halving counts in a strip of slope $\log_2 3$ and width $\log_2(11/2)$ through $\lceil\log_2 Y\rceil$ odd returns. Each start may use its own fixed intercept. At most $O(M^{0.4986})$ odd starts stay in $[M,11M/2]$ through $\lceil\log_2(6M)\rceil$ odd returns. The proof uses the Subspace Theorem and a third moment of difference multiplicities. Combining the count with the external result $\mu(\log_2 3)=2$, Corollary 8 gives finiteness of positive integer cycles whose largest odd member is at most $11/2$ times their smallest.

Only the cycle deduction requires the irrationality bound. The constants are ineffective. The calculation checks seventeen phase intervals. Finiteness for unrestricted ratios and universal convergence remain open.

[M0030 record and build](preprints/a-sub-square-root-counting-theorem-for-confined-collatz-trajectories-2026-12-29/README.md) · [LaTeX](preprints/a-sub-square-root-counting-theorem-for-confined-collatz-trajectories-2026-12-29/build/main.tex) · Related [M0028](#m0028) · [M0029](#m0029)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [confined_collatz.py](checks/confined_collatz.py), [confined_collatz.csv](checks/confined_collatz.csv)

### M0031

**[Erasing a block of a bounded Collatz trajectory](preprints/erasing-a-block-of-a-bounded-collatz-trajectory-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

For every fixed strip width, consider positive odd starts in an interval of $Y$ consecutive integers whose halving counts satisfy the strip constraint through $\lceil\log_2 Y\rceil$ odd returns. Under any distribution on these starts, split the binary digits of the source offset into consecutive blocks of maximum length $o(\log Y)$. The sum of the conditional entropies of the individual blocks given their respective complements is $o(\log Y)$. The same erasure estimate holds for a specified initial segment of the halving sequence. The proof combines the Subspace Theorem with an entropy inequality for maps into cyclic groups of order a power of two. It yields a power saving relative to large Cartesian products of sufficiently many blocks.

Lean 4.36.0 verifies Theorem 1 for both records by a direct additive argument. The onset is ineffective. The unrestricted sub-square-root count at arbitrary fixed width remains open. ChatGPT generated the arguments, manuscript and formalization. Checks were internal.

[M0031 record and build](preprints/erasing-a-block-of-a-bounded-collatz-trajectory-2026-12-29/README.md) · [LaTeX](preprints/erasing-a-block-of-a-bounded-collatz-trajectory-2026-12-29/build/main.tex) · Related [M0030](#m0030) · [M0029](#m0029)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled in Lean 4.36.0 · [Erasure](lean/STATEMENTS.md#erasure)

## Harmonic analysis

Separation between translates imposes a cost on Fourier approximation. Minimizing Gaussian widths can force large cancelling entries in a decomposition.

### M0032

**[Separated translates and the cost of Fourier approximation](preprints/separated-translates-and-the-cost-of-fourier-approximation-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

Suppose a function of modulus at most one on a compact abelian group has $P$ translates separated by a fixed positive distance in $L^2$ for Haar probability measure. With $L=\log P$, approximating it to vanishing mean square error as $P$ grows requires Fourier algebra norm $\omega(\sqrt L)$ and hence more than any fixed multiple of $L$ Fourier modes. At squared error at most $\exp(-L/\log L)$, at least a constant times $L^2/(\log L)^4$ modes are required. Real cyclic examples use $O(L^2)$ modes at zero error. Applications include rank and trace norm approximation and a separation estimate for moving halving totals on positive integer Collatz cycles.

The spectral estimate gives necessary conditions for cycles. It does not establish finiteness. ChatGPT generated the proof, text and code. The finite checks cover coefficient identities and scalar inequalities.

[M0032 record and build](preprints/separated-translates-and-the-cost-of-fourier-approximation-2026-12-29/README.md) · [LaTeX](preprints/separated-translates-and-the-cost-of-fourier-approximation-2026-12-29/build/main.tex) · Related [M0028](#m0028) · [M0031](#m0031)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [separated_translates.py](checks/separated_translates.py)

### M0033

**[Gaussian selection and approximation of homogeneous kernels](preprints/gaussian-selection-and-approximation-of-homogeneous-kernels-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

Let $L=\log P$ for $P$ translates of a function of modulus at most one on a compact abelian group, separated by a fixed positive distance in $L^2$. For each fixed $0<\delta<1$ and $1\le k\le L^{2-\delta}$, approximation by a function of Fourier algebra norm at most $\sqrt{k}$ incurs mean square error at least $\exp[-C(1+k/L)]$, with $C$ depending on the separation and $\delta$. The proof bounds the trace norm and rank required to approximate an invariant kernel under a condition on its polar factor. Low cost forces a large block between invariant subspaces. Symmetric examples on nonabelian groups attain exact rank $O(\log N)$ with all $N$ rows separated.

A logarithmic gap remains at zero error. The integer-cycle application uses the rotation estimate in M0032. The finite checks concern a 128-row matrix and selected polynomial identities.

[M0033 record and build](preprints/gaussian-selection-and-approximation-of-homogeneous-kernels-2026-12-29/README.md) · [LaTeX](preprints/gaussian-selection-and-approximation-of-homogeneous-kernels-2026-12-29/build/main.tex) · Related [M0032](#m0032)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [gaussian_kernels.py](checks/gaussian_kernels.py)

### M0034

**[Sharp moment growth in optimal Gaussian row and column splittings](preprints/sharp-moment-growth-in-optimal-gaussian-row-and-column-splittings-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

Write $F=B+C$ and minimize the Gaussian width of the rows of $B$ plus that of the columns of $C$. For symmetric $N$ by $N$ inputs bounded by one with uniform weights, the worst required entry bound at additive tolerance $0\le a\le1$ has order $\min\{\log N,\log\log N+\log(1/a)\}$ for large $N$. At $a=0$ the second term is infinite. One optimal split satisfies simultaneous $L^p$ bounds of order $p$ as $p\to\infty$. A quadratic minimization forced inside the Gaussian problem gives the matching lower order. Alternating tests give a second obstruction at fixed error and a sharp exponential integrability threshold on compact metrizable groups.

The proof uses Burkholder’s martingale transform inequality and Gaussian comparison. The uniform interpolation law concerns additive error. The finite checks test selected algebraic identities with model rates. The proof has had internal review only.

[M0034 record and build](preprints/sharp-moment-growth-in-optimal-gaussian-row-and-column-splittings-2026-12-29/README.md) · [LaTeX](preprints/sharp-moment-growth-in-optimal-gaussian-row-and-column-splittings-2026-12-29/build/main.tex) · Related [M0033](#m0033)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [optimal_splits.py](checks/optimal_splits.py)

### M0036

**[Sharp coset bounds at mass two and lower bounds for the idempotent theorem](preprints/sharp-coset-bounds-at-mass-two-and-lower-bounds-for-the-idempotent-theorem-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

An integer-valued positive definite function with value two at the identity is a signed sum of at most 116 coset indicators. The sharp bound is 24 on abelian groups and 12 on finite abelian groups of odd order. The lower bounds still hold if the cost is the sum of absolute complex coefficients. On direct powers of the automorphism group of the $E_8$ lattice, the paper computes exact costs for tensor powers and the indicators of their positive sets. For indicators on $\mathbb F_p^k$, any polynomial bound in the Fourier algebra norm uniform in $k$ requires degree at least $(1-o(1))\log p/\log\log p$, even when the multiplicative constant depends on $p$.

Whether a polynomial bound exists for each fixed prime remains open here. The paper gives an explicit general bound for Fourier–Stieltjes norm at most two, with sharp cost ten for signs on abelian groups in this range. ChatGPT generated the arguments and manuscript. Review was internal. There is no formal verification or claim of priority.

[M0036 record and build](preprints/sharp-coset-bounds-at-mass-two-and-lower-bounds-for-the-idempotent-theorem-2026-12-29/README.md) · [LaTeX](preprints/sharp-coset-bounds-at-mass-two-and-lower-bounds-for-the-idempotent-theorem-2026-12-29/build/main.tex) · Related [M0004](#m0004) · [M0032](#m0032)

- No associated Lean proof.

## Fractal geometry

Arithmetic relations between digit systems affect the information retained by a smooth map.

### M0035

**[An Arithmetic Formula for Information Loss under Smooth Maps](preprints/an-arithmetic-formula-for-information-loss-under-smooth-maps-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

Read digit streams at comparable spatial resolutions under a joint ergodic law. For the arithmetic classes specified in the paper, the information retained by a smooth map is the minimum, over arithmetic subspaces, of the sum of a quotient entropy rate and a derivative rank. For a pair of linear maps the conditional rate equals the maximal growth exponent of distinguishable geometric cells in a shrinking tube. For greedy digit expansions, the analytic image formula also holds for points generic for an invariant mixture. A criterion specifies which families of analytic maps can share one compactly supported probability attaining all image dimensions. In the ergodic case one probability works for all real analytic maps, with the almost-sure set allowed to depend on the map.

Commensurable greedy coordinates in a group of size greater than one require algebraic bases. The paper uses Shmerkin’s inverse theorem, a quantitative Morse–Sard estimate for the finite-regularity result, and classical ergodic theory. ChatGPT generated the arguments, manuscript and Lean source. Review has been internal. Lean checks the lattice optimization and the linear rank identity under explicit premises. The analytic arguments are outside the formal proof.

[M0035 record and build](preprints/an-arithmetic-formula-for-information-loss-under-smooth-maps-2026-12-29/README.md) · [LaTeX](preprints/an-arithmetic-formula-for-information-loss-under-smooth-maps-2026-12-29/build/main.tex) · Related [M0031](#m0031)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled and replayed · [InformationLoss](lean/STATEMENTS.md#informationloss)

### M0038

**[Exact projection entropy at incommensurable scales](preprints/exact-projection-entropy-at-incommensurable-scales-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

At fixed real bases with pairwise incommensurable logarithms across groups, the proposed formula gives projection entropy for any joint ergodic law read at comparable resolutions. Each term consists of an exact quotient entropy and a rank. The paper gives a new proof of the three alternatives in M0035 without an algebraicity assumption on fixed bases. It computes the largest thickened slice exponent for products of lattice self-similar sets on the line. For a common packet base an actual fiber attains that Hausdorff dimension.

ChatGPT generated the mathematics, manuscript and Lean proofs. Internal AI review only. The formal checks cover two arithmetic estimates and a finite stationary translation estimate. The entropy theorem and geometric consequences are written proofs. The treatment of arbitrary bases does not include arbitrary sequences of variable contraction ratios.

[M0038 record and build](preprints/exact-projection-entropy-at-incommensurable-scales-2026-12-30/README.md) · [LaTeX](preprints/exact-projection-entropy-at-incommensurable-scales-2026-12-30/build/main.tex) · Related [M0035](#m0035)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled and replayed · [Splitting](lean/STATEMENTS.md#splitting), [TransCarry](lean/STATEMENTS.md#transcarry), [Shift](lean/STATEMENTS.md#shift)

## Polynomial congruences over finite fields

The cofactor and shifted congruences over polynomial rings admit exact classifications in small cases.

### M0037

**[Four-prime Giuga and Carmichael congruences in characteristic two](preprints/four-prime-giuga-and-carmichael-congruences-in-characteristic-two-2026-12-29/paper.pdf)**

Preprint · December 29, 2026

Over a finite field of characteristic two, a product $N$ of four distinct monic irreducibles satisfies $P^2(P-1)\mid N-P$ at each factor exactly when the field contains $\mathbb F_8$ and the factors are translates of a single polynomial by the four elements of trace zero in $\mathbb F_8$. The four degrees coincide. Explicit constructions over $\mathbb F_8$ give infinitely many odd and even factor degrees. The paper includes PARI/GP commands for the two starting examples.

The integer Agoh–Giuga conjecture remains open. ChatGPT generated the arguments and manuscript. Review was internal. There is no formal verification or claim of priority.

[M0037 record and build](preprints/four-prime-giuga-and-carmichael-congruences-in-characteristic-two-2026-12-29/README.md) · [LaTeX](preprints/four-prime-giuga-and-carmichael-congruences-in-characteristic-two-2026-12-29/build/main.tex) · Related [M0016](#m0016)

- No associated Lean proof.

## Free algebra

Finite matrix evaluations test when a polynomial map in noncommuting variables has a polynomial inverse.

### M0039

**[A single matrix size for the free Grothendieck theorem](preprints/a-single-matrix-size-for-the-free-grothendieck-theorem-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

For a tuple of g noncommutative polynomials of degree at most d over an algebraically closed field, the paper proposes a sufficient matrix size for testing injectivity. When d is at least two this size is floor(g(d−1)/2) + 2. The proof uses polynomial matrices over tensor products of free algebras and an estimate for the degree of the compositional inverse. Failure of inversion forces fibers containing affine spaces of quadratically growing dimension.

ChatGPT generated the arguments and manuscript. Internal AI review only. The degree comparison in Section 5 concerns arXiv:1712.03929v3 specifically and leaves the qualitative free Grothendieck theorem intact. There is no claim that the test size is optimal.

[M0039 record and build](preprints/a-single-matrix-size-for-the-free-grothendieck-theorem-2026-12-30/README.md) · [LaTeX](preprints/a-single-matrix-size-for-the-free-grothendieck-theorem-2026-12-30/build/main.tex) · Related [M0038](#m0038)

- No associated Lean proof.

## Diagonals and monodromy

Local monodromy constrains the number of variables needed to represent a power series as a diagonal.

### M0044

**[Logarithms, rational diagonals and algebraic independence of lattice Green functions](preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/paper.pdf)**

Preprint · 30 December 2026 (revision 2)

A diagonal of a rational function is algebraic if its minimal linear differential equation has finite local monodromy at the expansion point. Its global monodromy is then finite as well. For a nonrational diagonal the proposed minimum number of rational variables is two plus the largest logarithm exponent at zero. Section 5.3 gives minimal three-variable rational presentations for both hypergeometric examples questioned by Hassani, Maillard and Zenine. Section 6 gives another realization of [Newton’s quaternionic counterexample](https://doi.org/10.5281/zenodo.24543947) to their separate parity prediction. The paper proposes joint algebraic independence of three families of normalized lattice Green functions, the Apéry series and their translates, with the square-lattice duplicate removed. It gives degree growth of order $p^q$ for sums of $q$ distinct standard series modulo large primes at the origin. For each of six series it deduces algebraic independence of the value and first derivative at any positive algebraic argument inside the convergence disk.

The result on André’s conjecture covers globally bounded D-finite series in towers of algebraic extensions and primitives over the differential field of Taylor diagonals. The unrestricted case remains open here. Section 15 assumes rational descent and a period bound for joint values on different elliptic curves. The individual result in Theorem 12.1 uses Chudnovsky’s theorem. Short extracts cover [functions and reductions](https://github.com/muaddiberrant/math/blob/main/preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/extracts/series/paper.pdf) and [values and derivatives](https://github.com/muaddiberrant/math/blob/main/preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/extracts/values/paper.pdf). ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0044 record and build](preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/README.md) · [LaTeX](preprints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2026-12-30/build/main.tex) · Related [M0045](#m0045) · [M0042](#m0042) · [M0069](#m0069)

**Print** · [Self-contained edition](prints/logarithms-at-the-origin-and-the-number-of-variables-of-a-rational-diagonal-2027-01-01/README.md)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [diagonal_examples.py](checks/diagonal_examples.py), [parity_diagonal.py](checks/parity_diagonal.py), [green_series.py](checks/green_series.py), [green_degrees.py](checks/green_degrees.py), [green_values.py](checks/green_values.py)

### M0045

**[Minimal rational diagonals for symmetric powers and the four-puncture recurrence](preprints/minimal-rational-diagonals-for-symmetric-powers-and-the-four-puncture-recurrence-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

Consider an order-$r$ regular singular equation whose connected algebraic monodromy acts as the $(r-1)$st symmetric power of the standard representation of $\mathrm{SL}_2$, with nonidentity unipotent local monodromy at zero. For a nonzero holomorphic solution with this minimal equation the paper relates geometric origin to rational diagonality and obtains an optimal presentation in $r+1$ variables. It gives an algebraic test and explicit formulas for powers in the nondegenerate four-puncture recurrence.

The proof uses weight-one realization and the expansion of periods at a node. The implication from global boundedness alone to geometric origin remains open here. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0045 record and build](preprints/minimal-rational-diagonals-for-symmetric-powers-and-the-four-puncture-recurrence-2026-12-30/README.md) · [LaTeX](preprints/minimal-rational-diagonals-for-symmetric-powers-and-the-four-puncture-recurrence-2026-12-30/build/main.tex) · Related [M0044](#m0044) · [M0040](#m0040)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [four_punctures.py](checks/four_punctures.py)

### M0047

**[Divisor support and hypergeometric diagonals](preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

Divide the coefficients of a Hadamard product of interlacing algebraic hypergeometric series by $n+q$, where the residue of $q$ avoids the parameters. When is the resulting series a rational diagonal? Using the rational Hodge theorem for CM abelian varieties, the paper proposes an arithmetic criterion equivalent to global boundedness and to diagonality in this family, with an optimal variable count. A separate argument reduces the nonresonant hypergeometric case of Christol’s conjecture to the generalized Hodge conjecture.

The CM theorem is used as an external preprint input. The general support assertion remains conjectural. The paper also formulates an equivalent extension condition for algebraicity of a primitive Hodge class on a fourfold. ChatGPT generated the arguments, manuscripts and checks. Internal AI review only. No priority claim.

[M0047 record and build](preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/README.md) · [LaTeX](preprints/divisor-support-and-hypergeometric-diagonals-2026-12-30/build/main.tex) · Related [M0048](#m0048) · [M0044](#m0044)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [primitive.py](checks/primitive.py)

### M0048

**[Hypergeometric diagonals from the Morris identity and an obstruction to factorization in height three](preprints/hypergeometric-diagonals-from-the-morris-identity-and-an-obstruction-to-factorization-in-height-three-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

The Morris constant term identity gives a family of hypergeometric series in every positive height $h$. The paper constructs algebraic diagonals in $h$ variables and obtains the optimal rational count $h+1$. In height three and for every sufficiently large parameter denominator, it rules out factorizations into lower positive heights by globally bounded hypergeometric sequences with rational parameters on any arithmetic progression.

These two results do not use Okechukwu’s progression theorem. The further conclusion of infinite Hadamard grade uses that theorem as a preprint input. The general case of Christol’s conjecture remains open. ChatGPT generated the arguments, manuscripts and checks. Internal AI review only. No priority claim.

[M0048 record and build](preprints/hypergeometric-diagonals-from-the-morris-identity-and-an-obstruction-to-factorization-in-height-three-2026-12-30/README.md) · [LaTeX](preprints/hypergeometric-diagonals-from-the-morris-identity-and-an-obstruction-to-factorization-in-height-three-2026-12-30/build/main.tex) · Related [M0047](#m0047) · [M0044](#m0044)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [morris.py](checks/morris.py)

### M0059

**[One middle convolution and a binomial factor of a hypergeometric series](preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For a reduced nonresonant rational hypergeometric series of height at least two, consider a single additive middle convolution after tensoring with a finite-monodromy system. The paper proposes an equivalence between reducing the full Hodge width at all conjugates and removing a binomial Hadamard factor with globally bounded remainder. An order-four example of height three fails the resulting finite test.

The obstruction concerns a single convolution with the stated twists. Diagonality of the example and the general case of Christol’s conjecture remain open. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0059 record and build](preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/README.md) · [LaTeX](preprints/one-middle-convolution-and-a-binomial-factor-of-a-hypergeometric-series-2026-12-30/build/main.tex) · Related [M0047](#m0047) · [M0048](#m0048) · [M0069](#m0069) · [M0070](#m0070)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [convolution_walks.py](checks/convolution_walks.py)

### M0076

**[Surface realizations of a rank-four hypergeometric series](preprints/surface-realizations-of-a-rank-four-hypergeometric-series-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For the rank-four series of M0059, the paper studies restrictions on families of surfaces whose second cohomology contains the dual solution system. In the original parameter, on a smooth total space the fibre at infinity has proposed log canonical threshold at most $1/15$. For degree-$d$ hypersurfaces in projective three-space this forces $d\ge45$ under the stated smoothness hypotheses. Separate tests concern four-variable rational denominators and cyclic algebraic integrals with coupled variables.

The genus bound also appears in M0069. The explicit CM curve in the final section gives the Hodge shifts on the degree-four summand, leaving its divisor support and the rational diagonal open. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

[M0076 record and build](preprints/surface-realizations-of-a-rank-four-hypergeometric-series-2026-12-30/README.md) · [LaTeX](preprints/surface-realizations-of-a-rank-four-hypergeometric-series-2026-12-30/build/main.tex) · Related [M0047](#m0047) · [M0059](#m0059) · [M0069](#m0069) · [M0077](#m0077)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [rank_four_surfaces.py](checks/rank_four_surfaces.py)

### M0077

**[Rational diagonals for tensor constructions on abelian schemes](preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/paper.pdf)**

Preprint · 31 December 2026 (revision 2)

Assume that the solution system of a globally bounded series occurs in tensor constructions on first cohomology of abelian schemes over a curve after finite base change. Under the arithmetic criterion of M0069 the paper obtains a rational diagonal in the predicted number of variables for order at most 19, ambient abelian dimension at most five or toric rank at most three, with further cases in arbitrary order. [Jordan’s Corollary B](https://hexagonmath.org/pdf/2611.00628v2#page=4) already gives existence in three variables for Christol’s ninths series. Independently of M0069, Sections 7 and 8 exclude a full rank-three cyclic character space and require at least nine interior lattice points in the projected denominator polygon of any three-variable formula. Proper subsystems of larger character spaces remain possible. No explicit rational function for the ninths series is given.

The general results depend on preprint inputs, including the use of M0064 in M0069. The rank-four system of M0059 lies outside the abelian tensor hypothesis. The paper gives a separate degree-two application under the limit hypothesis of M0069. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

[M0077 record and build](preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/README.md) · [LaTeX](preprints/rational-diagonals-for-tensor-constructions-on-abelian-schemes-2026-12-30/build/main.tex) · Related [M0069](#m0069) · [M0071](#m0071) · [M0044](#m0044) · [M0076](#m0076)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [abelian_widths.py](checks/abelian_widths.py), [ninths_covers.py](checks/ninths_covers.py)

### M0078

**[A rank-four family of rational diagonals of height three](preprints/a-rank-four-family-of-rational-diagonals-of-height-three-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

The paper proposes that the series $K={}_4F_3(2/15,6/15,8/15,9/15;1/3,1,1;t)$ is the full Taylor diagonal of a rational function over $\mathbb Q$ in exactly four variables. Theorem 1.1 treats upper residues $b-\delta,b+\delta,2\delta,-2\delta$ for rational $\delta$ and lower residues $b,0,0,0$ including the factorial, with $b=1/3$ or $2/3$, under nonresonance and the stated lower-parameter conditions. A plane compactification of a coupled fourfold gives a negative canonical intersection. Uniruledness then gives a surface realization, and the image of the logarithm square retains the Taylor solution.

This supplies a proposed existence proof for the rank-four test in M0059 and M0076. It gives no explicit rational function for $K$. Christol’s conjecture in general remains open here. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

[M0078 record and build](preprints/a-rank-four-family-of-rational-diagonals-of-height-three-2026-12-31/README.md) · [LaTeX](preprints/a-rank-four-family-of-rational-diagonals-of-height-three-2026-12-31/build/main.tex) · Related [M0076](#m0076) · [M0059](#m0059) · [M0047](#m0047) · [M0044](#m0044) · [M0073](#m0073) · [M0079](#m0079)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [height_three.py](checks/height_three.py)

### M0079

**[A surface for the exterior cube of a cyclic triple cover](preprints/a-surface-for-the-exterior-cube-of-a-cyclic-triple-cover-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

The paper gives equations for a surface and a correspondence for the exterior cube of a rank-six character space in a family of cyclic triple covers. A one-parameter example has connected monodromy $\mathrm{SL}_6$ on the generating piece and a square-zero logarithm of rank two. A normalized period determinant has order twenty and a proposed rational diagonal in exactly four variables. A separate construction uses uniruledness for a specified exterior power of cyclic covers of orders three, four and six.

The surface addresses the first missing representation in M0077 for this family. It does not give a surface for every unitary variation of signature $(2,4)$ or an explicit rational function for the determinant. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

[M0079 record and build](preprints/a-surface-for-the-exterior-cube-of-a-cyclic-triple-cover-2026-12-31/README.md) · [LaTeX](preprints/a-surface-for-the-exterior-cube-of-a-cyclic-triple-cover-2026-12-31/build/main.tex) · Related [M0077](#m0077) · [M0044](#m0044) · [M0047](#m0047) · [M0078](#m0078)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [exterior_cube.py](checks/exterior_cube.py)

### M0080

**[Frobenius jumps and diagonals in unitary tensor systems](preprints/frobenius-jumps-and-diagonals-in-unitary-tensor-systems-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

At a maximal unitary degeneration, the paper computes the first and subsequent changes in the largest denominator of a horizontal Taylor vector in a Schur representation at inert primes. Under the full connected special linear monodromy and local rank hypotheses, every two Frobenius steps measure the difference between the largest logarithm exponent and the depth of the specified vector. Applying M0079 gives rational diagonals for tensor systems of arbitrary order generated by primitive eigenspaces of cyclic covers of orders three, four and six under the stated Hodge multiplicity conditions.

The geometric step depends on M0079. In particular the result covers the tensor category of the one-parameter triple-cover example there. It does not give a geometric realization for every globally bounded equation. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

[M0080 record and build](preprints/frobenius-jumps-and-diagonals-in-unitary-tensor-systems-2026-12-31/README.md) · [LaTeX](preprints/frobenius-jumps-and-diagonals-in-unitary-tensor-systems-2026-12-31/build/main.tex) · Related [M0079](#m0079) · [M0077](#m0077) · [M0070](#m0070) · [M0069](#m0069) · [M0078](#m0078)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [unitary_schur.py](checks/unitary_schur.py), [unitary_curve_jets.py](checks/unitary_curve_jets.py)

### M0081

**[An explicit three-variable rational diagonal for Christol's ninths](preprints/an-explicit-three-variable-rational-diagonal-for-christols-ninths-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

The paper gives a rational function over $\mathbb Q$ whose full Taylor diagonal is Christol’s ${}_3F_2(1/9,4/9,5/9;1/3,1;t)$. Three variables are minimal. Theorem 1.1 gives the function by a trace of size six. A cubic map and a change of residue coordinates give the full coefficient identity. Theorem 1.2 treats upper parameters $\rho-1/3,\rho,1-\rho$ with the same lower parameters for every rational $\rho$. The accompanying program generates the full numerator and denominator for the ninths.

Jordan previously established existence for the ninths. The program expands the explicit quotient. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

[M0081 record and build](preprints/an-explicit-three-variable-rational-diagonal-for-christols-ninths-2026-12-31/README.md) · [LaTeX](preprints/an-explicit-three-variable-rational-diagonal-for-christols-ninths-2026-12-31/build/main.tex) · Related [M0077](#m0077) · [M0078](#m0078) · [M0073](#m0073) · [M0075](#m0075)

**Print** · [Self-contained edition](prints/an-explicit-rational-diagonal-for-christols-series-2027-01-01/README.md)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [christol_ninths.py](checks/christol_ninths.py)

### M0082

**[A degree-seven map and an explicit rational diagonal in four variables](preprints/a-degree-seven-map-and-an-explicit-rational-diagonal-in-four-variables-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

An explicit trace gives a four-variable rational diagonal for ${}_4F_3(2/15,6/15,8/15,9/15;1/3,1,1;t)$. Theorem 1.1 treats the upper parameters $b-\delta,b+\delta,2\delta,1-2\delta$ with lower parameters $b,1,1$, for $b=1/3,2/3$ and every rational $\delta$. The trace for the displayed example has size 24. The surface statement has additional hypotheses.

The evaluator uses exact arithmetic. Its coefficient tests are finite. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

[M0082 record and build](preprints/a-degree-seven-map-and-an-explicit-rational-diagonal-in-four-variables-2026-12-31/README.md) · [LaTeX](preprints/a-degree-seven-map-and-an-explicit-rational-diagonal-in-four-variables-2026-12-31/build/main.tex) · Related [M0078](#m0078) · [M0076](#m0076) · [M0059](#m0059) · [M0081](#m0081)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [degree_seven.py](checks/degree_seven.py)

### M0083

**[Two Kummer twists and hypergeometric diagonals of height three](preprints/two-kummer-twists-and-hypergeometric-diagonals-of-height-three-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

For each fixed rank the paper proposes a finite computable exceptional set of nonresonant height-three residue tuples. Outside that set global boundedness implies a rational diagonal in exactly four variables. Theorem 1.3 permits moving intervals, auxiliary characters and matched pairs. Two successive Kummer twists lead to a variation of weight one and a surface realization.

The paper gives an existence proof. It does not enumerate or settle the exceptions. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

[M0083 record and build](preprints/two-kummer-twists-and-hypergeometric-diagonals-of-height-three-2026-12-31/README.md) · [LaTeX](preprints/two-kummer-twists-and-hypergeometric-diagonals-of-height-three-2026-12-31/build/main.tex) · Related [M0047](#m0047) · [M0077](#m0077) · [M0078](#m0078)

- No associated Lean proof.

### M0084

**[Torus deformations and rational diagonals of hypergeometric series](preprints/torus-deformations-and-rational-diagonals-of-hypergeometric-series-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

A sufficient condition at arbitrary height $h\ge2$ asks for $h-2$ independent simultaneous deformations preserving all unit ordering inequalities. Theorem 1.1 proposes a realization in cohomological degree $h-1$ and a rational diagonal in exactly $h+1$ variables. The proof uses a signed strip lemma and the support of a perverse sheaf of Euler characteristic one.

For each fixed rank and height $h\ge3$, the possible exceptions lie in an effective finite union of torsion cosets of dimension at most $h-3$. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

[M0084 record and build](preprints/torus-deformations-and-rational-diagonals-of-hypergeometric-series-2026-12-31/README.md) · [LaTeX](preprints/torus-deformations-and-rational-diagonals-of-hypergeometric-series-2026-12-31/build/main.tex) · Related [M0083](#m0083) · [M0047](#m0047) · [M0078](#m0078)

- No associated Lean proof.

### M0085

**[Moving integer slots in hypergeometric systems and three diagonal certificates](preprints/moving-integer-slots-in-hypergeometric-systems-and-three-diagonal-certificates-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

The paper allows motion of the integral lower slots in the torus test for nonresonant hypergeometric series. A construction using jumps supplies auxiliary characters. Three upper lists with denominator 24 and lower parameters $1/4,1,1$ satisfy the resulting test for diagonality in four variables.

The argument uses M0084. The accompanying computation tests precisely three certificates. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

[M0085 record and build](preprints/moving-integer-slots-in-hypergeometric-systems-and-three-diagonal-certificates-2026-12-31/README.md) · [LaTeX](preprints/moving-integer-slots-in-hypergeometric-systems-and-three-diagonal-certificates-2026-12-31/build/main.tex) · Related [M0083](#m0083) · [M0084](#m0084)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [short_certificates.py](checks/short_certificates.py)

### M0086

**[Short coset expansions and hypergeometric diagonals of height three](preprints/short-coset-expansions-and-hypergeometric-diagonals-of-height-three-2026-12-31/paper.pdf)**

Preprint · 31 December 2026

The paper bounds the number of signed arithmetic cosets required to present a residue divisor of bounded sawtooth energy, independently of rank and denominator. Using the arc criterion of M0083, the height-three application reduces every rank to a single computable finite set of normalized primitive series, up to integral shifts and inverse images under multiplication on the circle.

The exceptional set is neither enumerated nor settled. The energy estimates and the finite-family construction are independent of the geometric input. The general conjecture remains open in this work. ChatGPT generated the arguments and manuscript. Internal AI review only. No independent human peer review or priority claim.

[M0086 record and build](preprints/short-coset-expansions-and-hypergeometric-diagonals-of-height-three-2026-12-31/README.md) · [LaTeX](preprints/short-coset-expansions-and-hypergeometric-diagonals-of-height-three-2026-12-31/build/main.tex) · Related [M0083](#m0083) · [M0084](#m0084) · [M0085](#m0085)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [coset_identities.py](checks/coset_identities.py), [coset_example.py](checks/coset_example.py), [coset_example.json](checks/coset_example.json)

### M0087

**[Blocks and sections of $P$-recursive sequences modulo prime powers](preprints/blocks-and-sections-of-p-recursive-sequences-modulo-prime-powers-2027-01-01/paper.pdf)**

Preprint · 1 January 2027

Every integer $P$-recursive sequence has linear subword complexity modulo a fixed prime power. For modulus $M$ the sharp general upper bound is $O(n^{\omega(M)})$, where $\omega(M)$ counts distinct prime divisors. In particular this answers the parity growth question of Garrabrant and Pak. We give a uniform bound on the number of generators of the module spanned by all sections at a single depth. It is linear in the precision and independent of the prime and depth. The proof combines polynomial approximations to residue classes with an elementary differential operator dimension count. The argument also gives an optimal order bound for cubic patterns in multivariate $D$-finite series. We bound the number of nonzero finite poles in rational reductions by the recurrence width and explain the additional uniformity needed for Christol's conjecture.

ChatGPT generated the arguments and manuscript. No independent human peer review, formal verification or priority claim.

[M0087 record and build](preprints/blocks-and-sections-of-p-recursive-sequences-modulo-prime-powers-2027-01-01/README.md) · [LaTeX](preprints/blocks-and-sections-of-p-recursive-sequences-modulo-prime-powers-2027-01-01/build/main.tex) · Related [M0075](#m0075) · [M0073](#m0073)

- No associated Lean proof.

### M0088

**[Torus support and splitting of globally bounded hypergeometric series in every height](preprints/torus-support-and-splitting-of-globally-bounded-hypergeometric-series-in-every-height-2027-01-01/paper.pdf)**

Preprint · 1 January 2027

We propose a reduction for nonresonant rational hypergeometric series of arbitrary rank at fixed height $h$. A compressed family with at least $h-1$ independent parameters, counting the cut, either supplies a diagonal in $h+1$ rational variables or gives a Hadamard factorization of the normalized series into two globally bounded kernels of smaller heights. At height three only the first outcome occurs. At every fixed height the remaining problems reduce recursively to finitely many geometric realizations of fixed variations on tori of dimension at most $h-2$. The principle in the proof is that a proper support in a Mellin transform of Euler characteristic one either forces a smaller torus or splits off a hypergeometric factor. The remaining geometric realizations are not proved here.

The full Christol conjecture remains open in this work. ChatGPT generated the arguments and manuscript. No independent human peer review, formal verification or priority claim.

[M0088 record and build](preprints/torus-support-and-splitting-of-globally-bounded-hypergeometric-series-in-every-height-2027-01-01/README.md) · [LaTeX](preprints/torus-support-and-splitting-of-globally-bounded-hypergeometric-series-in-every-height-2027-01-01/build/main.tex) · Related [M0084](#m0084) · [M0086](#m0086) · [M0083](#m0083)

- No associated Lean proof.

### M0089

**[Rational diagonals and the periods of pointed curves at a split degeneration](preprints/rational-diagonals-and-the-periods-of-pointed-curves-at-a-split-degeneration-2027-01-01/paper.pdf)**

Preprint · 1 January 2027

We study D-finite series over a number field that are algebraic over fields of absolute and relative periods of curves, allowing punctures and moving algebraic endpoints. If the coefficients are integral at infinitely many finite places, the series is a rational diagonal under the geometric hypotheses below. The smooth projective curve must have full symplectic monodromy and admit a split semistable limit with rational normalization components after finite base change. We identify the subfield integral away from finitely many of the specified places. Its D-finite elements are polynomial in normalized integrals around nodes and their pairings with paths, with algebraic coefficients. For positive degree $d$ in the resulting graded algebra the least number of rational diagonal variables is $d+2$. Independent mixed coordinates remain algebraically independent over semisimple period fields. Examples include families with arbitrarily many independent paths in every positive genus and a pencil of plane quartics.

The result requires a presentation over the specified period field. The general Christol conjecture remains open here. ChatGPT generated the mathematical arguments, manuscript and finite checks. Internal AI review only. No independent human peer review, formal verification or priority claim.

[M0089 record and build](preprints/rational-diagonals-and-the-periods-of-pointed-curves-at-a-split-degeneration-2027-01-01/README.md) · [LaTeX](preprints/rational-diagonals-and-the-periods-of-pointed-curves-at-a-split-degeneration-2027-01-01/build/main.tex) · Related [M0077](#m0077) · [M0044](#m0044) · [M0047](#m0047)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [quartic_pencil.py](checks/quartic_pencil.py), [curve_period_orders.py](checks/curve_period_orders.py), [nodal_character.py](checks/nodal_character.py)

### M0094

**[Algebraic series as Laurent constant terms](preprints/algebraic-series-as-laurent-constant-terms-2027-01-01/paper.pdf)**

Preprint · 1 January 2027

The paper gives a finite test for the coefficients of an algebraic series over $\mathbb Q$ to be constant terms of $QP^n$ for Laurent polynomials $P,Q$ over $\mathbb Q$. This addresses [Question 1.7 of Bostan, Straub and Yurkevich](https://arxiv.org/pdf/2212.10116v3#page=5). For a finite sum the proposed minimum is the number of finite poles of the rational average plus the dimension of an inertia-fixed space. Two variables suffice per term. For balanced integral factorial ratios of height one the possibilities are precisely binomial and super Catalan ratios. The sequence $(8n)!n!/((4n)!(3n)!(2n)!)$ in [Yurkevich’s Question 10.46](https://homepage.univie.ac.at/herwig.hauser/Publications/yurkevich%20dissertation%202023.pdf#page=187) is excluded even from finite sums. The proof uses invariant cycles, interpolation of principal parts and simply laced root systems.

The general hypergeometric question and Christol’s conjecture remain open here. ChatGPT generated the arguments, paper and separate finite calculation. Internal AI review only. No independent human peer review, formal verification or priority claim.

[M0094 record and build](preprints/algebraic-series-as-laurent-constant-terms-2027-01-01/README.md) · [LaTeX](preprints/algebraic-series-as-laurent-constant-terms-2027-01-01/build/main.tex) · Related [M0044](#m0044) · [M0087](#m0087) · [M0081](#m0081)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [algebraic_ct.py](checks/algebraic_ct.py)

## Chow motives

Permutation projectors and the action of correspondences on cycles give criteria for Kimura finite-dimensionality.

### M0049

**[Spectral multiplicities and Chow identities for K3 surfaces](preprints/spectral-multiplicities-and-chow-identities-for-k3-surfaces-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

Given an endomorphism with disjoint even and odd Betti spectra, the paper proposes a criterion for Kimura finiteness on the $(m+1)$st tensor power, where $m$ is the largest algebraic multiplicity. It gives a lifting test for families of correspondences and proves a sixth-power identity for complex projective K3 surfaces with a non-symplectic automorphism of order eleven. For a fixed finite automorphism group on a K3 surface, it relates finiteness to injectivity of the cycle class map on the divisor and graph rings of all powers.

The K3 argument uses the invariant lattice classification, a product-of-curves construction and Kawabe’s Jacobian theorem. The general Kimura conjecture remains open. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

[M0049 record and build](preprints/spectral-multiplicities-and-chow-identities-for-k3-surfaces-2026-12-30/README.md) · [LaTeX](preprints/spectral-multiplicities-and-chow-identities-for-k3-surfaces-2026-12-30/build/main.tex) · Related [M0039](#m0039) · [M0050](#m0050)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [chow_spectral.py](checks/chow_spectral.py)

### M0050

**[A Chow-action test without a given parity projector](preprints/a-chow-action-test-without-a-given-parity-projector-2026-12-30/paper.pdf)**

Preprint · December 30, 2026 (revision 1)

For a smooth complex projective variety the paper tests Kimura finiteness by the action of a correspondence on low-dimensional cycles on one power. It gives an explicit parity projector and a nilpotence bound in terms of the Betti dimensions. A weaker test on the Abel–Jacobi kernel detects finiteness via factorization through curves and M0051. For odd tensor degrees, numerical classes detect the obstruction to parity recovery and allow a smaller test after removing Tate summands. For K3 surfaces the paper reduces a mixed zero-cycle relation to a condition on one generic tuple and gives a formal obstruction to deriving it from individual point identities.

Existence of the required correspondence in general remains open. The model is a formal example outside Chow motives. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

[M0050 record and build](preprints/a-chow-action-test-without-a-given-parity-projector-2026-12-30/README.md) · [LaTeX](preprints/a-chow-action-test-without-a-given-parity-projector-2026-12-30/build/main.tex) · Related [M0049](#m0049) · [M0051](#m0051)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [chow_parity.py](checks/chow_parity.py)

### M0051

**[Detecting Kimura finiteness with a single hook Schur functor](preprints/detecting-kimura-finiteness-with-a-single-hook-schur-functor-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

For any fixed hook partition, the paper gives an argument that a rational complex Chow motive is Kimura finite if and only if its image under the corresponding Schur functor is Kimura finite. The criterion includes each positive symmetric and exterior power. A second criterion uses containment of low-dimensional cycle classes in images of countably many fixed correspondences. Only finitely many source varieties are then needed if new maps, twists and Tate terms are allowed.

The nonhook counterexample concerns complexes outside Chow motives. The required geometric coverage in general remains open. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

[M0051 record and build](preprints/detecting-kimura-finiteness-with-a-single-hook-schur-functor-2026-12-30/README.md) · [LaTeX](preprints/detecting-kimura-finiteness-with-a-single-hook-schur-functor-2026-12-30/build/main.tex) · Related [M0050](#m0050) · [M0049](#m0049)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [hook_checks.py](checks/hook_checks.py)

### M0054

**[When a Schur functor detects Kimura finiteness](preprints/when-a-schur-functor-detects-kimura-finiteness-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

For a rational complex Chow motive, the paper detects Kimura finiteness from a single Schur image whose Betti realization is nonzero. It gives a larger range of partitions under a sign hypothesis, a polynomial relation for parity lifts and a tensor product criterion when both realizations are nonzero.

The formal boundary examples use complexes outside Chow motives. The general finiteness conjecture remains open. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

[M0054 record and build](preprints/when-a-schur-functor-detects-kimura-finiteness-2026-12-30/README.md) · [LaTeX](preprints/when-a-schur-functor-detects-kimura-finiteness-2026-12-30/build/main.tex) · Related [M0051](#m0051) · [M0050](#m0050)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [schur_checks.py](checks/schur_checks.py)

### M0055

**[Even tensor degrees and square-trivial Chow motives](preprints/even-tensor-degrees-and-square-trivial-chow-motives-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

Following the contributor’s revision of M0050, this paper studies the even-degree parity test when a power factors through Tate and curve motives. Numerical correspondences on the square detect the obstruction. For all self-transpose summands, the analogous test using numerical classes on the original variety is equivalent to triviality of the two-torsion in the Picard group of rational complex Chow motives.

The paper does not establish the two-torsion conjecture. The converse uses arbitrary self-transpose summands. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0055 record and build](preprints/even-tensor-degrees-and-square-trivial-chow-motives-2026-12-30/README.md) · [LaTeX](preprints/even-tensor-degrees-and-square-trivial-chow-motives-2026-12-30/build/main.tex) · Related [M0050](#m0050) · [M0051](#m0051)

- No associated Lean proof.

### M0056

**[Cyclotomic periods and Chow motives of K3 surfaces](preprints/cyclotomic-periods-and-chow-motives-of-k3-surfaces-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

The paper gives a transfer argument for complex projective K3 surfaces with a finite-order automorphism acting on the holomorphic two-form with order divisible by an odd prime. The conclusion is a rational Chow motive of abelian type. For rational Hodge isometries of odd prime order the argument uses a rank bound or a comparison of Hermitian determinants.

The transfer uses explicit product models, Landherr’s classification and the motivic isogeny theorem of Huybrechts. It does not treat arbitrary K3 surfaces. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0056 record and build](preprints/cyclotomic-periods-and-chow-motives-of-k3-surfaces-2026-12-30/README.md) · [LaTeX](preprints/cyclotomic-periods-and-chow-motives-of-k3-surfaces-2026-12-30/build/main.tex) · Related [M0049](#m0049) · [M0054](#m0054)

- No associated Lean proof.

### M0060

**[A generalized inverse on the square and the Lefschetz standard conjecture](preprints/a-generalized-inverse-on-the-square-and-the-lefschetz-standard-conjecture-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

For a polarized smooth complex projective variety, the paper asks whether one algebraic inner inverse on the square suffices for the Lefschetz standard conjecture on the variety. The proposed equivalence uses an inverse on total cohomology without assuming algebraic parity projectors. A second criterion compares numerical traces with a bound from Betti numbers.

The argument builds on Wang’s square and rank methods. General existence of the inverse and equality in the bound remain open. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

[M0060 record and build](preprints/a-generalized-inverse-on-the-square-and-the-lefschetz-standard-conjecture-2026-12-30/README.md) · [LaTeX](preprints/a-generalized-inverse-on-the-square-and-the-lefschetz-standard-conjecture-2026-12-30/build/main.tex) · Related [M0062](#m0062) · [M0055](#m0055)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [square_checks.py](checks/square_checks.py)

### M0061

**[Permutation projectors and numerical vanishing for Chow motives](preprints/permutation-projectors-and-numerical-vanishing-for-chow-motives-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

Over the complex numbers, the paper relates universal Kimura finiteness with rational coefficients to the absence of nonzero Chow motives with zero numerical image. The proposed equivalence tests one rectangular permutation projector per smooth projective variety. A separate growth criterion applies to individual motives.

The proof uses Ayoub’s hypersurface generation and the numerical weight complex. The universal vanishing condition remains open. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

[M0061 record and build](preprints/permutation-projectors-and-numerical-vanishing-for-chow-motives-2026-12-30/README.md) · [LaTeX](preprints/permutation-projectors-and-numerical-vanishing-for-chow-motives-2026-12-30/build/main.tex) · Related [M0054](#m0054) · [M0062](#m0062)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [permutation_checks.py](checks/permutation_checks.py)

### M0062

**[Detection of zero objects and the Lefschetz standard conjecture](preprints/detection-of-zero-objects-and-the-lefschetz-standard-conjecture-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

Assume that passing from rational Betti homological motives over the complex numbers to numerical motives never sends a nonzero object to zero. Under this universal hypothesis the paper derives the Lefschetz standard conjecture using a symmetric tensor section, vanishing cycles and a rank comparison on even cohomology. The resulting equivalence concerns projectors modulo homological equivalence.

The paper adapts Wang’s hypersurface argument. It does not prove the zero-object hypothesis or the standard conjectures unconditionally. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0062 record and build](preprints/detection-of-zero-objects-and-the-lefschetz-standard-conjecture-2026-12-30/README.md) · [LaTeX](preprints/detection-of-zero-objects-and-the-lefschetz-standard-conjecture-2026-12-30/build/main.tex) · Related [M0060](#m0060) · [M0061](#m0061)

- No associated Lean proof.

### M0063

**[Symmetry of zero-cycles on K3 surfaces with cyclotomic action](preprints/symmetry-of-zero-cycles-on-k3-surfaces-with-cyclotomic-action-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

The paper addresses Voisin’s conjecture that degree-zero zero-cycles on a complex projective K3 surface commute under exterior product. It gives an integral proof when a finite-order automorphism acts on the holomorphic two-form with order divisible by an odd prime. The argument also treats Gaussian multiplication in transcendental rank at most ten and rank twelve with determinant class −1. It gives a mixed-surface identity and a Chow factorization through twisted surfaces.

The transfer uses the internal preprint M0056 and Huybrechts’s motivic isogeny theorem. The case of arbitrary K3 surfaces remains open here. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No priority claim.

[M0063 record and build](preprints/symmetry-of-zero-cycles-on-k3-surfaces-with-cyclotomic-action-2026-12-30/README.md) · [LaTeX](preprints/symmetry-of-zero-cycles-on-k3-surfaces-with-cyclotomic-action-2026-12-30/build/main.tex) · Related [M0056](#m0056) · [M0050](#m0050)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [voisin_checks.py](checks/voisin_checks.py)

### M0066

**[Algebraic tensors and finite image objects on powers of a K3 surface](preprints/algebraic-tensors-and-finite-image-objects-on-powers-of-a-k3-surface-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

Let $S$ be a complex projective K3 surface of transcendental rank $r$. Algebraic Betti classes on all powers are generated from the $r$th power by products, permutations, contractions and restriction to points. For disjoint products up to permutation, at most 63 factors suffice. The paper locates square-trivial objects on the $r$th power and describes a volume obstruction under algebraicity of totally real multiplication.

The bounds do not determine the algebraic classes or settle Kahn’s conjecture. The finite check concerns abstract orbits only. ChatGPT generated the arguments, manuscript and check. Internal AI review only. No priority claim.

[M0066 record and build](preprints/algebraic-tensors-and-finite-image-objects-on-powers-of-a-k3-surface-2026-12-30/README.md) · [LaTeX](preprints/algebraic-tensors-and-finite-image-objects-on-powers-of-a-k3-surface-2026-12-30/build/main.tex) · Related [M0055](#m0055) · [M0054](#m0054)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [volume_orbits.py](checks/volume_orbits.py)

### M0067

**[Moving products of curves and the alternating square of a K3 surface](preprints/moving-products-of-curves-and-the-alternating-square-of-a-k3-surface-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

Consider a projective K3 surface with full special orthogonal Hodge group on its rank-21 transcendental part. The paper relates algebraicity of the Kuga–Satake map to nonzero projected Gysin from a family of products of curves and bounds the genera and local monodromy of witnesses. For very general polarized K3 surfaces of genera 2 through 10 and 12, a nonzero algebraic map from the alternating square to twisted surface cohomology is equivalent to symmetry of degree-zero cycles.

The existence of a witness remains open. The double-plane obstruction treats specified supports. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0067 record and build](preprints/moving-products-of-curves-and-the-alternating-square-of-a-k3-surface-2026-12-30/README.md) · [LaTeX](preprints/moving-products-of-curves-and-the-alternating-square-of-a-k3-surface-2026-12-30/build/main.tex) · Related [M0063](#m0063) · [M0050](#m0050) · [M0066](#m0066)

- No associated Lean proof.

### M0068

**[The Lefschetz standard conjecture for fibre powers of pencils](preprints/the-lefschetz-standard-conjecture-for-fibre-powers-of-pencils-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

Let $A$ be a smooth complex projective variety satisfying the Lefschetz standard conjecture $B$. The paper gives smooth projective models satisfying $B$ for all fibre powers of a general sufficiently high Lefschetz pencil on $A$. The procedure iterates. It also constructs a single family through any finite list of primitively polarized K3 surfaces of the same degree, with $B$ on the specified models of every fibre power.

On the determinant cover the unconditional range is through the twentieth power. With a Picard-number-20 reference fibre, the next case is equivalent to numerical nonvanishing of a specified class on a 43-fold. Universal $B$ remains open. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0068 record and build](preprints/the-lefschetz-standard-conjecture-for-fibre-powers-of-pencils-2026-12-30/README.md) · [LaTeX](preprints/the-lefschetz-standard-conjecture-for-fibre-powers-of-pencils-2026-12-30/build/main.tex) · Related [M0060](#m0060) · [M0062](#m0062) · [M0066](#m0066) · [M0067](#m0067)

- No associated Lean proof.

### M0071

**[Odd toric rank and the standard conjectures on abelian families](preprints/odd-toric-rank-and-the-standard-conjectures-on-abelian-families-2026-12-30/paper.pdf)**

Preprint · December 30, 2026

Consider a finite list of abelian schemes on a common open complex curve with geometrically simple generic fibres, each admitting a semistable degeneration of odd toric rank. The paper gives a coroot parity argument for full symplectic type over the endomorphism field. One finite cover suffices to construct smooth projective models satisfying the Lefschetz standard conjecture for all mixed fibre powers. The arithmetic theorem gives Hodge and geometric Tate generation by divisors on mixed powers over number fields.

For a totally real geometric endomorphism field, oddness after dividing the toric rank by its degree suffices. The geometric Hodge assertion concerns very general fibres. The argument uses M0068 and does not prove the universal standard conjectures. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0071 record and build](preprints/odd-toric-rank-and-the-standard-conjectures-on-abelian-families-2026-12-30/README.md) · [LaTeX](preprints/odd-toric-rank-and-the-standard-conjectures-on-abelian-families-2026-12-30/build/main.tex) · Related [M0068](#m0068) · [M0062](#m0062) · [M0064](#m0064)

- No associated Lean proof.

## Hodge classes and algebraic support

The geometric support of a rational class and its realization by an algebraic cycle can be tested separately on an open variety.

### M0052

**[Weight reduction, geometric coniveau, and the Hodge conjecture for projective complements](preprints/weight-reduction-geometric-coniveau-and-the-hodge-conjecture-for-projective-complements-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For a smooth closed subvariety of codimension $c$ in complex projective space, inverse residue on the kernel of ambient pushforward increases geometric coniveau by exactly $c-1$. The proposed construction preserves the specified class and bounds the degree of its support. On complements of smooth cubic hypersurfaces of dimension $d$ at least three, a single hypersurface of degree at most five supports all the cohomology in degree $d+1$.

A contributor supplied the projective residue reduction, the closure argument and the tangent plane example. The general support assertion for rational Hodge classes is equivalent to the rational Hodge conjecture and remains open. ChatGPT developed the further arguments and prepared the manuscript. Internal AI review only. No priority claim.

[M0052 record and build](preprints/weight-reduction-geometric-coniveau-and-the-hodge-conjecture-for-projective-complements-2026-12-30/README.md) · [LaTeX](preprints/weight-reduction-geometric-coniveau-and-the-hodge-conjecture-for-projective-complements-2026-12-30/build/main.tex) · Related [M0053](#m0053) · [M0044](#m0044) · [M0047](#m0047)

- No associated Lean proof.

### M0053

**[Prescribing support and regulator ranks on complements of smooth surfaces](preprints/prescribing-support-and-regulator-ranks-on-complements-of-smooth-surfaces-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For a smooth fourfold minus a smooth complete intersection surface, consider the rational Tate classes in degree five, the subspace supported in codimension two and the higher Chow regulator image. The paper proposes that the three successive dimensions can be prescribed independently. It constructs a single surface realizing a finite list of classes in the Abel–Jacobi kernel with no extra Tate classes. The fourfold can be the fourth power of a curve that varies with the list.

The question arose from a contributor’s proposed support test. The examples distinguish algebraic equivalence from rational equivalence on general ambient varieties. They leave the rational Hodge conjecture for smooth projective varieties open. ChatGPT developed the further arguments and prepared the manuscript. Internal AI review only. No priority claim.

[M0053 record and build](preprints/prescribing-support-and-regulator-ranks-on-complements-of-smooth-surfaces-2026-12-30/README.md) · [LaTeX](preprints/prescribing-support-and-regulator-ranks-on-complements-of-smooth-surfaces-2026-12-30/build/main.tex) · Related [M0052](#m0052) · [M0047](#m0047)

- No associated Lean proof.

### M0057

**[Dense variation of higher Chow images on a fixed fourfold](preprints/dense-variation-of-higher-chow-images-on-a-fixed-fourfold-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

In one simply connected projective fourfold with no odd rational cohomology, consider complements of smooth complete intersection surfaces. The paper proposes a connected family in which a marked space of Tate classes and its subspace supported in codimension two stay fixed. Every rational subspace of the supported part occurs as the exact higher Chow image on a dense set of parameters in the complex topology.

The image vanishes at very general parameters. The construction uses Fakhruddin’s theorem on generic abelian fivefolds. It concerns open varieties and leaves the rational Hodge conjecture open. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0057 record and build](preprints/dense-variation-of-higher-chow-images-on-a-fixed-fourfold-2026-12-30/README.md) · [LaTeX](preprints/dense-variation-of-higher-chow-images-on-a-fixed-fourfold-2026-12-30/build/main.tex) · Related [M0053](#m0053) · [M0052](#m0052)

- No associated Lean proof.

### M0058

**[The least degree of a support on a very general cubic threefold complement](preprints/the-least-degree-of-a-support-on-a-very-general-cubic-threefold-complement-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

A cone over a discriminant quintic supports the fourth cohomology of the complement of a smooth cubic threefold. The paper proposes that for a very general complex cubic threefold every hypersurface of degree at most four supports only the zero class. This would make five the minimum for each nonzero rational class.

The lower bound uses the geometry of the intermediate Jacobian and the Fano surface. It is stated for very general cubic threefolds. The finite checks concern the Hilbert function and ruling bounds. ChatGPT generated the arguments and manuscript. Internal AI review only. No priority claim.

[M0058 record and build](preprints/the-least-degree-of-a-support-on-a-very-general-cubic-threefold-complement-2026-12-30/README.md) · [LaTeX](preprints/the-least-degree-of-a-support-on-a-very-general-cubic-threefold-complement-2026-12-30/build/main.tex) · Related [M0052](#m0052) · [M0057](#m0057)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [cubic_support.py](checks/cubic_support.py)

## Arithmetic of flat sections

Reduction modulo primes tests integrality of differential equations and the position of fixed classes in filtered cohomology.

### M0064

**[A rank bound for the conjugate filtration on abelian varieties](preprints/a-rank-bound-for-the-conjugate-filtration-on-abelian-varieties-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

Let $D$ be a fixed subspace of first de Rham cohomology of an abelian variety over a number field. The paper proposes that the upper prime-weighted mean dimension of its intersection after reduction with the Frobenius image is at most $\dim(D)/2$. The leading constant is attained in every dimension. A tensor extension gives the vanishing in the above-middle range of Ogus’s conjugate-filtration problem for cohomology of abelian type.

The argument uses jet interpolation on an additive extension and estimates from arithmetic geometry. It leaves the middle-index algebraicity problem open. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0064 record and build](preprints/a-rank-bound-for-the-conjugate-filtration-on-abelian-varieties-2026-12-30/README.md) · [LaTeX](preprints/a-rank-bound-for-the-conjugate-filtration-on-abelian-varieties-2026-12-30/build/main.tex) · Related [M0065](#m0065) · [M0040](#m0040) · [M0069](#m0069)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [conjugate_rank.py](checks/conjugate_rank.py)

### M0065

**[Taylor denominators for Gauss–Manin connections with a fibre of abelian type](preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

At a smooth point of a smooth projective family, suppose the marked fibre cohomology is of abelian type for motivated correspondences. For horizontal germs in tensor constructions the paper proposes the algebraicity criterion of Lam and Litt with arbitrary initial vector. Over a number field a nonalgebraic germ must have a denominator through degree $Cp$ at a set of places of positive lower weighted density.

The density proof uses M0064. The explicit prime-distribution error uses the extended Riemann hypothesis separately. The theorem makes no assertion for arbitrary singular points or for nongeometric equations. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0065 record and build](preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/README.md) · [LaTeX](preprints/taylor-denominators-for-gauss-manin-connections-with-a-fibre-of-abelian-type-2026-12-30/build/main.tex) · Related [M0064](#m0064) · [M0047](#m0047) · [M0069](#m0069)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [legendre_jets.py](checks/legendre_jets.py)

### M0069

**[Integral horizontal germs at a semistable limit of abelian type](preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/paper.pdf)**

Preprint · 30 December 2026 (revision 1)

Consider a tensor subquotient of smooth projective Gauss–Manin cohomology over a number field. At a strictly semistable boundary, assume the weight-graded limit motives are of abelian type. The proposed algebraicity criterion uses the tensor estimate of M0064 and finite local monodromy on the entire solution system. It needs no diagonal presentation. For irreducible systems with connected monodromy the paper gives a criterion for bounded denominators in the presence of logarithms. Section 9 proves agreement with Christol’s integrality test for nonresonant rational hypergeometric equations, including other local eigenlines. Section 10 computes successive denominator jumps along Frobenius orbits and gives all prime exponents of the running denominator for a rank-four companion.

The hypergeometric calculation is independent of M0064. The full geometric criterion retains its hypotheses. A surface realization of the rank-four example in M0059 would require geometric genus at least six. Existence of such a realization and the general conjectures of André and Christol remain open here. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0069 record and build](preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/README.md) · [LaTeX](preprints/integral-horizontal-germs-at-a-semistable-limit-of-abelian-type-2026-12-30/build/main.tex) · Related [M0070](#m0070) · [M0065](#m0065) · [M0064](#m0064) · [M0044](#m0044) · [M0059](#m0059)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [semistable_jets.py](checks/semistable_jets.py), [christol_jumps.py](checks/christol_jumps.py)

### M0070

**[Exact Taylor denominators at a Hodge–Tate limit](preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

This standalone note strengthens the split Tate criterion of M0069. It assumes diagonal Hodge types on the graded limit of the ambient geometric tensor. It needs neither the tensor estimate of M0064 nor a motivated splitting of the limit. For a fixed algebraic initial vector of depth $k$ in a simple system with largest logarithm exponent $n$, the proposed maximum vector coefficient norm below degree $p^s$ is $p^{(s-1)(n-k)/2}$ for every $s$ at all sufficiently large places. The proof gives a Frobenius recursion, eventual periodicity of norm increments and a test for scalar growth after finite cover.

The rank-four companion in M0059 has different growth exponents in two prime classes, excluding a realization of its full system under the stated Hodge–Tate hypothesis at zero. Other surface realizations remain possible. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No priority claim.

[M0070 record and build](preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/README.md) · [LaTeX](preprints/exact-taylor-denominators-at-a-hodge-tate-limit-2026-12-30/build/main.tex) · Related [M0069](#m0069) · [M0059](#m0059) · [M0065](#m0065)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [tate_jets.py](checks/tate_jets.py)

### M0072

**[Integral solutions of inhomogeneous hypergeometric equations](preprints/integral-solutions-of-inhomogeneous-hypergeometric-equations-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

Let $L$ be a balanced hypergeometric operator with rational parameters and no upper and lower pair congruent modulo integers. The proposed splitting theorem says that if $Lf=g$ with $g$ rational has a Laurent solution at an algebraic point integral outside a fixed finite set of places, then it has a rational particular solution. If no rational particular solution exists, denominators appear by degree $Cp$ in a specified progression of primes. Under an additional numerical condition, at every sufficiently large prime one sees a denominator divisible by $p^j$ by degree $Cp^j$ for every $j\ge1$. Section 5 gives a case of André’s conjecture at zero. For the rank-four operator in M0059, Section 6 allows any rational power of $1-t$ times a rational right-hand side and reduces diagonality to the homogeneous branch.

The diagonal for that homogeneous rank-four series and both general conjectures remain open here. The height-two diagonal corollary uses Jordan’s Theorem A. ChatGPT generated the arguments, manuscript and finite checks. Internal AI review only. No independent human review or priority claim.

[M0072 record and build](preprints/integral-solutions-of-inhomogeneous-hypergeometric-equations-2026-12-30/README.md) · [LaTeX](preprints/integral-solutions-of-inhomogeneous-hypergeometric-equations-2026-12-30/build/main.tex) · Related [M0069](#m0069) · [M0070](#m0070) · [M0059](#m0059) · [M0044](#m0044)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [inhomogeneous_jets.py](checks/inhomogeneous_jets.py)

### M0073

**[Frobenius jumps and Galois groups of two hypergeometric series](preprints/frobenius-jumps-and-galois-groups-of-two-hypergeometric-series-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

For Christol’s $\,{}_3F_2$ with upper list $(1,4,5)/9$ and the $\,{}_4F_3$ with upper list $(2,6,8,9)/15$, the paper proposes exact splitting groups and algebraic degrees of their reductions at all sufficiently large primes. The geometric groups alternate between multiplicative groups and full two-dimensional linear groups over finite fields. The proof treats mixed lists of distinct rational substitutions vanishing at zero. For the rank-four series the individual degree is $p^4-1$ at $p\equiv 7,13\pmod{15}$ and $p^2-1$ in the remaining large prime classes.

The rank-three result addresses the sufficiently-large-prime version of the prediction in Caruso–Fürnsinn–Vargas-Montoya (2.1.11). The individual finite checks through 211 leave a gap to the unspecified asymptotic threshold. The rank-four rational diagonal remains open. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

[M0073 record and build](preprints/frobenius-jumps-and-galois-groups-of-two-hypergeometric-series-2026-12-30/README.md) · [LaTeX](preprints/frobenius-jumps-and-galois-groups-of-two-hypergeometric-series-2026-12-30/build/main.tex) · Related [M0044](#m0044) · [M0059](#m0059) · [M0069](#m0069) · [M0072](#m0072)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [hypergeometric_frobenius.py](checks/hypergeometric_frobenius.py)

### M0074

**[One horizontal solution and the Lam–Litt integrality conjecture](preprints/one-horizontal-solution-and-the-lam-litt-integrality-conjecture-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

Consider an absolutely irreducible rank-two connection over a number field on the three-punctured line. Suppose its determinant is regular singular with finite monodromy and at least one local monodromy has a repeated eigenvalue. At an algebraic ordinary point, the paper gives an argument that every nonzero algebraic initial vector produces a Taylor denominator by degree $Cp$ at infinitely many finite places of residue characteristic $p$. The paper reduces the general linear question to a rational test on one column, allowing the rank to increase. It also treats certain Gauss–Manin tensors and relates a lift of the reduced kernel line to divisibility of the full derivative matrix. A fixed Legendre system exhibits a sharp loss of one power of $p$.

The full Lam–Litt conjecture remains open in this work. Proposition 9.1 assumes the fixed-line estimate of M0064. Theorem 10.1 assumes the quantitative splitting assertion of M0072. ChatGPT generated the arguments, text and finite checks. Internal AI review only. No independent human verification or priority claim.

[M0074 record and build](preprints/one-horizontal-solution-and-the-lam-litt-integrality-conjecture-2026-12-30/README.md) · [LaTeX](preprints/one-horizontal-solution-and-the-lam-litt-integrality-conjecture-2026-12-30/build/main.tex) · Related [M0064](#m0064) · [M0065](#m0065) · [M0069](#m0069) · [M0070](#m0070) · [M0072](#m0072)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [horizontal_tensors.py](checks/horizontal_tensors.py), [horizontal_lifts.py](checks/horizontal_lifts.py), [horizontal_legendre.py](checks/horizontal_legendre.py)

### M0075

**[Full linear groups from hypergeometric Frobenius graphs](preprints/full-linear-groups-from-hypergeometric-frobenius-graphs-2026-12-30/paper.pdf)**

Preprint · 30 December 2026

Consider globally bounded rational hypergeometric lists with disjoint upper and lower residues, height at least two, connected monodromy $\mathrm{SL}_n$ for $n\ge3$, and no two distinct coefficient rows identified by simultaneous translation. For all sufficiently large primes the paper proposes degree $p^{\ell w}-1$, where $\ell$ is the coefficient cycle length and $w$ the minimum level size. The geometric splitting group contains $\mathrm{SL}_w(\mathbb F_{p^\ell})$ and is the full linear group at height at least three. The argument allows rectangular transitions and distinguishes the minimum of the level counts from the number of persistent integral branches.

For balanced dual rows in height two the determinant is left unspecified. No effective exceptional-prime cutoff or general rational diagonal theorem is claimed. ChatGPT generated the arguments, manuscript and computational checks. Internal AI review only. No independent human peer review or priority claim.

[M0075 record and build](preprints/full-linear-groups-from-hypergeometric-frobenius-graphs-2026-12-30/README.md) · [LaTeX](preprints/full-linear-groups-from-hypergeometric-frobenius-graphs-2026-12-30/build/main.tex) · Related [M0073](#m0073) · [M0069](#m0069) · [M0070](#m0070) · [M0044](#m0044)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [hypergeometric_graphs.py](checks/hypergeometric_graphs.py)

## Computability and mathematical logic

These papers study when infinite problems have computable solutions and how algorithms convert solutions of one problem into solutions of another.

### M0090

**[Computable satisfiability at the Hall bound and universality on one cubic graph](preprints/computable-satisfiability-at-the-hall-bound-and-universality-on-one-cubic-graph-2027-01-01/paper.pdf)**

Preprint · 1 January 2027

For computably presented countable formulas with exactly $k$ distinct variables per clause and occurrence cap $1 \le d \le k$, the paper proposes a classification of computable satisfiability. With complete incidence lists in both directions, a uniform solution procedure exists except at $(k,d)=(2,2)$ and $(3,3)$, where some satisfiable formulas have no computable solution. On one connected cubic incidence graph, changing literal signs encodes almost inclusion of computably enumerable sets under three comparisons of solution difficulty. Every signing in the family has the same sign counts per variable and the same computable approximation with a prescribed error bound on connected samples.

The classification concerns computability on infinite inputs. ChatGPT generated the mathematical arguments, manuscript and checks. Lean covers two finite lemmas in Section 10. The main theorems are proofs by hand. Internal AI review only. No independent human peer review or priority claim.

[M0090 record and build](preprints/computable-satisfiability-at-the-hall-bound-and-universality-on-one-cubic-graph-2027-01-01/README.md) · [LaTeX](preprints/computable-satisfiability-at-the-hall-bound-and-universality-on-one-cubic-graph-2027-01-01/build/main.tex)

- **Lean** · Selected statements · [Reproduction](lean/README.md)
- Compiled · [SATThreshold](lean/STATEMENTS.md#satthreshold)
- [Finite checks and commands](checks/README.md) · [computable_sat.py](checks/computable_sat.py), [cubic_sat.py](checks/cubic_sat.py)

### M0091

**[Local universality and index sets of the Medvedev degrees of effectively closed sets](preprints/local-universality-and-index-sets-of-the-medvedev-degrees-of-effectively-closed-sets-2027-01-01/paper.pdf)**

Preprint · 1 January 2027

The paper proposes a computable lattice embedding of every distributive lattice with computable operations and a $\Sigma^0_3$ presentation of its order into every nontrivial open interval of the Medvedev degrees of nonempty effectively closed subsets of Cantor space. The construction preserves binary meets and joins. It places the countable atomless Boolean algebra, and hence every countable distributive lattice, in each such interval. A separate totalization argument gives index set results and independent control of the two comparisons with an interior degree. The paper addresses a conjecture of Binns and Simpson and three questions of Pallen, and discusses the connection with Selivanov’s precomplete numberings.

ChatGPT generated the arguments and manuscript. The AI use declaration identifies the contributions by section. Internal AI review only. No independent human peer review, formal verification or priority claim.

[M0091 record and build](preprints/local-universality-and-index-sets-of-the-medvedev-degrees-of-effectively-closed-sets-2027-01-01/README.md) · [LaTeX](preprints/local-universality-and-index-sets-of-the-medvedev-degrees-of-effectively-closed-sets-2027-01-01/build/main.tex) · Related [M0090](#m0090)

**Print** · [Self-contained edition](prints/local-universality-and-index-sets-of-the-medvedev-degrees-of-effectively-closed-sets-2027-01-01/README.md)

- No associated Lean proof.

### M0092

**[Splitting and universality below Muchnik degrees of effectively closed sets](preprints/splitting-and-universality-below-muchnik-degrees-of-effectively-closed-sets-2027-01-01/paper.pdf)**

Preprint · 1 January 2027

The paper proposes a splitting theorem for the Muchnik degrees of nonempty effectively closed problems in Baire space. Each nonzero degree is the join of two strictly smaller nonzero degrees. When a hyperarithmetic oracle solves the lower problem but avoids the upper problem, the construction embeds distributive lattices with computable operations and a lightface coanalytic preorder above the lower degree, sending a specified greatest element to the upper degree. The paper also gives a separate sufficient condition for dense splitting. The unrestricted dense splitting question remains open in this work.

ChatGPT generated the arguments, manuscript and finite check. The program tests the paired decoder in Lemma 3. Internal AI review only. No independent human peer review, formal verification or priority claim.

[M0092 record and build](preprints/splitting-and-universality-below-muchnik-degrees-of-effectively-closed-sets-2027-01-01/README.md) · [LaTeX](preprints/splitting-and-universality-below-muchnik-degrees-of-effectively-closed-sets-2027-01-01/build/main.tex) · Related [M0091](#m0091)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [muchnik_streams.py](checks/muchnik_streams.py)

## Frobenius and point counts

Sparse coefficients of differential forms and counts of lattice walks give finite ways to recover zeta functions over finite fields.

### M0093

**[Euler factors from sparse Taylor coefficients of differential forms](preprints/euler-factors-from-sparse-taylor-coefficients-of-differential-forms-2027-01-01/paper.pdf)**

Preprint · 1 January 2027

For a smooth projective curve of genus $g$ over $\mathbb F_q$, a determinant formed from Taylor coefficients of regular differentials on a smooth lift recovers the zeta numerator. The point may lie over an extension. The construction works at nonordinary primes. For $q=p^f>16g^2$, the method uses at most $g^2(fg+1)$ coefficients modulo $p^{fg}$. Truncation of the determinant at degree $g-1$ can fail for infinitely many genera. Degree $\max(g,20)$ suffices over every finite field. Under the integral hypotheses in degree $k<p$, the matrices recover a lattice on crystalline slopes above $k-1$ with its divided Frobenius to prescribed precision. The determinant identifies every rational factor with a reciprocal root of slope below one, including its multiplicity.

The sample count gives no running-time estimate for obtaining large Taylor coefficients. The determinant congruences alone can miss entire factors in higher degree. ChatGPT generated the arguments, manuscript and checks. Internal AI review only. No independent human peer review, formal verification or priority claim.

[M0093 record and build](preprints/euler-factors-from-sparse-taylor-coefficients-of-differential-forms-2027-01-01/README.md) · [LaTeX](preprints/euler-factors-from-sparse-taylor-coefficients-of-differential-forms-2027-01-01/build/main.tex) · Related [M0064](#m0064) · [M0065](#m0065) · [M0070](#m0070)

- No associated Lean proof.
- [Finite checks and commands](checks/README.md) · [sparse_curve.py](checks/sparse_curve.py), [sparse_binary.py](checks/sparse_binary.py)
