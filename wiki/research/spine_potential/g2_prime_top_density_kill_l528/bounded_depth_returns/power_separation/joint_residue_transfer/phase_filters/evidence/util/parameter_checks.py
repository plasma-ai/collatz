"""First tests of exact parameter lifting and phase-retaining pair filters."""

import importlib
import importlib.util
import itertools
import types
import json
import math
import sys
from pathlib import Path

from .parameter_cover import affine_residue, need, replay, v2, word_data

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir())
BASE = ROOT / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns'
_cuts_path = BASE / 'power_separation/joint_residue_transfer/evidence/util/cuts.py'
_spec = importlib.util.spec_from_file_location('_phase_cuts_reference', _cuts_path)
_cuts = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cuts)
periodic_fixture = _cuts.periodic_fixture
ASSETS = ROOT / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/assets"


def verify_power_word(a, expected):
    ds = tuple(map(int, expected))
    T, O, E = word_data(ds)
    # One exponent, one residue and all cuts; no changing a or reusing
    # the shrinking-precision recurrence from the parameter-tree checker.
    z = affine_residue(7, 3, 7, 22, 3*a+2, T+12)
    for length in range(len(ds)+1):
        t, o, e = word_data(ds[:length])
        numerator = 3**o*z + e
        need(numerator % (1 << t) == 0, "all fixed-power cuts integral")
        y = (numerator >> t) % (1 << (T+12-t))
        d = v2(y)
        need(d in (2,3), "all accepted cuts in D")
        if length < len(ds):
            need(d == ds[length], "prescribed literal departure")
        else:
            final = (3**d*y + (1 << d)) >> (d+1)
            need(final % 16 not in (4,8,12), "next block exits")
    return dict(a=a, time=T, word=expected, cuts=len(ds)+1)


def fixtures():
    records = [verify_power_word(a, w) for a,w in
               ((40806,"3232"),(1778076,"2232232"),
                (83595597297259039846,"32222322232322333333222222"))]
    print(json.dumps(dict(fixed_powers=records)), flush=True)
    rows = []
    for u,n,C in (((2,3),58,68),((2,3),59,76),((2,2,3),151,268),
                  ((2,2,3),149,352),((2,3,3),33,2512),((2,3,3),37,2044)):
        fixture = periodic_fixture(u,n,C)
        need(fixture is not None, "literal repeated past and boundary guard")
        rec, end = fixture
        t,o,E = word_data(u)
        A,Q = 3**o,3**o-2**t
        h,unit = 1,A % Q
        while unit != 1:
            h += 1
            unit = unit*A % Q
        if pow(A,h,4) != 1:
            h *= 2
        base = (n-1)%h+1
        s = v2(C)+v2(A**h-1)
        low = affine_residue(C, A, E, Q, base, s)
        d = v2(low)
        terminal_precision = s-d-1
        low_next = ((3**d*low+(1<<d))>>(d+1)) % (1<<terminal_precision)
        forced_exit = low_next % 4 != 0
        for j in range(101):
            y = affine_residue(C,A,E,Q,base+h*j,max(16,s))
            need(y%(1<<s) == low, "uniform LTE residue")
            if forced_exit:
                need(replay(C,A,E,Q,base+h*j)["time"] == 0,
                     "uniform immediate-exit finite check")
        rows.append(dict(period=''.join(map(str,u)), C=C, n_base=base, period_h=h,
                         scale=s, endpoint_residue=low, departure=d,
                         terminal_precision=terminal_precision,
                         next_residue=low_next, forced_exit=forced_exit,
                         fixture_n=n, guard=[rec[k] for k in ('s','d','kappa','delta','e')],
                         fixture_time=rec['future_time'], gcd_C_Q=math.gcd(C,Q)))
    print(json.dumps(dict(periodic_progressions=rows)), flush=True)
    for filename in ('weak_fake.json','strong_fake.json'):
        raw = json.loads((ASSETS/filename).read_text())
        U = int(raw['U_hex'],16)
        rr = replay(7*U,1,7,22,0,cap=200000)
        expected = 4786 if filename=='weak_fake.json' else 163224
        need(rr['resolved'] and rr['time']==expected, "nonpower long future survives")
        need(U != 3**raw['k_scale'], "not an original power")
        print(json.dumps(dict(nonpower=filename, time=rr['time'],
                              blocks=len(rr['word']), is_exact_power=False)), flush=True)
    minus = replay(4,1,0,1,0,cap=3000,sign=-1)
    need(not minus['resolved'] and minus['time']>=3000, "minus cycle retained")
    quinary = replay(14743768,1,0,1,0,multiplier=5)
    # Replay the specified literal prefix independently of the future checker.
    x,z = 4914589,14743768
    for d in (3,3,2,2,2,3):
        need(v2(z)==d, "quinary literal departure")
        for _ in range(d):
            need(x%2==1,"quinary odd step")
            x=(5*x+1)//2
        need(x%2==0,"quinary even step")
        x//=2
        z=(5**d*z+(1<<d))>>(d+1)
        need(z==3*x+1,"literal transformed quinary anchor")
    need(z==214550063188,"quinary fixture endpoint")
    print(json.dumps(dict(minus_cycle_time=minus['time'],
                          minus_cycle_resolved=minus['resolved'],
                          quinary_replay=quinary, literal_quinary_endpoint=z)),flush=True)


