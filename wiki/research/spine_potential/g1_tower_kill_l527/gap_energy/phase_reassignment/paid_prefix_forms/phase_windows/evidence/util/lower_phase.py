"""Finite scans: lower-phase signed representation of one terminal block.

Packing frame: a bit-charged signed correction R (|R| below the interval) of
3^a u0 - 1 reduces to a ones- or zeros-run of 3^a u0 - 1 (plus one bit).
Norm frame: the cone lift 3^a u0 + R = Z (R least signed residue mod 2^K)
and its connector 3^(P-a) Z + (C - 3^(P-a) R) = 2^K v, both fully charged.
Run scores and complete-circuit comparisons are exact. The selected-subset display is diagnostic only.
"""
import json, math, sys, time
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)
HERE = Path(__file__).parent
OUTPUT=HERE.parent/'output'
OUTPUT.mkdir(exist_ok=True)
FX = json.loads((HERE.parent/'assets/fixtures.json').read_text())
from ledger_checks import need
ALPHA = math.log2(3); P_PRICE = F(1,100); EPS = F(1,64)

def I(x): return int(x)
def out(n, q=3):
    n=abs(n)
    need(n>0, 'nonzero outside part')
    n >>= (n & -n).bit_length()-1
    # Exact binary extraction of the multiplier valuation avoids quadratic
    # repeated division when the phase itself has thousands of digits.
    powers=[]; power=q
    while n%power==0:
        n//=power; powers.append(power); power*=power
    for power in reversed(powers):
        if n%power==0: n//=power
    return n

