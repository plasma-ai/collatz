"""Exact reset phases, growing degree images, and literal state quotients.

Author-recorded finite tests. All images use entire integral contact kernels.
No actual infinite H1 realization or cofinal selected-price bound is asserted.
"""
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
import importlib.util
import json
import time

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
UTIL = HERE.parents[2] / 'evidence/util/complete_borders.py'
spec = importlib.util.spec_from_file_location('borders', UTIL)
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
t, p = b.t, b.p
OUT = HERE.parent / 'output'
CHECKS = 0
from tools import Checker, evidence_parser
CHECKER = Checker(quiet=True)


def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def contact(gs, d, s, N):
    variables = [(j, i) for j in range(d+1) for i in range(s+j+1)]
    powers = [p.pow_series(gs[:N], j, N) for j in range(d+1)]
    columns = [[powers[j][k-i] if k >= i else 0 for k in range(N)]
               for j, i in variables]
    ker = b.kernel(columns, N)
    raw = [t.image_row(v, variables, d, s) for v in ker]
    image = b.hnf(raw, d+1)
    return b.odd_image(image, d+1), image


def jets(image, C):
    d = len(image)-1
    jt = [[sum(comb(k,r)*v[k]*C**(k-r) for k in range(r,d+1))
           for r in range(d+1)] for v in image]
    e = [min(p.v2(v[r]) for v in jt if v[r]) for r in range(d+1)]
    mixed = b.hnf([[v[r]//2**e[r] for r in range(d+1)] for v in jt], d+1)
    a = p.v2(abs(int(fmpz_mat(image).det())))
    need(abs(int(fmpz_mat(mixed).det())) == 2**(a-sum(e)), 'full normalized jet determinant')
    return dict(exponents=e, index_bits=a, missing_index_bits=a-sum(e), mixed_jet_hnf=mixed)


def pull(v, d, T, O, Pi, multiplier=3):
    out = [0]*(d+1)
    a = multiplier**O
    for j, c in enumerate(v):
        for r in range(j+1):
            out[r] += c*2**(T*(d-j))*comb(j,r)*a**r*Pi**(j-r)
    return out


def source_data(kind, seed, cap):
    return t.source(kind, cap, seed)


def reset_trial(kind, seed, d, O):
    start = time.monotonic()
    s = d
    V = (d+1)*(s+1)+d*(d+1)//2
    N = V-d-2
    S, NN = s+O*d, N+O*d
    fs, gs = source_data(kind, seed, NN+O+3)
    E = p.v2(gs[O-1])
    tail = [x//2**E for x in gs[O:]]
    need(all(x % 2**E == 0 for x in gs[O:]), 'complete literal tail is integral')
    T, a = O+E, 3**O
    c = sum(2**l*3**(O-1-l)*gs[l] for l in range(O))
    Pi = c+2**T-a
    need(Pi >= 0, 'all even-letter tolls retained')
    ti, _ = contact(tail, d, s, N)
    oi, _ = contact(gs, d, S, NN)
    if ti is None or oi is None:
        return dict(source=kind, seed=seed, d=d, O=O, skipped='rank deficient')
    imported = b.odd_image(b.hnf([pull(v,d,T,O,Pi) for v in ti],d+1),d+1)
    need(all(b.member(v,oi) for v in imported), 'complete pullback inside full original capped image')
    aorig = p.v2(abs(int(fmpz_mat(imported).det())))
    rho = seed+1 if kind == 'actual' else p.source_residue(aorig+T+16,kind)
    need((a*rho+Pi) % 2**T == 0, 'same-source affine center compatibility')
    Ct = (a*rho+Pi)//2**T
    jt, ji = jets(ti,Ct), jets(imported,rho)
    expected_e = [e+T*(d-r) for r,e in enumerate(jt['exponents'])]
    need(ji['exponents'] == expected_e, 'all pulled Hasse exponents exact')
    need(ji['missing_index_bits'] == jt['missing_index_bits'], 'complete mixed binary index preserved')
    kappa = jt['missing_index_bits']
    phase = [[v[r]*a**r for r in range(d+1)] for v in jt['mixed_jet_hnf']]
    phase = b.odd_image(b.hnf(phase,d+1),d+1)
    need(phase == ji['mixed_jet_hnf'], 'entire mixed phase equals diagonal odd transport')
    report = dict(source=kind, seed=seed, d=d, O=O, E=E, T=T, Pi=str(Pi),
                  N_tail=N, s_tail=s, N_original=NN, s_original=S,
                  tail_exponents=jt['exponents'], imported_exponents=ji['exponents'],
                  kappa=kappa, full_exponents=jets(oi,rho)['exponents'],
                  imported_index_bits=aorig,
                  full_index_bits=p.v2(abs(int(fmpz_mat(oi).det()))),
                  full_prices=t.priced_basis(oi,NN,kind,seed))
    if kind == 'actual':
        report['section'] = b.priced_value_one(imported,ji,rho)
        rt, ri = b.root_data(ti,Ct), b.root_data(imported,rho)
        need(ri['delta'] == rt['delta']*2**(d*T), 'nonzero value ideal transported exactly')
        B = kappa+max(expected_e[1:])
        report['nu_minus_B'] = expected_e[0]-B
    report['seconds'] = round(time.monotonic()-start,3)
    return report


def degree_trial(kind, seed, d, N):
    s = d
    fs,gs = source_data(kind,seed,N+2)
    old,_ = contact(gs,d,s,N)
    new,_ = contact(gs,d+1,s,N)
    if old is None or new is None:
        return dict(source=kind,seed=seed,d=d,N=N,skipped='rank deficient')
    generated = b.hnf([v+[0] for v in old]+[[0]+v for v in old],d+2)
    generated = b.odd_image(generated,d+2)
    need(all(b.member(v,new) for v in generated), 'old image and X times old image are fully admitted')
    detg, detn = abs(int(fmpz_mat(generated).det())),abs(int(fmpz_mat(new).det()))
    need(detg % detn == 0, 'degree-extension quotient index integral')
    rho = seed+1 if kind == 'actual' else p.source_residue(p.v2(detg)+16,kind)
    result=dict(source=kind,seed=seed,d=d,s=s,N=N,new_degree=d+1,
                extra_index_bits=p.v2(detg//detn),
                generated_jets=jets(generated,rho),new_jets=jets(new,rho),
                generated_prices=t.priced_basis(generated,N,kind,seed),
                new_prices=t.priced_basis(new,N,kind,seed))
    if kind == 'actual':
        rg,rn=b.root_data(generated,rho),b.root_data(new,rho)
        value_ratio=rg['delta']//rn['delta']
        root_ratio=rg['root_det']//rn['root_det']
        need(detg//detn == value_ratio*root_ratio,'whole new direction quotient splits value and actual-root indices')
        result.update(value_index_bits=p.v2(value_ratio),root_index_bits=p.v2(root_ratio))
    return result


def state_quotients():
    answers=[]
    for a,offset,seed in [(3,1,62),(3,1,27),(3,1,7),(3,-1,5),(5,1,1)]:
        cap=96
        fs=p.actual(seed,cap,a,offset)
        gs=[]
        total=1
        for c in fs:
            total+=c
            gs.append(total)
        # General odd map (a*x+offset)/2 has C=(a-2)*x/offset+1.
        C=Fraction((a-2)*seed,offset)+1
        value=Fraction(a*(1-C),a-2)
        h=[]
        previous=Fraction(0)
        x=seed
        E=0
        for n,g in enumerate(gs):
            previous=(a*previous-g+(value if n==0 else 0))/2
            h.append(previous)
            while x%2==0:
                x//=2
                E+=1
            x=(a*x+offset)//2
            expected=-Fraction(2**E*x,offset)
            need(previous == expected,'literal source divided quotient is the exact post-odd state')
            need(previous.denominator==1,'quotient integral on the one ordinary source')
            if n and gs[n]==gs[n-1]:
                need(2*((a-2)*h[n]-g)==a*((a-2)*h[n-1]-g),'whole odd-run quotient recurrence')
        answers.append(dict(multiplier=a,offset=offset,seed=seed,checked_ordinals=cap,
                            first=list(map(str,h[:4])),last=str(h[-1])))
    return answers


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    output=dict(state_quotients=state_quotients(),resets=[],degree_changes=[])
    fixtures=[('ramp',None),('half',None),('actual',62),('actual',27)]
    for kind,seed in fixtures:
        for d,O in [(2,2),(3,2),(3,5),(4,5)]:
            ans=reset_trial(kind,seed,d,O)
            output['resets'].append(ans)
            print('reset',kind,seed,d,O,ans.get('seconds'),ans.get('kappa'),flush=True)
        for d,N in [(3,17),(4,29),(6,54),(6,62)]:
            ans=degree_trial(kind,seed,d,N)
            output['degree_changes'].append(ans)
            print('degree',kind,seed,d,N,ans.get('extra_index_bits'),flush=True)
    output['checks']=CHECKS
    output['helper_checks']=b.CHECKS+t.CHECKS+p.CHECKS
    (OUT/'reset_transport.json').write_text(json.dumps(output,indent=2)+'\n')
    print('PASS',CHECKS,'checks; helper checks',output['helper_checks'],flush=True)


if __name__ == '__main__':
    main()