def pair_filter(word, multiplier=3, sign=1, pairable=None):
    """Exact group-ring product for all disjoint adjacent mixed-pair swaps.

    Base pair 32 has deposit q^2*8+64. Swapping it to 23 changes
    the deposit by 4*q^2*(q-2). All pairs retain their time and odd
    count, so these differences add, with the displayed suffix weights.
    """
    ds = tuple(map(int,word))
    base = list(ds)
    mixed = []
    if pairable is None:
        pairable=len(base)
    for i in range(0,pairable-1,2):
        if set(base[i:i+2])=={2,3}:
            base[i:i+2]=[3,2]
            mixed.append(i)

    def dataq(w):
        t=o=e=0
        for d in w:
            e=multiplier**d*e+sign*(1<<(t+d));t+=d+1;o+=d
        return t,o,e

    T,O,E = dataq(base)
    N=1<<T
    r0=(-E*pow(multiplier**O,-1,N))%N
    shifts=[]
    opposite_orders=[]
    for i in mixed:
        tp,op,_=dataq(base[:i])
        _,os,_=dataq(base[i+2:])
        difference=sign*4*multiplier**2*(multiplier-2)
        deltaE=difference*(1<<tp)*multiplier**os
        shifts.append((-deltaE*pow(multiplier**O,-1,N))%N)
        need(v2(shifts[-1])==tp+2,"prefix dyadic influence")
        if multiplier==3:
            past_shift=(deltaE*pow(1<<T,-1,3**O))%(3**O)
            val3=0
            reduced=past_shift
            while reduced%3==0:
                reduced//=3;val3+=1
            need(val3==os+2,"opposite suffix ternary influence")
            opposite_orders.append([tp+2,os+2])
    # Polynomial product X^r0 prod(1+X^delta) modulo X^N-1,
    # represented sparsely without numerical Fourier evaluation.
    residues={r0:1}
    for delta in shifts:
        nxt=dict(residues)
        for r,c in residues.items():
            nxt[(r+delta)%N]=nxt.get((r+delta)%N,0)+c
        residues=nxt
    need(len(residues)==1<<len(mixed) and max(residues.values())==1,
         "disjoint parity cylinders; no lost coefficient multiplicity")
    # A separate direct enumeration checks every coefficient of the factorization.
    direct=set()
    for choices in itertools.product((0,1),repeat=len(mixed)):
        ww=base[:]
        for i,choice in zip(mixed,choices):
            if choice:ww[i:i+2]=[2,3]
        tt,oo,ee=dataq(ww)
        need((tt,oo)==(T,O),"common counts")
        direct.add((-ee*pow(multiplier**O,-1,N))%N)
    need(set(residues)==direct,"complete phase-product identity")
    tt,oo,ee=dataq(ds)
    actual=(-ee*pow(multiplier**oo,-1,N))%N
    need(residues.get(actual)==1,"original word belongs to its own filter")
    return dict(word=word, multiplier=multiplier, sign=sign,time=T,odd=O,
                mixed_pairs=len(mixed),arity=1<<len(mixed),
                largest_coefficient_bits=max([r0]+shifts).bit_length(),
                root_residue=actual, product_coefficient_at_root=residues[actual],
                opposite_valuation_orders=opposite_orders)


