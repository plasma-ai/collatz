"""Exhaustive finite check of maximal guaranteed subtraction suffixes.

Checks all 1<=z<=2047 and 1<=b<=min(z,79), using exact integers.
The universal theorem is the written proof, not this finite domain.
"""
import re
from tools import Checker, evidence_parser


def runs(z):
    bits=bin(z)[2:]
    width=len(bits)
    return [(width-m.end(),width-m.start()) for m in re.finditer('1+',bits)]


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker=Checker()
    cases=survivors=erased=0
    for z in range(1,2048):
        original=runs(z)
        for b in range(1,min(z,79)+1):
            y=z-b
            after=set(runs(y))
            for L,U in original:
                t=max(L,b.bit_length())
                if t>=U:
                    continue
                left=t if (y>>t)&1 else t+1
                cases+=1
                if left<U:
                    if (left,U) not in after:
                        raise ValueError(f'nonmaximal suffix z={z}, b={b}, run={(L,U)}')
                    survivors+=1
                else:
                    erased+=1
    checker.check('both surviving and erased boundary cases are exercised',
                  cases==survivors+erased and survivors>0 and erased>0)
    checker.check('a common cut larger than the phase cut can be nonmaximal',
                  (3,8) not in runs(255-1) and (1,8) in runs(255-1))
    print(dict(cases=cases,survivors=survivors,erased=erased))
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
