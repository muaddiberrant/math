"""Euler factors from sparse Taylor coefficients, odd characteristic. Only Python's standard library is required.

Compare a sparse coefficient decoder in good odd characteristic against
direct counts over F_p, F_{p^2}, and in genus three F_{p^3}. All curves
are given by y^2=Q(x) with Q monic of odd degree and Q(0)=1.
Coefficients are in ascending order. Singular cases must be rejected.
"""
from hashlib import sha256
from itertools import permutations
from math import comb, isqrt
from pathlib import Path


def check(ok, why):
    if not ok:
        raise ArithmeticError(why)


def trim(u):
    while u and not u[-1]:
        u.pop()
    return u


def good(Q, p):
    u = trim([c % p for c in Q])
    v = trim([k * u[k] % p for k in range(1, len(u))])
    while v:
        while len(u) >= len(v):
            j = len(u)-len(v)
            c = u[-1]*pow(v[-1], -1, p) % p
            for i, b in enumerate(v):
                u[i+j] = (u[i+j]-c*b) % p
            trim(u)
        u, v = v, u
    return len(u) == 1


def mul(u, v, modulus, cap=None):
    n = len(u) + len(v) - 1
    if cap is not None:
        n = min(n,cap)
    if not u or not v or n <= 0:
        return []
    w = [0]*n
    for i, x in enumerate(u):
        if x and i < n:
            for j, y in enumerate(v[:n-i]):
                w[i+j] += x*y
    return trim([x % modulus for x in w])


def power(u, e, M):
    z = [1]
    while e:
        if e & 1:
            z = mul(z,u,M)
        e //= 2
        if e:
            u = mul(u,u,M)
    return z


