"""Finite combinatorial checks of the permutation growth formulas."""
from math import prod, factorial
from functools import cache


def corners(shape):
    for i,w in enumerate(shape):
        if i==len(shape)-1 or shape[i+1]<w:
            rest=shape[:i]+((w-1,) if w>1 else ())+shape[i+1:]
            yield rest,w-1-i


@cache
def tableaux(shape):
    return 1 if not shape else sum(tableaux(rest) for rest,c in corners(shape))


def hook_length(shape):
    cells=(w-j+sum(t>j for t in shape[i+1:])
           for i,w in enumerate(shape) for j in range(w))
    return factorial(sum(shape))//prod(cells)


def shapes(n,cap):
    if not n:
        yield ()
    for w in range(1,min(n,cap)+1):
        for tail in shapes(n-w,w):
            yield (w,)+tail


def fits(shape,x,y):
    return len(shape)<=x or shape[x]<=y


def balanced(n,x,y):
    if n<x*y:
        return None
    q,r=divmod(n-x*y,x+y)
    arms=[q+(i<r) for i in range(x+y)]
    result=tuple([y+a for a in arms[:x]]+
                 [sum(a>j for a in arms[x:]) for j in range(q+1)])
    return tuple(a for a in result if a)


if __name__=='__main__':
    cases=arms=rectangles=0
    for n in range(1,19):
        diagrams=list(shapes(n,n))
        assert sum(tableaux(s)**2 for s in diagrams)==factorial(n)
        for s in diagrams:
            assert tableaux(s)==hook_length(s)
            if len({content for _,content in corners(s)})==1:
                assert len(set(s))==1
                rectangles+=1
        for x in range(5):
            for y in range(5):
                if x+y==0:
                    continue
                span=sum(tableaux(s)**2 for s in diagrams if fits(s,x,y))
                assert span<=(x+y)**(2*n)
                cases+=1
                s=balanced(n,x,y)
                if s is None:
                    continue
                assert sum(s)==n and fits(s,x,y) and tuple(sorted(s,reverse=True))==s
                assert tableaux(s)**2<=span
                arms+=1
    print('Diagrams:',tableaux.cache_info().currsize-1)
    print('Rectangles:',rectangles)
    print('Span bounds:',cases)
    print('Balanced shapes:',arms)
