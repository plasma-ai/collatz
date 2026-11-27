"""Exact evidence for L5496 changed companions and terminal languages.

From the repository root run uv run --no-sync python and this path.
Uses Python integers/Fraction and the repository Checker. Checks q=0..24
with all three exits, 90 (q,k) merger pairs, 192 (q,h) pairs, 227
three-value instances, actual exponent lifts, a dominance counterexample
and four native cycles. Expected runtime: a few seconds. Universal
identities and the early-rank bound require the owning proof; finite
panels do not prove global coverage. No external data or theorem is used.
"""
from tools import Checker, evidence_parser
from util import changed_companion, fractional_terminal, fractional_three_values


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker=Checker(quiet=True)
    def check(ok,name):
        if not checker.check(name,bool(ok)):
            raise RuntimeError(name)
    changed_companion.run(check)
    fractional_terminal.run(check)
    fractional_three_values.run(check)
    U=66559
    check(U%1024==1023 and U%3==1,'dominance counterexample guard')
    def native(x,w):
        for c in w:
            check((x&1)==(c=='O'),'counterexample native letter')
            x=(3*x+1)//2 if c=='O' else x//2
        return x
    s=native(U,'O'*9)
    p=native(27*U-10,'OOEOOOEEE')
    check(s==2558789 and p==852913 and s>p,'domination failure at odd endpoints')
    Y=251390267+2**29
    s,p=Y-7,Y-1
    sa=pa=1;sb=-7;pb=-1;den=1
    for t in range(29):
        check((sa,sb)!=(pa,pb),'old exponent companion has no identity through28')
        so=s&1;po=p&1
        if so:sa*=3;sb=3*sb+den
        if po:pa*=3;pb=3*pb+den
        s=(3*s+1)//2 if so else s//2
        p=(3*p+1)//2 if po else p//2
        den*=2
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
