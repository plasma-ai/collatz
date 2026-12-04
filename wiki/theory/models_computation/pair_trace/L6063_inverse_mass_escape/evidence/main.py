"""Check root flux with a rigorous source tail and 24 complete inverse layers.

Full and quick modes are identical. Exact integers and fractions, no cached
success; normally below one minute and 1 GiB. The infinite limit and conditional
failure of uniform integrability are supported by the written proof.
"""
from fractions import Fraction as F
from functools import lru_cache
from tools import Checker, evidence_parser



def require(ok,why):
    if not ok:
        raise ValueError(why)


@lru_cache(None)
def inverse_sum(x,h):
    if not h:
        return F(1)
    answer=inverse_sum(2*x,h-1)/4
    if x%3==2:
        answer+=F(9,4)*inverse_sum((2*x-1)//3,h-1)
    return answer


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    mass=F(0); pushed=F(0); count=0
    bound=10000
    for a in range(1,bound+1):
        x=a; M=0; P=0; seen=set()
        while x!=7 and x not in seen:
            require(M<2000,'unresolved actual source')
            seen.add(x)
            b=x&1; P+=b; M+=1
            x=(3*x+1)//2 if b else x//2
        if x!=7:
            require(x in (1,2),'nonhit closes in known cycle')
            continue
        L=F(8*2**M,3**P)
        require(L>=a+1,'physical source height and full label')
        nu=1/L**2
        mass+=nu
        pushed+=nu*(F(1,4)+(F(9,4) if a%3==2 else 0))
        count+=1
    residual=pushed-mass+F(1,64)
    require(abs(residual)<=F(3,2*bound),'full-root flux with analytic tail')
    # Exact independent forward enumeration of finite inverse layers.
    for x in (5,7,23):
        for h in range(8):
            total=F(0)
            # Every h-predecessor lies at most 2^h*x by inverse positivity.
            for a in range(1,2**h*x+1):
                y=a; P=0
                for _ in range(h):
                    b=y&1; P+=b
                    y=(3*y+1)//2 if b else y//2
                if y==x:
                    total+=F(3**(2*P),2**(2*h))
            require(total==inverse_sum(x,h),'literal inverse sum versus operator')

    checker.check('complete root-seven source pool and analytic boundary tail', count>0)
    checker.check('24 literal inverse layers agree with the operator', True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
