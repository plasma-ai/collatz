"""Exact envelope, rational-phase and integer-root controls.

These finite tests supplement the written proofs and establish no H2 supplier.
"""
from fractions import Fraction as F
from math import gcd, log2
from .words import stage, orbit_tape
from .checks import require as need


def v2(x):
    need(x != 0, 'nonzero valuation argument')
    return (abs(x) & -abs(x)).bit_length() - 1


def qbrute(r, M):
    N = 1 << M
    h, a, b = min((a + (-a*r) % N, a, (-a*r) % N)
                  for a in range(1, N+1))
    return F(N, h), (a, b)


def hbrute(r, M):
    N = 1 << M
    return min((max(b, (b*r-1) % N+1), b, (b*r-1) % N+1)
               for b in range(1, N+1))


def integer_safe_brute(r, M):
    N = 1 << M
    choices = []
    for a in range(1,N+1):
        b0 = (-a*r) % N
        for b in (b0,b0-N):
            if b < 0 and b % a == 0:
                continue
            choices.append((a+abs(b),a,b))
    h,a,b = min(choices)
    return F(N,h),(a,b)


def envelope_checks():
    checked = 0
    for M in range(1, 9):
        N = 1 << M
        for r in range(N):
            q, _ = qbrute(r, M)
            h, b, c = hbrute(r, M)
            need(q <= h, 'upper envelope')
            # q >= min(h,sqrt(N))/2, without floating point.
            need(4*q*q >= min(h*h, N), 'lower envelope')
            checked += 1
    n, M = 27, 5
    h, b, c = hbrute(n, M)
    q, form = qbrute(n, M)
    need(h < n, 'N>n does not force h=n')
    q3, f3 = qbrute(3, 4)
    need(q3 == F(8, 3), 'finite Q* need not equal its rational cap')
    hn, bn, cn = hbrute((-5) % 64, 6)
    need(hn < 64-5, 'negative seed near-modulus bound is false')
    he, be, ce = hbrute(17, 5)
    need((he, be, ce) == (2, 2, 2), 'even-denominator minimizer')
    return dict(checked=checked, integer_h_counterexample=dict(n=n, M=M, h=h,
                witness=[b,c], q=str(q), form=form), q3=dict(M=4, q=str(q3), form=f3),
                negative_h=dict(seed=-5, M=6, h=hn, witness=[bn,cn]),
                even_approximant=dict(seed=17, M=5, h=he, witness=[be,ce],
                                     affine_first_state=4, actual_T_3_2_first_state=1))


def full_cycle_depths(y0, k, limit=10000):
    seen, ys = {}, []
    y = y0
    while y not in seen and len(ys) < limit:
        seen[y] = len(ys)
        ys.append(y)
        y = (3*y+k)//2 if y % 2 else y//2
    need(y in seen, 'selected finite control reaches a verified cycle')
    mu, period = seen[y], len(ys)-seen[y]
    ds = [v2(y+k) for y in ys]
    cyc = ds[mu:]
    phi = [max(3*cyc[(i+j) % period]-2*j for j in range(period))
           for i in range(period)]
    allphi = [0]*mu + phi
    for i in range(mu-1, -1, -1):
        allphi[i] = max(3*ds[i], allphi[i+1]-2)
    anchor_counts = {}
    for V in (0,1,2,3):
        cyc_count = sum(d <= V and p == 3*d for d,p in zip(cyc,phi))
        prefix_count = sum(ds[i] <= V and allphi[i] == 3*ds[i] for i in range(mu))
        tail = limit-mu
        count = prefix_count + tail//period*cyc_count
        count += sum(cyc[i] <= V and phi[i] == 3*cyc[i] for i in range(tail % period))
        anchor_counts[V] = count
    return dict(preperiod=mu, period=period, cycle=ys[mu:], anchors_10000=anchor_counts,
                max_state=max(ys), max_depth=max(ds))


def phase_control(c, k, L=10000):
    y, p, B, r, C, q = c, 1, 0, 0, 0, 1
    eps, sample = [], []
    for t in range(L):
        bit = y % 2
        e = (C+bit) % 2
        if q > c:
            m, rem = divmod(k*r-c, q)
            need(rem == 0 and 0 <= m < k, 'bounded rational phase')
            need(k*C == y+p*m, 'orbit plus phase split')
            need(e == m % 2, 'output phase ignores the copied tape')
        eps.append(e)
        r += e*q
        B = 3**bit*B + bit*q
        p *= 3**bit
        q *= 2
        C, rem = divmod(p*r+B, q)
        need(rem == 0, 'exact carry')
        y = (3*y+k)//2 if bit else y//2
        if t+1 in (64, 256, 1024, L):
            sample.append(dict(L=t+1, orbit_state=y, carry_bits=C.bit_length(),
                               odd_power_bits=p.bit_length(), residue_bits=r.bit_length()))
    need((k*r-c) % q == 0, 'rational seed residue')
    # k=1 has eventually-zero output; odd k>1 has period ord_k(2).
    period = 1
    if k > 1:
        while pow(2, period, k) != 1:
            period += 1
    start = c.bit_length()+1
    need(all(eps[i] == eps[i+period] for i in range(start, L-period)),
         'verified eventual output period')
    cyc = full_cycle_depths(c, k, L)
    return dict(seed=f'{c}/{k}', phase_period=period, seed_ones=sum(eps),
                carry_samples=sample, complete_orbit=cyc)