def profile(coords,q=3):
    need(all(coords), 'nonzero coordinates')
    g=math.gcd(*coords)
    cs=[x//g for x in coords]
    return max(map(abs,cs)),math.prod(out(x,q) for x in cs)

def scaled_compare(left,right):
    a,b,e=left; c,d,f=right
    x=a*d; y=c*b; shift=e-f
    bx=x.bit_length()+shift; by=y.bit_length()
    if bx!=by: return (bx>by)-(bx<by)
    if shift>=0: x<<=shift
    else: y<<=-shift
    return (x>y)-(x<y)

def reward_bounds(metric,bits):
    H,O=metric
    sh=max(0,H.bit_length()-bits); so=max(0,O.bit_length()-bits)
    hl=H>>sh; ol=O>>so
    hu=hl+int(H!=(hl<<sh)); ou=ol+int(O!=(ol<<so))
    exponent=63*sh-64*so
    return (hl**63,ou**64,exponent),(hu**63,ol**64,exponent)

def reward_better(candidate,incumbent):
    # epsilon=1/64: maximize H_product^63/O_product^64. Leading-bit
    # enclosures decide almost all comparisons; refinement is exact and
    # terminates even for ties when every original integer bit is retained.
    if candidate==incumbent: return False
    bits=128
    while True:
        cl,cu=reward_bounds(candidate,bits)
        il,iu=reward_bounds(incumbent,bits)
        if scaled_compare(cu,il)<=0: return False
        if scaled_compare(cl,iu)>0: return True
        bits*=2

def comparison_checks():
    for h in range(1,8):
        for o in range(1,8):
            for H in range(1,8):
                for O in range(1,8):
                    need(reward_better((h,o),(H,O))==(h**63*O**64>H**63*o**64),
                         'independent exact reward comparison')
    need(reward_better(((1<<200)+1,1),(1<<200,1)), 'close comparison refines its enclosure')
    for q in (3,5):
        for e in range(100):
            need(out(7*q**e*2**e,q)==7, 'exact multiplier extraction')

def lg(n): return math.log2(n) if n.bit_length() < 1000 else (n.bit_length()-60) + math.log2(n >> (n.bit_length()-60))
def longest_ones(w):
    c = 0
    while w: w &= w >> 1; c += 1
    return c
def run_in(N, lo, hi):
    """longest ones-run and zeros-run of N inside bits [lo, min(hi, bitlen N))"""
    hi = min(hi, N.bit_length())
    if hi <= lo: return 0, 0
    W = hi-lo; m = (1 << W)-1; w = (N >> lo) & m
    return longest_ones(w), longest_ones(~w & m)

def rows(name):
    rs = FX[name]
    return [dict(u=I(r['u']), v=I(r['v']), k=r['k'], D=r['D'], C=I(r['C'])) for r in rs]

def prefix(rs, j, q=3, sign=1):
    u0 = rs[0]['u']; K = P = 0; ts = []
    Ds = [r['D'] for r in rs[:j]]
    for i, r in enumerate(rs[:j]):
        later = sum(Ds[i+1:])
        ts.append(sign * r['C'] * (1 << K) * q**later)
        K += r['k']; P += r['D']
    v = rs[j-1]['v']
    need(q**P*u0 + sum(ts) == v << K, 'one original source identity')
    return u0, ts, K, P, v

def phi_multi(coords,q=3):
    H,O=profile(coords,q)
    return lg(H)-lg(O),lg(H)

def packing(name, s):
    rs = rows(name); res = []
    for j in range(1, len(rs)+1):
        u0, ts, K, P, v = prefix(rs, j)
        r = rs[j-1]; Kp = K - r['k']
        lo, hi = Kp + r['C'].bit_length(), K
        r_lit = max(0, r['k'] - r['C'].bit_length() - s)
        val_lit = r_lit - P_PRICE*P
        a_min = 0  # The entire lower-phase domain is scanned, without a floating cutoff.
        best = (None, F(-10**9)); best_any = (None, F(-10**9)); actual_lit = None
        N = 3**a_min * u0
        for a in range(a_min, P+1):
            ones, zeros = run_in(N - 1, lo, hi)
            if a == P: actual_lit = ones
            val = max(0, max(ones, zeros) + 1 - s) - P_PRICE*a
            if val > best[1]: best = ((a, ones, zeros), val)
            o2, z2 = run_in(N - 1, Kp, 10**9)
            val2 = max(0, max(o2, z2) + 1 - s) - P_PRICE*a
            if val2 > best_any[1]: best_any = ((a, o2, z2), val2)
            N *= 3
        res.append(dict(prefix=j, K=K, P=P, window=[lo, hi], a_min=a_min, literal_reward=r_lit,
                        literal_value=str(val_lit), literal_value_f=float(val_lit),
                        actual_source_run_at_literal_phase=actual_lit,
                        best_reassigned=best[0], best_reassigned_value=str(best[1]), best_reassigned_value_f=float(best[1]),
                        best_any_window=best_any[0], best_any_value_f=float(best_any[1])))
    return res

def norm(name, prefixes, q=3, sign=1):
    rs = rows(name); res = []
    for j in prefixes:
        u0, ts, K, P, v = prefix(rs, j, q, sign)
        src = q**P*u0; end = v << K; C = sum(ts)
        phi_o, _ = phi_multi([src] + ts + [-end], q)
        phi_l3, hl3 = phi_multi([src, C, -end], q)
        best = None; best_metric = None; best_sel = None; mod = 1 << K
        X = u0
        for a in range(0, P+1):
            R = (-X) % mod
            if R > mod//2: R -= mod
            if R == 0 or X + R == 0: X *= q; continue
            Z = X + R
            H1,O1 = profile([X,R,-Z],q)
            p1,h1=lg(H1)-lg(O1),lg(H1)
            C2 = C - q**(P-a)*R
            if C2 == 0: X *= q; continue
            need(q**(P-a)*Z+C2==end,'complete connector')
            H2,O2=profile([q**(P-a)*Z,C2,-end],q)
            p2,h2=lg(H2)-lg(O2),lg(H2)
            metric=(H1*H2,O1*O2)
            D = phi_o - p1 - p2; price = D + float(EPS)*(h1+h2)
            r1, r2 = p1 - float(EPS)*h1, p2 - float(EPS)*h2
            sel = phi_o - max(r1, 0) - max(r2, 0) if (r1 > 0 or r2 > 0) else phi_o - max(r1, r2)
            if best is None or reward_better(metric,best_metric):
                best=(price,a,p1,h1,p2,h2,D)
                best_metric=metric
                best_data=dict(first=[str(X),str(R),str(-Z)],
                               second=[str(q**(P-a)*Z),str(C2),str(-end)],
                               height_product=str(metric[0]),outside_product=str(metric[1]))
            if best_sel is None or sel < best_sel[0]: best_sel = (sel, a, r1, r2)
            X *= q
        res.append(dict(prefix=j, K=K, P=P, phi_original=phi_o, delta_K=(1-3*ALPHA/5)*K,
                        literal_3term_phi=phi_l3, literal_3term_logH=hl3,
                        best_circuit=dict(zip(['price','a','phi1','logH1','phi2','logH2','D'], best)),
                        best_selected_diagnostic=dict(zip(['price','a','reward1','reward2'], best_sel)),
                        exact_best=best_data))
    return res

if __name__ == '__main__':
    comparison_checks()
    t = time.time(); out_ = {}
    out_['packing_deep_s12'] = packing('deep', 12)
    out_['packing_crt_s8'] = packing('crt', 8)
    print('packing done', round(time.time()-t,1), flush=True)
    out_['norm_deep'] = norm('deep', [1, 2, 6, 12, 19])
    out_['norm_crt'] = norm('crt', [1, 2])
    out_['norm_stair14'] = norm('stair14', [14])
    out_['norm_negative_stair8'] = norm('stair8_q3_s-1', [8], 3, -1)
    out_['norm_five_stair8'] = norm('stair8_q5_s1', [8], 5, 1)
    print('norm done', round(time.time()-t,1), flush=True)
    (OUTPUT/'lower_phase.json').write_text(json.dumps(out_, indent=1, default=str))