def phases():
    rows=[]
    for word in ('3232','2232232','2322232332232332322232222323232',
                 '32222322232322333333222222','232323232323','33','23'):
        rows.append(pair_filter(word))
    for a,word in ((40806,'3232'),(1778076,'2232232'),
                   (83595597297259039846,'32222322232322333333222222')):
        T,O,E=word_data(map(int,word))
        z=affine_residue(7,3,7,22,3*a+2,T+12)
        terminal=((3**O*z+E)>>T)%4096
        e=v2(terminal)
        rec=pair_filter(word+str(e),pairable=len(word))
        need(z%(1<<rec['time'])==rec['root_residue'],"guarded same exact power")
        rec.update(a=a,accepted_time=T,fixed_terminal_guard=e)
        rows.append(rec)
    for filename in ('weak_fake.json','strong_fake.json'):
        raw=json.loads((ASSETS/filename).read_text())
        U=int(raw['U_hex'],16)
        z=7*(U-1)//22
        initial=z
        word=[]
        for _ in range(16):
            d=v2(z)
            need(d in (2,3),"nonpower literal prefix")
            word.append(d)
            z=(3**d*z+(1<<d))>>(d+1)
        rec=pair_filter(''.join(map(str,word)))
        need(initial%(1<<rec['time'])==rec['root_residue'],"same nonpower at all cuts")
        rec['nonpower']=filename
        rows.append(rec)
    rows.append(pair_filter('222222',sign=-1))
    rows.append(pair_filter('332223',multiplier=5))
    print(json.dumps(dict(pair_phase_filters=rows)),flush=True)
    # Real confinement in the homogeneous mixed-pair subfamily.
    from fractions import Fraction as F
    lo,hi=F(136,115),F(172,115)
    images=[((128*lo+e)/243,(128*hi+e)/243) for e in (136,172)]
    need(images[0][0]==lo and images[1][1]==hi and images[0][1]>=images[1][0],
         "exact two-branch real attractor interval")
    print(json.dumps(dict(mixed_pair_real_interval=[str(lo),str(hi)],
                          interval_length=str(hi-lo),
                          images=[[str(x) for x in pair] for pair in images],
                          exclusion_claimed=False)),flush=True)
    qlo,qhi=F(264,2997),F(564,2997)
    print(json.dumps(dict(quinary_mixed_pair_tail_bounds=[str(qlo),str(qhi)],
                          quinary_window_length=str(qhi-qlo),
                          quinary_multiplier='3125/128',
                          interpretation='short real confinement alone gives no separation')),flush=True)


def legacy():
    # An isolated package preserves the reference checker's relative imports.
    # It must not shadow this evidence entry point's own util package.
    package = types.ModuleType('_phase_boundary_reference')
    package.__path__ = [str(BASE / 'boundary_arithmetic/evidence/util')]
    sys.modules[package.__name__] = package
    reference = importlib.import_module(package.__name__ + '.cover')
    result = reference.cover(10**20)
    need(result['max_singleton_future']==88,"comparison with parameter-bit tree")
    print(json.dumps(result),flush=True)
    return result


def sources():
    from fractions import Fraction as F
    p,q=243,128
    wide_s,wide_t=F(21,115),F(36,115)
    narrow_s,narrow_t=F(106,115),F(1,115)
    need(wide_t>F(1,q) and wide_t>F(1,p),"wide band misses narrow and spread thresholds")
    need(q*wide_t-1>(p-q)*wide_s,"wide band fails partial-decoupling lower inequality")
    need(narrow_t>F(1,q),"normalized band still too wide for Theorem 1.1")
    need(q*narrow_t-1<=(p-q)*narrow_s<=q-p*narrow_t,"normalized band meets Theorem 1.2")
    # Reciprocal MD: rationality no longer implies eventual periodicity.
    # The exact counterexample has all 128 canonical digits available; it
    # is NOT a counterexample with the special two-digit alphabet.
    s=-1
    digits=[]
    for _ in range(32):
        a=(243*s)%128
        nxt=(243*s-a)//128
        need(128*nxt+a==243*s and nxt<s<0,"reversed algorithm expands negative states")
        digits.append(a);s=nxt
    mod=1<<(7*len(digits))
    total=sum(a*pow(128,j,mod)*pow(243,-j-1,mod) for j,a in enumerate(digits))%mod
    need(total==(-1)%mod,"one fixed negative rational is represented in Q_2")
    print(json.dumps(dict(wide_band_partial_lower=[str(q*wide_t-1),str((p-q)*wide_s)],
                          normalized_band_partial_bounds=[str(q*narrow_t-1),str((p-q)*narrow_s),str(q-p*narrow_t)],
                          reciprocal_rational=-1,reciprocal_digits=digits,
                          final_division_state=s,matched_dyadic_bits=224,
                          sparse_two_digit_counterexample=False)),flush=True)