def fixture_control(label, L=10000):
    tape, j = [], 0
    while len(tape) < L+200:
        tape.extend(stage(j, label))
        j += 1
    tape = tape[:L+200]
    depths = [0]*len(tape)
    for t in range(len(tape)-2, -1, -1):
        depths[t] = depths[t+1]+1 if tape[t] else 0
    phi = [0]*len(tape)
    phi[-1] = 3*depths[-1]
    for t in range(len(tape)-2, -1, -1):
        phi[t] = max(3*depths[t], phi[t+1]-2)
    C, r, p, B, q, ones, plateau, longest = 0, 0, 1, 0, 1, 0, 0, 0
    for t, bit in enumerate(tape[:L]):
        e = (C+bit) % 2
        ones += e
        plateau = 0 if e else plateau+1
        longest = max(longest,plateau)
        r += e*q
        B = 3**bit*B+bit*q
        p *= 3**bit
        q *= 2
        C, rem = divmod(p*r+B, q)
        need(rem == 0, 'formal carry')
    return dict(length=L, finite_window_anchors={V:sum(depths[t] <= V and
                phi[t] == 3*depths[t] for t in range(L)) for V in (0,1,2,3)},
                seed_ones=ones, longest_zero_output_run=longest,
                final_residue_bits=r.bit_length(), final_carry_bits=C.bit_length(),
                tail_scope='anchor counts inspect the next 200 stored bits; not an infinite certificate')


def integer_positive_repair():
    # F(X)=(bX-c)^2 is >0 at every positive integer iff c/b is not one.
    cases = []
    for c,b in [(1,5),(7,5),(1,7),(13,11)]:
        need(gcd(b,c) == 1 and b > 1, 'root is a nonintegral rational')
        M = 64
        r = c*pow(b,-1,1<<M) % (1<<M)
        H = (b+c)**2
        need((b*r-c)**2 % (1<<(2*M)) == 0, 'quadratic tape congruence')
        need(all((b*n-c)**2 > 0 for n in range(1,100)), 'positive integer sample')
        q,_ = qbrute(c*pow(b,-1,1<<8) % (1<<8),8)
        qi, fi = integer_safe_brute(c*pow(b,-1,1<<10) % (1<<10),10)
        need(qi > max(b,c), 'integer-safe envelope exceeds the rational cap')
        cases.append(dict(seed=f'{c}/{b}', polynomial=[c*c,-2*b*c,b*b],
                          precision=2*M, height=H, log2_quality=2*M-log2(H),
                          positive_linear_cap=max(b,c), sample_linear_Q=str(q),
                          integer_safe_Q_at_10=str(qi), integer_safe_form_at_10=fi))
    # No claim of an actual supplier: every nonzero square respects n^2.
    checks = 0
    for n in (1,3,27,85):
        for M in range(1,11):
            N = 1<<M
            for b in range(1,65):
                c0 = b*n % N
                for z in (-1,0,1):
                    c = c0+z*N
                    if c > 0 and c % b == 0:
                        continue
                    need(b*n-c != 0, 'no positive integer zero')
                    Q = F(N*N,(b+abs(c))**2)
                    need(Q <= n*n, 'integer-source quadratic cap')
                    checks += 1
    return dict(rational_controls=cases, cap_checks=checks)


def map_controls():
    out=[]
    for n,a,b in [(5,3,-1),(17,3,-1),(-5,3,1),(-17,3,1),(7,5,1)]:
        tape,ys=orbit_tape(n,500,a,b)
        r,C,p,q=0,0,1,1
        for t,v in enumerate(tape):
            e=(C+b*v)%2
            r+=e*q
            Cnum=a**v*C+b*v+a**v*p*e
            need(Cnum%2==0,'general-map carry recurrence integral')
            C=Cnum//2
            p*=a**v
            q*=2
            need(r==n%q, 'fixed original source residue')
            need(C==ys[t+1]+p*((r-n)//q), 'source-dependent carry identity')
        out.append(dict(n=n,a=a,b=b,length=500,final_source_residue_bits=r.bit_length(),
                        final_carry_bits=abs(C).bit_length(),
                        outcome='finite quinary control' if a==5 else 'signed-cycle control'))
    return out


def minimal_source_tests():
    rows = []
    for k in (1,5,7):
        allowed = [c for c in range(1,13,2) if c % 4 != k % 4 and (2*c-k) % 3 != 0]
        for c in range(k+1,1000):
            if c % 2 == 0:
                need(c//2 < c, 'even descent')
            elif c % 4 == k % 4:
                d = (3*c+k)//4
                need((3*c+k) % 4 == 0 and d < c, 'two-step descent')
            if c % 2 and (2*c-k) % 3 == 0:
                pred = (2*c-k)//3
                need(0 < pred < c and pred % 2 == 1 and (3*pred+k)//2 == c,
                     'odd smaller predecessor')
        rows.append(dict(k=k, large_minimal_source_residues_mod12=allowed,
                         threshold=f'c>{k}'))
    return rows


def run():
    out = dict(envelope=envelope_checks(), minima=minimal_source_tests(),
               integer_positive=integer_positive_repair(), map_controls=map_controls(),
               auxiliary_counterexamples=dict(dual_positive_tail_signed_cycle=dict(
                   tape='(110)^infinity', real_tail=5, source=-5, sigma=0),
                   height_halving=dict(seed='2/5',next_seed='1/5',height_before=5,height_after=5)))
    out['rational_phases'] = [phase_control(c,k) for c,k in
                             [(1,1),(3,1),(27,1),(21845,1),(2**30,1),
                              (1,5),(7,5),(1,7),(13,7)]]
    out['formal_controls'] = {lab:fixture_control(lab) for lab in
                             ('L4901_k1','L4901_k2','L4902')}
    return out
