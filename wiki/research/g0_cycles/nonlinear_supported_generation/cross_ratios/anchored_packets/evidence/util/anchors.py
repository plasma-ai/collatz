"""Test signed crossing ratios, anchored run transport and closure obligations."""
import json
from fractions import Fraction
from pathlib import Path

from util import quartets as a

HERE = Path(__file__).resolve().parents[1] / "output"


def main():
    out = {}
    old = json.loads((HERE / 'results.json').read_text())
    out['all_six'] = []
    for rec in old['silent']:
        src = a.cycle(rec['start'], 3, rec['d'])
        r = a.closure(src, 3, rec['d'], True, 2, (1,), True)
        added = sorted(set(r['pool']) - set(rec['pool']))
        out['all_six'].append(dict(d=rec['d'], start=rec['start'], additional=added, **r))
        print('all six', rec['d'], rec['start'], 'extra', added, r['levels'], flush=True)

    # A negative cross-ratio requires the third possible gap |d|=W.
    quad = (187, 427, 643, 1327)
    u, v, w = a.data(quad)
    if (u, v, w) != (2, 3, 5) or a.step(-1, 3, 5) != (1, 1):
        raise AssertionError('third-world counterexample')
    if not set(quad) <= set(a.cycle(187,3,5)):
        raise AssertionError('not a native quartet')
    if Fraction(3*(-1)+5, 3*(-1)) != -Fraction(u, v):
        raise AssertionError('cross-ratio orientation')
    out['negative_ratio_witness'] = dict(quad=quad, uvw=[u,v,w], d=5, x=-1, y=1)

    # Ordinary accepted inputs at all endpoints; exclude the initial 27.
    src = a.path(2639)
    support = set().union(*(a.primes(x) for x in src)) - {2,3}
    out['run_transport'] = []
    for x in src:
        y, b = a.step(x)
        if b not in (1,2) or min(x,y) <= 1:
            continue
        c = a.step(y)[1]
        if c not in (1,2):
            continue
        z = (x-1)//2 if b == 1 else (x+1)//2
        znext = (y-1)//2 if c == 1 else (y+1)//2
        defect = 3*z+1-2**b*znext
        expected = 0 if b==c else (-2 if b==1 else 4)
        if defect != expected:
            raise AssertionError('run transport')
        out['run_transport'].append(dict(x=x,y=y,exponents=[b,c],z=z,znext=znext,
                                         defect=defect,z_successor=a.step(z)[0],
                                         accepted=a.accepted(z,3,1,support)))
    print('run transport', len(out['run_transport']), 'rows', flush=True)

    # Both literal scalar characters, support, full conductor and occupation.
    out['certificates'] = []
    for name, d, quartet, x in [('d137',137,(-119,5,65,155),31),
                               ('d313',313,(-2755,425,785,1001),53),
                               ('ordinary',1,(-1,1,265,199),133),
                               ('ordinary_escape',1,(-1,1,215,323),107)]:
        src = a.cycle(41,3,137) if d==137 else a.cycle(47,3,313) if d==313 else a.path(2639)
        support = set().union(*(a.primes(n) for n in src)) - {2,3}
        y,b = a.step(x,3,d)
        r = Fraction(3*x+d,3*x)
        if not a.accepted(x,3,d,support):
            raise AssertionError('unsupported certificate')
        v2 = a.val(abs(r.numerator),2)-a.val(r.denominator,2)
        v3 = a.val(abs(r.numerator),3)-a.val(r.denominator,3)
        if (v2,v3)!=(b,-1):
            raise AssertionError('literal characters')
        out['certificates'].append(dict(name=name,quad=quartet,uvw=a.data(quartet),
                                        x=x,y=y,characters=[v2,v3]))

    # A dual quadratic character proves escape, including the two free anchors.
    src = a.path(2639)
    def dual(x):
        r = abs(3*x*(3*x+1))
        return (a.val(r,37)+a.val(r,107)) % 2
    if any(dual(x) for x in src+[1,-1]) or dual(107) != 1:
        raise AssertionError('quadratic escape')
    chain = [107,161,121,91]
    if any(a.step(x)[0] != y for x,y in zip(chain,chain[1:])) or 91 not in src:
        raise AssertionError('source return')
    support = set().union(*(a.primes(x) for x in src))-{2,3}
    if not all(a.accepted(x,3,1,support) for x in chain):
        raise AssertionError('unpaid return')
    out['escape_and_return'] = dict(quad=[-1,1,215,323],uvw=[1,321,322],
                                  dual_primes=[37,107],chain=chain,source_start=2639)

    # Repeat the native changed-conductor controls without importing a conclusion.
    def carry(w,q):
        c=s=0
        for b in w:
            c=q*c+2**s
            s+=b
        return c
    out['changed_conductor_controls'] = []
    for q,d,n,v,z,K0,D0 in [(3,-1,17,[1],[2],12,-1),
                             (5,1,13,[1],[3,3],12,3),
                             (3,47,65,[1,1,1,1],[4],9072,13)]:
        xv,yv,xz,yz=2**sum(v),q**len(v),2**sum(z),q**len(z)
        rv=d*carry(v,q)-(xv-yv)*n
        rz=d*carry(z,q)-(xz-yz)*n
        K,D=yz*rv+xv*rz,xv*xz-yv*yz
        if (K,D)!=(K0,D0):
            raise AssertionError('changed conductor control')
        out['changed_conductor_controls'].append(dict(q=q,d=d,n=n,K=K,D=D,integral=K%D==0))
    out['literal_controls'] = []
    for name,q,d,start in [('M5',3,-1,5),('M17',3,-1,17),('F13',5,1,13),
                            ('F17',5,1,17),('negative17',3,1,-17),('T1',3,1,1)]:
        src = a.cycle(start,q,d)
        r = a.closure(src,q,d,True,2,(-1,1),True)
        out['literal_controls'].append(dict(name=name,source=src,**r))
        print('control',name,r['cycles'],flush=True)
    (HERE/'anchors.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__ == '__main__':
    main()
