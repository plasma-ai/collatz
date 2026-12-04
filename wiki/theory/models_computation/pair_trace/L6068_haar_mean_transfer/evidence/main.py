"""Exact finite checks for L6068.

Run from the repository root with uv run --no-sync python -O and this path.
Full and quick modes coincide. Expected under one minute and 1 GiB.
Uses integer and Fraction arithmetic for all decisive checks.
General statements rely on the written proof, not the finite cases.
Dependencies: Python standard library and repository evidence helpers.
"""
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    (HERE / "output").mkdir(exist_ok=True)
    B=4616; depth=128; q=10000; even=3535; odd=18371
    if not (8*even**2<q**2 and 8*odd**2<27*q**2):
        raise RuntimeError('weights are not strict rational lower bounds')
    # m=(1+sqrt(3))/(2sqrt(2)), m^2=(2+sqrt(3))/4.
    # sqrt(3)<391/225 proves m<29/30 and (1-m)^-1<30.
    if not (3*225**2<391**2):
        raise RuntimeError('Haar mean upper bound')
    edges=[]
    for y in range(1,B+1):
        z=(3*y+1)//2 if y%2 else y//2
        if z<=B:
            edges.append((y,z,odd if y%2 else even))
    values=[0]+[1]*B
    denom=1
    for _ in range(depth):
        denom*=q
        new=[0]+[denom]*B
        for y,z,w in edges:
            new[z]+=w*values[y]
        values=new
    numerator=sum(values)
    if numerator<=37*B*denom:
        raise RuntimeError('finite lower bound does not exceed Haar mean')
    result=dict(B=B,depth=depth,denominator_base=q,
                even_numerator=even,odd_numerator=odd,
                summed_numerator=str(numerator),summed_denominator=str(B*denom),
                integer_mean_lower_bound=numerator//(B*denom),
                diagnostic_mean=numerator/(B*denom),haar_mean_upper_bound=30)
    (HERE/'output/finite_bound.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Exact finite Green mean >',result['integer_mean_lower_bound'],
          '> Haar mean, which is <30; B=4616, depth=128.',flush=True)

    checker.check("all declared exact finite obligations", True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
