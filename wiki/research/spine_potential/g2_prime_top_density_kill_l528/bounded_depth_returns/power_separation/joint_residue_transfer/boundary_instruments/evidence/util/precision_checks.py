"""Exact checks: nested congruence lattices and all-precision products.

The nonpower checks establish only the stated finite counterexamples.
The elementary measure argument is on the owning nonpower-products page.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, comb
from pathlib import Path
import importlib.util
import json
import sys
import time
from gmpy2 import mpz

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[4]
from . import lattice_checks as atk


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def reduced_chain(U, last, weight=0, audit=False):
    """Yield exact shortest squared norm in each index-2 congruence lattice.

    Norm is 2^(2 max(weight,0))*A^2+2^(2 max(-weight,0))*B^2.
    Gram and exact evaluation quotients update using linear operations.
    No multiplication of a growing coefficient by U is needed per bit.
    """
    U = mpz(U)
    u, v = (mpz(1), mpz(0)), (mpz(0), mpz(1))
    qu, qv = U, mpz(1)
    nu = mpz(1) << (2 * max(weight, 0))
    nv = mpz(1) << (2 * max(-weight, 0))
    dot = mpz(0)
    moves = 0
    for bits in range(last + 1):
        if bits:
            need((qu | qv) & 1, 'index-two functional is onto')
            if qu & 1 and qv & 1:
                u, v = (u[0]-v[0], u[1]-v[1]), (2*v[0], 2*v[1])
                qu, qv = (qu-qv)//2, qv
                nu, nv, dot = nu+nv-2*dot, 4*nv, 2*(dot-nv)
            elif qu & 1:
                u = (2*u[0], 2*u[1])
                qu, qv = qu, qv//2
                nu, dot = 4*nu, 2*dot
            else:
                v = (2*v[0], 2*v[1])
                qu, qv = qu//2, qv
                nv, dot = 4*nv, 2*dot
        while True:
            if nu > nv:
                u, v, qu, qv, nu, nv = v, u, qv, qu, nv, nu
            q = (2*dot+nu)//(2*nu)
            if not q:
                break
            v = (v[0]-q*u[0], v[1]-q*u[1])
            qv -= q*qu
            nv, dot = nv-2*q*dot+q*q*nu, dot-q*nu
            moves += 1
        if audit:
            w1, w2 = 1 << (2*max(weight, 0)), 1 << (2*max(-weight, 0))
            need(nu == w1*u[0]**2+w2*u[1]**2, 'Gram u')
            need(nv == w1*v[0]**2+w2*v[1]**2, 'Gram v')
            need(dot == w1*u[0]*v[0]+w2*u[1]*v[1], 'Gram off diagonal')
            need(u[0]*U+u[1] == qu*(1 << bits), 'same U in first quotient')
            need(v[0]*U+v[1] == qv*(1 << bits), 'same U in second quotient')
            need(abs(u[0]*v[1]-u[1]*v[0]) == 1 << bits, 'full lattice index')
            need(nu <= nv and 2*abs(dot) <= nu, 'Lagrange reduction')
        yield bits, nu, u, moves


def all_precision_certificate(U, last, saving, spacing, verbose=False):
    """Certify |A B|>2^(m-saving) at every m<=last and A B !=0.

    Choose a grid weight within spacing/2 of log2(|B/A|). The weighted
    norm of a putative small-product vector is at most
    2^(m-saving+abs(weight)+spacing/2+1).
    Gauss reduction gives the exact shortest weighted norm. This covers
    all aspect ratios and all precisions, with no coefficient cutoff.
    """
    need(spacing > 0 and spacing % 2 == 0, 'even positive grid spacing')
    extent = ((last-saving+spacing-1)//spacing)*spacing
    needed, minimum_margin = 0, last*4
    weights = list(range(-extent, extent+1, spacing))
    reports = []
    start = time.monotonic()
    for weight in weights:
        local_margin, local_count = last*4, 0
        for bits, squared, u, moves in reduced_chain(U, last, weight):
            if bits < saving or abs(weight) > bits-saving+spacing//2:
                continue
            threshold_exp = bits-saving+abs(weight)+spacing//2+1
            need(squared > 1 << threshold_exp,
                 f'weighted norm certificate at m={bits}, weight={weight}')
            margin = squared.bit_length()-1-threshold_exp
            local_margin = min(local_margin, margin)
            local_count += 1
        needed += local_count
        minimum_margin = min(minimum_margin, local_margin)
        reports.append(dict(weight=weight,precisions=local_count,margin_bits=local_margin,moves=moves))
        if verbose:
            print(json.dumps(dict(weight_done=weight,last=last,seconds=round(time.monotonic()-start,3))), flush=True)
    return dict(last_precision=last,saving_bits=saving,grid_spacing=spacing,
                weights=len(weights),weighted_precision_checks=needed,
                minimum_certificate_margin_bits=minimum_margin,
                every_nonzero_product_strictly_exceeds='2^(m-saving_bits)',
                elapsed_seconds=round(time.monotonic()-start,3),details=reports)


def small_checks():
    count = 0
    for bits in range(1,10):
        q = 1 << bits
        for U in range(1,min(q,32),2):
            for weight in range(-3,4):
                rows = list(reduced_chain(U,bits,weight,audit=True))
                _, short, _, _ = rows[-1]
                w1, w2 = 1 << (2*max(weight,0)),1 << (2*max(-weight,0))
                # Enumerate A; for each A choose nearest B to -A*U mod q.
                best = min(w2*q*q,w1*q*q)
                lim = int((best//w1)**0.5)+1
                for A in range(-lim,lim+1):
                    r = (-A*U) % q
                    B = min((r,r-q),key=abs)
                    if A or B:
                        best = min(best,w1*A*A+w2*B*B)
                need(short == best,'weighted Gauss shortest vector against enumeration')
                count += 1
    print(json.dumps(dict(exhaustive_weighted_checks=count)),flush=True)


def saturation_checks():
    count, mixed = 0, 0
    for length in range(1,7):
        for word in product((2,3),repeat=length):
            if 2 not in word:
                continue
            N, O, E = atk.data(word)
            # A formal full cylinder supplies the same linear lattice identity.
            modulus = 1 << (N+3)
            # Choose terminal depth 2, solve exact dyadic residue at the root.
            zmod = ((1 << (N+2))-E)*pow(3,-O,modulus) % modulus
            U = (1+22*zmod*pow(7,-1,modulus)) % modulus
            rows = []
            for i in range(len(word)+1):
                t,o,e = atk.data(word[:i])
                rows.append((7*3**o*(1 << (N-t)), (22*e-7*3**o)*(1 << (N-t))))
            u,v = atk.row_hnf(rows)
            # Not every arbitrary word is a valid P5 cylinder at a prescribed
            # terminal residue. Check the accepted cut guards before applying.
            z = zmod
            good = True
            for d in word:
                if atk.v2(z) != d:
                    good = False
                    break
                z = (3**d*z+(1 << d)) >> (d+1)
            if not good:
                continue
            need(v[1] == 22*(1 << (N+2)), 'exact vertical lattice index')
            for precision in range(1,N+4):
                for A in (1,3,5):
                    B = (-A*U) % (1 << precision)
                    if not B:
                        continue
                    g = gcd(A,B)
                    A0,B0 = A//g,B//g
                    # 77 clears the odd factors 7 and 11; 2^(M-precision)
                    # clears just the required dyadic precision.
                    mult = 77*(1 << (N+3-precision))
                    x,y = mult*A0,mult*B0
                    need(x % u[0] == 0 and (y-(x//u[0])*u[1]) % v[1] == 0,
                         'every lower-precision primitive pair lifts to the actual row lattice')
                    count += 1
            mixed += 1
    print(json.dumps(dict(saturation_words=mixed,lifted_pairs=count)),flush=True)


def fixtures():
    result = []
    for a in (40806,1778076,83595597297259039846):
        k = 3*a+2
        modulus = 1 << 256
        U = pow(3,k,modulus)
        z = (7*((pow(3,k,22*modulus)-1)//22)) % modulus
        w,_,_ = atk.future(z)
        N,_,_ = atk.data(w)
        # The original exponent is fixed in every bit-lattice, even though
        # the huge ordinary power is not expanded for this residue test.
        checks = list(reduced_chain(U,N+3,audit=True))
        result.append(dict(a=a,k=k,word=''.join(map(str,w)),last_precision=N+3,
                           final_short=list(map(int,checks[-1][2]))))
    print(json.dumps(dict(original_power_chains=result)),flush=True)


def measure_checks():
    """Finite exact checks of the conditional cylinder bound, including controls."""
    count = 0
    rows = []
    length, top = 9, 30
    for base,sign in ((3,1),(3,-1),(5,1)):
        residues = []
        for word in product((2,3),repeat=length):
            T,O,E = atk.data(word,base,sign)
            q = 1 << (top-1)
            tail = (-4*sign*pow(base*base-8,-1,q)) % q
            z = (((1 << T)*tail-E)*pow(base,-O,q)) % q
            residues.append((1+22*z*pow(7,-1,1 << top)) % (1 << top))
        levels = []
        for precision in range(top+1):
            bins = {}
            for residue in residues:
                r = residue % (1 << precision)
                bins[r] = bins.get(r,0)+1
            levels.append(bins)
        for m in range(top+1):
            for l in range(m+1):
                for r,fine in levels[m].items():
                    coarse = levels[l][r % (1 << l)]
                    need((fine**4)*(1 << (m-l)) <= 16*(coarse**4),
                         'conditional fair-cylinder mass <= 2*2^(-(m-l)/4)')
                    count += 1
        rows.append(dict(base=base,sign=sign,leaves=len(residues),precision=top))
    # Rational separation within one coefficient-height bin, by determinants.
    separated = 0
    for i in range(5):
        for j in range(5):
            ell = i+j+3
            bins = {}
            for A in range(1 << i,1 << (i+1)):
                if A % 2 == 0:
                    continue
                for mag in range(1 << j,1 << (j+1)):
                    for B in (mag,-mag):
                        rational = F(-B,A)
                        residue = -B*pow(A,-1,1 << ell) % (1 << ell)
                        need(residue not in bins or bins[residue] == rational,
                             'one rational per coarse ball in one product-height bin')
                        bins[residue] = rational
                        separated += 1
    bounds = []
    for M,D in ((4789,302),(163227,12242),(4032,302)):
        bound = F(4*comb(M+3,3),1 << (D//4))
        need(bound < 1,'finite uniform avoidance has positive fair-cylinder mass')
        bounds.append(dict(M=M,D=D,upper_bound_numerator=bound.numerator,
                          upper_bound_denominator_bits=bound.denominator.bit_length(),
                          log2_upper_bound_floor=bound.numerator.bit_length()-bound.denominator.bit_length()))
    print(json.dumps(dict(conditional_mass_checks=count,control_measures=rows,
                         rational_separation_checks=separated,finite_bad_mass_bounds=bounds)),flush=True)


def residue_future_status(residue,bits):
    """Return the forced P5 prefix of a whole dyadic ball; no guessed bits."""
    T = 0
    word = []
    while True:
        residue %= 1 << bits
        if residue == 0:
            if bits >= 4:
                return dict(status='outside_D' if not word else 'uniform_exit',
                            accepted_time=T-(word[-1]+1) if word else 0)
            return dict(status='unresolved',determined_departures=''.join(map(str,word)),precision_left=bits)
        depth = atk.v2(residue)
        if depth not in (2,3):
            return dict(status='outside_D' if not word else 'uniform_exit',
                        accepted_time=T-(word[-1]+1) if word else 0)
        if bits < depth+1:
            raise ArithmeticError('a nonzero residue determines its valuation')
        residue = (3**depth*residue+(1 << depth)) >> (depth+1)
        bits -= depth+1
        T += depth+1
        word.append(depth)


def canonical_periods():
    rows = []
    for p in ((2,3),(2,2,3),(2,3,3)):
        t,o,E = atk.data(p)
        Q = 3**o-(1 << t)
        current = E % Q
        initial = current
        inv = pow(2,-t,Q)
        cycle = []
        while True:
            current = current*inv % Q
            cycle.append(current)
            if current == initial:
                break
            need(len(cycle) <= Q,'finite unit orbit modulo Q')
        period = len(cycle)
        candidates = []
        for residue,C in enumerate(cycle,1):
            if not (C > 0 and C % 4 == 0):
                continue
            # Split parity only when needed for B=1 modulo four.
            h = period if (o*period) % 2 == 0 else 2*period
            for n0 in range(residue,residue+h,period):
                e = n0*o
                y,rem = divmod(C*3**e-E,Q)
                root,rem2 = divmod(C*(1 << (n0*t))-E,Q)
                need(not rem and not rem2,'complete coefficient progression integral')
                s = atk.v2(C)+atk.v2(3**(o*h)-1)
                status = residue_future_status(y % (1 << s),s)
                if status.get('accepted_time', 0) > 0:
                    need(y > 16, 'positive uniformly bounded future is below the full-hit threshold')
                literal = atk.cuts.periodic_fixture(p,n0,C)
                candidates.append(dict(n0=n0,h=h,C=C,s=s,endpoint_residue=y % (1 << s),**status,
                                       literal_at_first=literal is not None))
        # Required fixtures are included and all have the proved coefficient bounds.
        required = { (2,3):((58,68),(59,76)),(2,2,3):((151,268),(149,352)),
                     (2,3,3):((33,2512),(37,2044)) }[p]
        for n,C in required:
            fixture = atk.cuts.periodic_fixture(p,n,C)
            need(fixture is not None,'required literal guard')
            rec,Y = fixture
            root = (C*(1 << (n*t))-E)//Q
            need(4 <= root < 1 << (n*t),'ordinary root below its past modulus')
            need(0 < C < Q and C % 4 == 0,'canonical coefficient range')
            need(6*(3**rec['s'])*C > Q,'first-boundary lower coefficient bound')
            need(C == E*pow(2,-n*t,Q) % Q,'canonical least coefficient residue')
            need(any(a['C'] == C and n >= a['n0'] and (n-a['n0']) % a['h'] == 0 for a in candidates),
                 'complete progression list contains required fixture')
        counts = {tag:sum(a['status'] == tag for a in candidates)
                  for tag in ('outside_D','uniform_exit','unresolved')}
        rows.append(dict(past=''.join(map(str,p)),t=t,o=o,Q=Q,coefficient_cycle=period,
                         distinct_multiples_of_four=len({a['C'] for a in candidates}),
                         progressions=len(candidates),counts=counts,candidates=candidates))
    print(json.dumps(dict(canonical_periodic_progressions=rows)),flush=True)


def literal_223_eliminations():
    t,o,E = atk.data((2,2,3))
    Q = 3**o-(1 << t)
    excluded = []
    for n0,C in ((40,164),(45,332),(60,548),(158,288)):
        for j in range(9):
            n=n0+166*j
            R,rem = divmod(C*(1 << (n*t))-E,Q)
            need(not rem,'integral root of excluded canonical progression')
            if C in (164,332,548):
                need(R % 3 == 0 and R >= 12,
                     'first depth-two predecessor loses to an available depth-three predecessor')
                # At the first endpoint f_2(R), the depth-three predecessor is 2R/3.
                need(2*R//3 >= 4,'alternative greedy predecessor is positive and allowed')
            else:
                need(R % 9 == 5 and (8*R-4) % 9 == 0 and (8*R-4)//9 >= 4,
                     'purported root has a further depth-two predecessor')
            need(atk.cuts.periodic_fixture((2,2,3),n,C) is None,
                 'literal greedy-past replay rejects these progressions')
        excluded.append(dict(n0=n0,C=C,h=166,
                             reason='first depth two loses greedily' if C!=288 else 'root extends'))
    new = atk.cuts.periodic_fixture((2,2,3),213,940)
    need(new is not None,'new canonical surviving family has a literal ordinary first boundary')
    rec,Y = new
    need(rec['future_word'] == '3' and rec['future_time'] == 4,'new family actual future')
    print(json.dumps(dict(literal_223_exclusions=excluded,
                         new_223_fixture={k:rec[k] for k in ('n','C','s','d','kappa','delta','e','future_word','future_time')},
                         complete_unresolved_223=[dict(C=C,n0=n0,h=166) for C,n0 in ((268,151),(352,149),(940,47))])),flush=True)


def canonical_finite_checks():
    pth = BASE / 'power_separation/joint_residue_transfer/phase_filters/evidence/util/parameter_cover.py'
    sp = importlib.util.spec_from_file_location('canonical_boundary_cover',pth)
    cv = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(cv)
    # All 67 coefficient/parity progressions: check the stable-ball conclusions
    # on 101 fixed ordinary parameters each, including outside-D cases.
    checked = 0
    for p in ((2,3),(2,2,3),(2,3,3)):
        t,o,E = atk.data(p)
        Q=3**o-(1 << t)
        C0=E % Q
        C=C0
        seq=[]
        while True:
            C=C*pow(2,-t,Q) % Q
            seq.append(C)
            if C==C0: break
        h=len(seq) if o*len(seq)%2==0 else 2*len(seq)
        for res,C in enumerate(seq,1):
            if not C or C%4: continue
            for n0 in range(res,res+h,len(seq)):
                s=atk.v2(C)+atk.v2(3**(o*h)-1)
                Y=cv.affine_residue(C,3**o,E,Q,n0,s)
                status=residue_future_status(Y,s)
                for j in range(101):
                    n=n0+h*j
                    actual=cv.replay(C,3**o,E,Q,n)
                    need(actual['resolved'],'small original-parameter replay resolves')
                    need(cv.affine_residue(C,3**o,E,Q,n,s)==Y,'fixed stable ball in the whole progression')
                    if status['status'] != 'unresolved':
                        need(actual['time']==status['accepted_time'],'uniform exit against exact parameter replay')
                    checked += 1
    print(json.dumps(dict(stable_progression_replays=checked)),flush=True)
    out,_=cv.periodic_cover((2,2,3),47,940,10**18)
    need(not out['failures'] and not out['unresolved'],'complete finite new-family cover')


def canonical_controls():
    # The signed cycle has C=0 and a negative carry, outside the positive-C proof.
    t,o,E=atk.data((2,),3,-1)
    Q=3**o-(1 << t)
    need(E==-4 and Q==1 and Q*4+E==0,'minus fixed cycle has C=0')
    word=(3,3,2,2,2,3)
    T,O,E=atk.data(word,5,1)
    R,Y=14743768,214550063188
    Q=5**O-(1 << T)
    quinary_C=Y-R
    need(Q*R+E==quinary_C*(1 << T) and Q*Y+E==quinary_C*5**O,'same quinary ordinary past')
    need(R >= 1 << T and Y >= 5**O and quinary_C>Q,
         'literal quinary prefix fails the first-boundary height premise')
    small=[]
    for a in (6,16,26,36):
        k=3*a+2
        T,O,E=atk.data((3,)*a+(2,))
        Q=3**O-(1 << T)
        R=(28*(1 << (4*a))-8)//11
        Y=7*(3**k-1)//22
        C=Y-R
        need(22*C==7*Q+9,'exact original-power canonical slope')
        need(0<C<Q and R < 1 << T,'canonical power heights')
        need(C==E*pow(2,-T,Q)%Q,'canonical coefficient at the fixed original power')
        small.append(a)
    print(json.dumps(dict(canonical_controls=dict(minus_C=0,quinary_C=quinary_C,
                                                  quinary_root_above_past_modulus=True,
                                                  exact_power_slope_parameters=small))),flush=True)


def constructed_nonpower():
    """Verify the retained ordinary integer; do not rerun its discovery search."""
    raw = json.loads((HERE.parent / 'assets/near_power_nonpower.json').read_text())
    a, k, last, saving = raw['a'], raw['k'], raw['tested_precision'], raw['saving_bits']
    need((a,k,last,saving) == (1006,3020,4032,302), 'retained witness parameter domain')
    U = int(raw['U_hex'],16)
    power = 3**k
    need(3**(k-1) < U < power, 'strictly between consecutive powers of three')
    need(0 < power-U <= 22*(1 << last), 'same real height as the original power')
    need(U.bit_length() == 4787 and (power-U).bit_length() == 4036, 'stated exact witness sizes')
    z, rem = divmod(7*(U-1),22)
    need(not rem and z > 0, 'one ordinary positive source')
    actual, _, exit_block = atk.future(z,cap=2000)
    need(exit_block is not None, 'full future resolves rather than exhausting a cap')
    need(atk.data(actual)[0] == raw['actual_future_time'] == 4024, 'full actual future with terminal guards')
    cert = all_precision_certificate(U,last,saving,256)
    print(json.dumps(dict(constructed_nonpower={key:value for key,value in raw.items() if key != 'U_hex'},
                         all_precision_certificate=cert)),flush=True)


def nonpower(which):
    name, last, saving, spacing = (
        ('weak_fake.json',4789,302,256) if which == 'weak'
        else ('strong_fake.json',163227,12242,8192)
    )
    raw = json.loads((BASE / 'terminal_bank/evidence/assets' / name).read_text())
    U = int(raw['U_hex'],16)
    result = all_precision_certificate(U,last,saving,spacing,verbose='--progress' in sys.argv)
    print(json.dumps(dict(control=name,k_scale=raw['k_scale'],certificate=result)),flush=True)


if __name__ == '__main__':
    if '--weak' in sys.argv:
        nonpower('weak')
    elif '--strong' in sys.argv:
        nonpower('strong')
    elif '--constructed' in sys.argv:
        constructed_nonpower()
    elif '--canonical-finite' in sys.argv:
        canonical_finite_checks()
    else:
        small_checks()
        saturation_checks()
        fixtures()
        measure_checks()
        canonical_periods()
        literal_223_eliminations()
        canonical_controls()
