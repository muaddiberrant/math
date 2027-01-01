"""Finite tests of the two differential orders at ordinary fibres.

Compute formal Gauss--Manin Taylor jets in each example. Compare ranks
of the connected and signed power spans with the proposed answers.
The field prime is large compared to all derivative indices.
"""
from itertools import product, combinations_with_replacement
from math import comb

if not __debug__:
    raise RuntimeError("Use Python without -O or -OO.")

P=1000003
assert P%4==3 and all(P%k for k in range(2,1001))
def general_solve(a, b):
    # Simultaneously solve A x_i = b_i for the supplied columns.
    n=len(a)
    rows=[list(row)+list(col) for row,col in zip(a,zip(*b))]
    for i in range(n):
        pivot=next((j for j in range(i,n) if rows[j][i] % P), None)
        if pivot is None:
            raise ArithmeticError("singular system")
        rows[i],rows[pivot]=rows[pivot],rows[i]
        inv=pow(rows[i][i],-1,P)
        rows[i]=[v*inv%P for v in rows[i]]
        for j,row in enumerate(rows):
            if i!=j and row[i]%P:
                rows[j]=[(u-v*row[i])%P for u,v in zip(row,rows[i])]
    return list(zip(*(row[n:] for row in rows)))

def mul(a,b,L):
    return [sum(x*y for x,y in zip(a[:i+1],b[i::-1]))%P for i in range(L)]

def addrow(pivots, row):
    row=list(row)
    for i,v in enumerate(row):
        if not v:
            continue
        if i not in pivots:
            inv=pow(v,-1,P)
            pivots[i]=[u*inv%P for u in row]
            return
        r=pivots[i]
        for k in range(i,len(row)):
            row[k]=(row[k]-v*r[k])%P

def G0(g):
    a=[1]
    for j in range(1,g+1):
        for _ in range(2):
            a=[(x-32**j*y)%P for x,y in zip(a+[0],[0]+a)]
    return a+[0]

def reduction(poly):
    # In ascending powers of z, columns for T_ji and b_j,i respectively.
    # 2G T_j + 2G*(d b_j/dz) - (dG/dz)*b_j = -z^j G_t.
    n=len(poly)-2
    m=2*n+1
    M=[[0]*m for _ in range(m)]
    for k,v in enumerate(poly):
        for i in range(n):
            M[i+k][i]+=2*v
        for i in range(n+1):
            if i+k:
                M[i+k-1][i+n]+=(2*i-k)*v
    return M

def jets(g,r,L):
    """Solve at a split fibre of the example with a_j=32^j.

    Use Y'=T Y with Y(t0)=I and H_i'=Y^T J E_i with H_i(t0)=0.
    Here E_i is the endpoint term in the incomplete column system.
    Normalizing the solutions changes the frame and translation only.
    """
    n=2*g
    m=2*n+1
    initial=G0(g)
    E=reduction([0]*(n+1)+[-1])
    for t0 in range(1,1024):
        G=initial[:-1]+[-t0]
        sq={b:sum(a*pow(b,k,P) for k,a in enumerate(G))%P for b in range(1,r+1)}
        roots={b:pow(v,(P+1)//4,P) for b,v in sq.items()}
        if any(y*y%P!=sq[b] or not y for b,y in roots.items()):
            continue
        M=reduction(G)
        try:
            row=general_solve(M,[[int(i==n+j+1) for i in range(m)] for j in range(n)])
        except ArithmeticError:
            continue
        break
    else:
        raise ArithmeticError("no ordinary split evaluation")
    matrices=[]
    for h in range(L):
        matrices.append(row)
        row=general_solve(M,[[-sum(x*y for x,y in zip(line,sol))%P for line in E] for sol in row])
    Y=[[[int(i==j)] for j in range(n)] for i in range(n)]
    T=[[[matrices[h][j][i] for h in range(L)] for i in range(n)] for j in range(n)]
    for h in range(L-1):
        nxt=[[sum(sum(x*y for x,y in zip(T[j][k],Y[k][i][::-1]))
              for k in range(n))*pow(h+1,-1,P)%P for i in range(n)] for j in range(n)]
        for i,j in product(range(n),repeat=2):
            Y[i][j].append(nxt[i][j])
    def J(i,j):
        a=i+j+2
        return ([((i-j)*G[a]*pow(2,-1,P))%P if a<=n+1 else 0,
                 (j-i)*pow(2,-1,P)%P if a==n+1 else 0]+[0]*(L-2))
    H=[]
    for b in range(1,r+1):
        # b_j(t,b)/sqrt(G(t,b)). The finite part at the starting branchpoint
        # vanishes after the odd singular terms cancel.
        inv=[pow(roots[b],-1,P)]
        scale=pow(b,n+1,P)*pow(sq[b],-1,P)%P
        for h in range(1,L):
            inv.append(inv[-1]*scale*(2*h-1)*pow(2*h,-1,P)%P)
        E0=[mul([sum(pow(b,i,P)*matrices[h][j][i+n] for i in range(n+1))%P
               for h in range(L)],inv,L) for j in range(n)]
        C=[[sum(line)%P for line in zip(*(mul(J(i,j),E0[j],L)
               for j in range(n)))] for i in range(n)]
        deriv=[[sum(line)%P for line in zip(*(mul(Y[k][i],C[k],L)
               for k in range(n)))] for i in range(n)]
        H.append([[0]+[row[h-1]*pow(h,-1,P)%P for h in range(1,L)] for row in deriv])
    return t0,Y[0],H

def target(g,r,d,alpha):
    return sum(comb(2*g+a-1,a)*sum(comb(r,j) for j in range(min(r,a)+1)
                                   if alpha or j%2==a%2) for a in range(d+1))

def check(g,r,d):
    L=target(g,r,d,1)+7
    t0,Y,H=jets(g,r,L)
    for alpha in (0,1):
        pivots={}
        for number,signs in enumerate(product((1,-1),repeat=r)):
            units=[[ (alpha*Y[i][h]+sum((k+1)*e*H[k][i][h] for k,e in enumerate(signs)))%P
                   for h in range(L)] for i in range(2*g)]
            for a in range(d+1):
                for indices in combinations_with_replacement(range(2*g),a):
                    poly=[1]+[0]*(L-1)
                    for i in indices:
                        poly=mul(poly,units[i],L)
                    addrow(pivots,poly)
            if number==0:
                covered=len(pivots)
                assert covered==comb(2*g+d,d)
        expected=target(g,r,d,alpha)
        print(g,r,d,alpha,t0,L,covered,len(pivots),expected,max(pivots))
        assert len(pivots)==expected

if __name__=='__main__':
    print('p',P)
    print('g r d alpha t0 jet_length covered_rank signed_rank prediction last_pivot')
    for row in [(1,1,1),(1,1,3),(1,2,2),(1,3,3),(2,2,2),(3,3,1),(4,1,2)]:
        check(*row)