def inverse_root_oracle(Q, p, precision):
    """For H=Q^{-1/2}, compute isolated coefficients by Cartier sections.

    With k=precision-1 write H=Q^k (H/Q^k). Modulo p^(k+1),
    H/Q^k = A(x) (H/Q^k)(x^p) by binomial expansion of
    (1+(Q^p-Q(x^p))/Q(x^p))^{-1/2}. Its tail vanishes. Thus a
    polynomial P representing P H/Q^k is sent to section(P A).
    """
    k, M = precision-1, p**precision
    check((p-1)//2 >= k and Q[0] == 1, "unsupported precision or Q")
    Qp = [0]*(p*(len(Q)-1)+1)
    Qp[::p] = [x % M for x in Q]
    Qpow = power(list(Q),p,M)
    diff = trim([((Qpow[i] if i < len(Qpow) else 0) - x) % M
                 for i,x in enumerate(Qp)])
    check(all(x % p == 0 for x in diff), "Frobenius binomial")
    A = [0]*(k*(len(Qp)-1)+1)
    for ell in range(k+1):
        c = comb(2*ell,ell)*pow(-4,-ell,M)
        part = mul(power(diff,ell,M),power(Qp,k-ell,M),M)
        for i,t in enumerate(part):
            A[i] = (A[i]+c*t) % M
    A = mul(trim(A),power(list(Q),(p-1)//2-k,M),M)
    start = power(list(Q),k,M)

    def coefficient(n):
        if n < 0:
            return 0
        B = start
        while n and B:
            n, digit = divmod(n,p)
            # Only the prescribed coefficient class of the product is needed.
            if n:
                stop = len(A) + len(B) - 1
            else:
                stop = digit + 1
            B = trim([sum(x * A[j-i] for i,x in enumerate(B)
                          if 0 <= j-i < len(A)) % M
                      for j in range(digit,stop,p)])
        return B[0] if B else 0
    return coefficient


def independent_initial_coefficients(Q, length, M):
    """Compute H(4x) by 2QH'+Q'H=0 using exact integer divisions."""
    a = [1]
    for n in range(1,length):
        num = -sum((2*n-i)*Q[i]*4**i*a[n-i]
                   for i in range(1,min(n+1,len(Q))))
        z, rem = divmod(num,2*n)
        check(rem == 0, "non-exact differential recursion")
        a.append(z)
    return [x*pow(4,-i,M) % M for i,x in enumerate(a)]


def decode(Q, p, branch, extra=1, damage=False):
    check(good(Q,p), "singular fibre")
    g = (len(Q)-2)//2
    k = g+extra
    M = p**k
    # At infinity x=t^{-2}. After a fixed rescaling the differentials
    # are t^{2j-2} Q*(t)^{-1/2}dt. At zero use x^{j-1} dx/y.
    if branch == 'infinity':
        poly = [0]*(2*len(Q)-1)
        poly[::2] = Q[::-1]
        indices = list(range(1,2*g,2))
    elif branch == 'zero':
        poly = Q
        indices = list(range(1,g+1))
    else:
        raise ValueError(branch)
    value = inverse_root_oracle(poly,p,k)
    # The two branches can have different initial coefficient matrices.
    table = [[[value(i*p**e-j) for e in range(k+1)] for j in indices]
             for i in indices]
    oracle_test = independent_initial_coefficients(poly, 91, M)
    check(all(value(i) == t for i,t in enumerate(oracle_test)),
          "sparse coefficient disagrees with differential recursion")
    if damage:
        table[0][0][1] += 1
    D = [0]*(k+1)
    for perm in permutations(range(g)):
        sign = (-1)**sum(x > y for i,x in enumerate(perm) for y in perm[i+1:])
        term = [1]
        for i,j in enumerate(perm):
            term = mul(term,table[i][j],M,k+1)
        for j,x in enumerate(term):
            D[j] = (D[j]+sign*x) % M
    check(D[0] == 1, "initial triangular determinant")
    c = [1]
    for j in range(1,g+1):
        q = p**j
        check(4*comb(2*g,j)**2 < q, "Weil lift may not be unique")
        x = -sum(c[j-i]*D[i] for i in range(1,j+1)) % q
        c.append(x-q if 2*x > q else x)
    answer = c + [p**j*c[g-j] for j in range(1,g+1)]
    check(all(sum(answer[i]*D[j-i] for i in range(min(2*g,j)+1)) % p**j == 0
              for j in range(1,k+1)), "higher congruence")
    return tuple(answer)


def trace_deficit(Q,p,f):
    """Independent exhaustive point count over finite extensions.
    Compute the quadratic character as the base Legendre symbol of the
    norm, the determinant of multiplication in the power basis.
    """
    symbols = [0] + [-1]*(p-1)
    for t in range(1,p):
        symbols[t*t % p] = 1
    total = 0
    if f == 1:
        for x in range(p):
            total += symbols[sum(c*pow(x,i,p) for i,c in enumerate(Q)) % p]
    elif f == 2:
        h = symbols.index(-1)
        for x in range(p):
            for y in range(p):
                a,b = 0,0
                for c in Q[::-1]:
                    a,b = (a*x+h*b*y+c) % p,(a*y+b*x) % p
                total += symbols[(a*a-h*b*b) % p]
    elif f == 3:
        # u^3 = r + s u has no root, hence is irreducible.
        r,s = next((r,s) for r in range(1,p) for s in range(1,p)
                   if all((x**3-r-s*x)%p for x in range(p)))
        for x in range(p):
            for y in range(p):
                for z in range(p):
                    a,b,c = 0,0,0
                    for t in Q[::-1]:
                        d = b*z+c*y
                        a,b,c = ((a*x+r*d+t) % p,
                                 (a*y+b*x+s*d+r*c*z) % p,
                                 (a*z+b*y+c*x+s*c*z) % p)
                    norm = (a*((a+c*s)**2-b*(b*s+c*r))
                            -c*r*(b*(a+c*s)-c*(b*s+c*r))
                            +b*r*(b*b-c*(a+c*s)))
                    total += symbols[norm % p]
    else:
        raise ValueError(f)
    # Monic odd degree: one point at infinity.
    return total


def direct_polynomial(Q,p):
    g = (len(Q)-2)//2
    b = [trace_deficit(Q,p,j+1) for j in range(g)]
    c = [1]
    for n in range(1,g+1):
        v,r = divmod(sum(c[n-j]*b[j-1] for j in range(1,n+1)),n)
        check(not r, "Newton identity")
        c.append(v)
    return tuple(c+[p**j*c[g-j] for j in range(1,g+1)])


def same_numerator():
    """Two genus-two fibres with the same zeta function and different H/F^2."""
    for Q, expected in [([1,0,2,1,-1,1], (2,2,3,3)),
                        ([1,2,0,0,0,1], (0,0,0,0))]:
        check(good(Q,5), "singular comparison curve")
        check(direct_polynomial(Q,5) == (1,0,0,0,25), "comparison numerator")
        a = independent_initial_coefficients(Q,10,5)
        B = (a[4],a[3],a[9],a[8])
        check(B == expected, "comparison matrix")
        check((B[0]*B[3]-B[1]*B[2]) % 5 == 0, "rank")
    print("Equal numerators at 5, second quotient dimensions modulo 5 are 3 and 4")


def main():
    same_numerator()
    print("SHA256",sha256(Path(__file__).read_bytes()).hexdigest())
    profiles = set()
    cases = 0
    for Q, primes in [
        ([1,0,0,0,0,1], (67,71,73,79,83,89,97)),
        ([1,1,0,0,0,1], (67,71,73,79,83,89,97)),
        ([1,1,1,0,1,1], (67,71,73,79,83,89,97)),
        ([1,0,0,0,0,0,0,1], (149,151)),
        ([1,1,0,0,0,0,0,1], (149,151))]:
        print("Q",Q)
        for p in primes:
            check(all(p%i for i in range(2,isqrt(p)+1)), "not prime")
            if not good(Q,p):
                print("singular: excluded",p)
                continue
            true = direct_polynomial(Q,p)
            g = (len(Q)-2)//2
            h = max(j for j,c in enumerate(true) if c % p)
            profiles.add((g,h))
            for branch in ('zero','infinity'):
                got = decode(Q,p,branch)
                check(true == got, (Q,p,branch,true,got))
            check(decode(Q,p,'zero',extra=0,damage=True) != true,
                  "perturbation escaped detection")
            print("ok",p,"p-rank",h,"coefficients",*true)
            cases += 1
    check(cases == 25, "missing example")
    check(profiles == {(2,0),(2,1),(2,2),(3,0),(3,3)}, "coverage")
    print("total",cases,"good curve-prime pairs, two branches per pair")
    print("genus and p-rank",sorted(profiles))


if __name__ == "__main__":
    main()
