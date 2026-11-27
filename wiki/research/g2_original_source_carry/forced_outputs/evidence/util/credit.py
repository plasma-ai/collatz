"""Same-original excursion credit and deep-source stress tests.

No search over new graph mechanisms. Exact tests of the existing first exit,
its existing return, and the missing depth-transfer input. Checks survive -O.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
import json

OUT = Path(sys.argv[1])
A = '1110110'
G = (F(17, 36), F(-95, 36))  # native coordinates
K = F(459, 1024)  # original leading coefficient, never reset
WX = '11' + '11100000000001110111110'
WY = '00' + '11100001111110111000100'


def need(c, msg):
    if not c:
        raise ValueError(msg)


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def d(x):
    return ((x+1) & -(x+1)).bit_length()-1


def J(x):
    return (1 << d(x))*((x+1) >> d(x))**9


def fullD(x):
    ans = 0
    for t in range(15*(x+1).bit_length()+1):
        ans = max(ans, 3*d(x)-2*t)
        x = T(x)
    return ans


def ancestor(x):
    u, v = x+1, 0
    while u % 3 == 0:
        u //= 3
        v += 1
    return (u << v)-1


def branch(w):
    P, C, Q = 1, 0, 1
    for ch in w:
        if ch == '1':
            P, C = 3*P, 3*C+Q
        Q *= 2
    return P, C, Q


def state_path(wx, wy):
    a, b = G
    rows = []
    for t, (i, j) in enumerate(zip(wx, wy)):
        rows.append((a, b))
        i, j = int(i), int(j)
        aa = a*F(3**j, 3**i)
        a, b = aa, (3**j*b+j-aa*i)/2
    rows.append((a, b))
    return rows


def trace(x, length):
    xs, os = [x], [0]
    for _ in range(length):
        os.append(os[-1]+xs[-1] % 2)
        xs.append(T(xs[-1]))
    return xs, os


def realize_pair(w, pad=0):
    word = A*(2+pad)+w+A
    P, C, Q = branch(word)
    residue = (-C*pow(P, -1, Q)) % Q
    for lift in range(4, 100):
        n = residue+lift*Q
        M = F(459*(n+1)-312, 1024)
        if M.denominator != 1:
            continue
        m = int(M)-1
        xs, ox = trace(n, len(word))
        ys, oy = trace(m, len(word)-8)
        tx, sy = 14+7*pad, 6+7*pad
        if ''.join(str(z % 2) for z in ys[sy:sy+len(WY)*(len(w)//len(WX))]) != WY*(len(w)//len(WX)):
            continue
        need(J(m) < J(n), 'unchanged original payment')
        return n, m, xs, ox, ys, oy, tx, sy
    raise ValueError('no positive guarded pair')


states = state_path(WX, WY)
need(states[-1] == G, 'the existing exit has a literal G return')
PX, CX, QX = branch(WX)
PY, CY, QY = branch(WY)
need(PX == PY and QX == QY, 'closed return odd counts and clocks')
need(PX < QX, 'this return contracts')
tile = dict(input=WX, source=WY, length=len(WX), odd_count=WX.count('1'),
            multiplier=str(F(PX, QX)), native_input_deposit=CX,
            native_source_deposit=CY, input_fixed_point=str(F(CX, QX-PX)))
EX, EY = CX+QX-PX, CY+QY-PY
input_shifted_fixed = F(EX, QX-PX)
run_ratio = F(PX, QX)+F(EX, QX*32)
need(run_ratio < 1, 'positive G entries give a uniform contraction for this tile')
tile.update(shifted_input_deposit=EX, shifted_source_deposit=EY,
            positive_log_cost_over_inverse_X=str(F(72*EY, 17*PY)),
            contraction_for_G_X_ge_32=str(run_ratio),
            repeated_run_cost_over_inverse_last_X=str(F(72*EY, 17*PY)/(1-run_ratio)))

rows = []
for repetitions, pad in [(1, 0), (1, 12), (2, 20), (4, 36), (8, 68)]:
    n, m, xs, ox, ys, oy, tx, sy = realize_pair(WX*repetitions, pad)
    product_input = product_source = F(1)
    positive_variation = F(1)
    first_H = None
    detail = []
    for u in range(len(WX)*repetitions+1):
        x, y = xs[tx+u], ys[sy+u]
        a, b = states[u % len(WX)]
        need(y == a*x+b, 'same original actual two-coordinate recurrence')
        p = F(3**ox[tx+u], 2**(tx+u))
        q = F(3**oy[sy+u], 2**(sy+u))
        need(a*p/q == K, 'entire original gain compensates every slope change')
        X, Y = x+1, y+1
        rho = (b+1-a)/(a*X)
        H = F(Y, 1)/(a*X)
        need(H == 1+rho and H > 0, 'signed shifted carry')
        need(F(Y, 1)/q == K*F(X, 1)/p+(b+1-a)/q,
             'exact whole-original completion identity')
        if first_H is None:
            first_H = H
        need(H/first_H == product_source/product_input,
             'all even deposits telescope without dropping any gain factor')
        if u in [0, 1, 2, len(WX), len(WX)*repetitions]:
            detail.append(dict(offset=u, x=str(x), y=str(y), slope=str(a),
                               shifted_carry=str(b+1-a), rho=str(rho),
                               P_over_Q=str(p/q), H=str(H)))
        if u == len(WX)*repetitions:
            break
        fi = F(X+1, X) if x % 2 == 0 else F(1)
        fs = F(Y+1, Y) if y % 2 == 0 else F(1)
        product_input *= fi
        product_source *= fs
        positive_variation *= max(F(1), fs/fi)
    need(positive_variation >= max(F(1), H/first_H), 'positive charges dominate only net change')
    need(positive_variation <= product_source, 'the positive relative charge includes no more than all source deposits')
    # The full source-completion product telescopes even though the positive
    # signed-ratio charge does not. Check its closed form at every whole tile.
    X0, Y0 = xs[tx]+1, ys[sy]+1
    for j in range(repetitions):
        XX, YY = xs[tx+j*len(WX)]+1, ys[sy+j*len(WY)]+1
        NX = xs[tx+(j+1)*len(WX)]+1
        need(F(NX, XX) <= run_ratio, 'uniform contraction on every actual G return')
        product = F(1)
        for ell in range(len(WY)):
            yy = ys[sy+j*len(WY)+ell]
            if yy % 2 == 0:
                product *= F(yy+2, yy+1)
        need(product == 1+F(EY, PY*YY), 'all source deposits in one contracting tile')
    floor = all(J(z) >= J(n) for z in xs[:tx+len(WX)*repetitions+1])
    afloor = all(J(ancestor(z)) >= J(n) for z in xs[:tx+len(WX)*repetitions+1])
    rows.append(dict(repetitions=repetitions, pad=pad, n=str(n), m=str(m),
                     D_n=fullD(n), D_m=fullD(m), forward_floor=floor,
                     ancestor_floor=afloor, positive_variation_minus_one=str(positive_variation-1),
                     signed_net=str(H/first_H-1),
                     exact_positive_variation=str(positive_variation), exact_signed_ratio=str(H/first_H),
                     details=detail))

# Immediate mismatch runs from this exact G chart cannot be arbitrarily long.
# Input 1^r means 2^r | X. Source 0^r means 2^r | y.
# 36y=17X-112, so r <= v2(112)=4.
need((112 & -112).bit_length()-1 == 4, 'exact mismatch wall')
run_rows = []
for r in range(1, 7):
    reachable = []
    for k in range(2**r):
        x, y = 36*k+31, 17*k+12
        xx, yy = x, y
        good = True
        for _ in range(r):
            if xx % 2 != 1 or yy % 2 != 0:
                good = False
                break
            xx, yy = T(xx), T(yy)
        if good:
            reachable.append(k)
    need(bool(reachable) == (r <= 4), 'sharp mismatch run bound')
    run_rows.append(dict(length=r, one_k=reachable[0] if reachable else None))

# Stress the ORIGINAL source: at input t=14/source s=6 take Y=2^d*u.
# Reverse the original AA and original source 111110 exactly. Three congruences
# enforce the same pair, not a new rational or a source refreshed at t=14.
deep = []
for depth in [8, 16, 32, 64, 128, 256, 512]:
    # X=(36Y+76)/17 and N=(16384X-50456)/59049.
    # Work directly modulo 17*59049. The coefficient is invertible after
    # separating the fixed additive term.
    modulus = 17*59049
    # 16384*(36Y+76)-17*50456 = 17*59049*N.
    coeff = 16384*36*(1 << depth)
    const = 16384*76-17*50456
    common = gcd(coeff, modulus)
    need(const % common == 0, 'reverse guard CRT compatible')
    coeff, const, modulus = coeff//common, const//common, modulus//common
    need(gcd(coeff, modulus) == 1, 'reverse guard CRT invertible')
    residue = (-const*pow(coeff, -1, modulus)) % modulus
    found = None
    for k in range(500):
        u = residue+k*modulus
        if u % 2 == 0 or u == 0:
            continue
        Y = (1 << depth)*u
        X = F(36*Y+76, 17)
        N = F(16384*X-50456, 59049)
        M = F(64*Y-32, 243)
        if X.denominator != 1 or N.denominator != 1 or M.denominator != 1:
            continue
        n, m = int(N)-1, int(M)-1
        xs, ox = trace(n, 14)
        ys, oy = trace(m, 6)
        need(xs[-1]+1 == X and ys[-1]+1 == Y, 'complete original backward guards')
        need(''.join(str(z % 2) for z in xs[:-1]) == A+A, 'input original AA word')
        need(''.join(str(z % 2) for z in ys[:-1]) == '111110', 'source original six-step head')
        need(m+1 == F(459*(n+1)-312, 1024) and J(m) < J(n), 'original source payment')
        Dn, Dm = fullD(n), fullD(m)
        need(Dm >= 3*depth-12, 'deep whole future source contribution')
        if Dn != 9:
            continue
        found = dict(depth_at_source_six=depth, n=str(n), m=str(m), u=str(u),
                     D_n=Dn, D_m=Dm, D_input_cut=fullD(xs[-1]), D_source_cut=fullD(ys[-1]),
                     source_depth=d(m), input_depth=d(n),
                     three_divisible=(n % 3 == 0),
                     floor_to_input_fourteen=all(J(z) >= J(n) for z in xs),
                     ancestor_floor_to_input_fourteen=all(J(ancestor(z)) >= J(n) for z in xs),
                     source_lower_bound=3*depth-12)
        break
    deep.append(found or dict(depth_at_source_six=depth, found=False))

# A deep odd source shadows a literal rational input cycle. It can be charged
# against the unchanged original floor, not against a refreshed source.
p = 59
shadow = []
for _ in range(31):
    shadow.append(p)
    p = (3*p+17)//2 if p % 2 else p//2
need(p == 59 and sum(x % 2 for x in shadow) == 18, 'exact rational shadow cycle')
shadow_word = ''.join(str(x % 2) for x in shadow)
SP, SC, SQ = branch(shadow_word)
need(F(SC, SQ-SP) == F(59, 17), 'native rational cycle fixed point')
lam = F(SP, SQ)
zstar = F(76, 17)
for row in deep:
    if 'n' not in row or row['depth_at_source_six'] < 62:
        continue
    n = int(row['n'])
    xs, _ = trace(n, 76)
    need(''.join(str(x % 2) for x in xs[14:76]) == shadow_word*2,
         'ordinary input exactly shadows two rational cycles')
    need(F(xs[76]+1) == zstar+lam**2*(xs[14]+1-zstar), 'two-cycle contraction')
    need(d(xs[76]) >= 2 and J(xs[76]) < J(n), 'long early source run contradicts original floor')
    row['floor_refutation_clock'] = 76
    row['floor_refutation_J_ratio'] = str(F(J(xs[76]), J(n)))

# Strongest floor repair test: put the SAME deep source run after a long
# original GE prefix. Check the entire finite forward and odd-ancestor floors,
# including the shadow run, not just the entrance to it.
late = []
for blocks in [4, 8, 16, 32, 64]:
    depth = 7*blocks
    P, C, Q = branch(A*blocks)
    Cshift = C+Q-P
    modulus = 17*P
    coeff = Q*36*(1 << depth)
    const = Q*76-17*Cshift
    common = gcd(coeff, modulus)
    need(const % common == 0, 'late original guard compatible')
    coeff, const, modulus = coeff//common, const//common, modulus//common
    residue = (-const*pow(coeff, -1, modulus)) % modulus
    found = None
    for lift in range(200):
        u = residue+lift*modulus
        if u % 2 == 0 or u <= 0:
            continue
        Y = (1 << depth)*u
        X = F(36*Y+76, 17)
        N = (Q*X-Cshift)/P
        need(N.denominator == 1, 'late original input integral')
        n = int(N)-1
        if n % 3 != 0:
            continue
        M = F(459*N-312, 1024)
        need(M.denominator == 1, 'same originally selected source integral')
        m = int(M)-1
        tx, sy = 7*blocks, 7*blocks-8
        xs, ox = trace(n, tx+depth)
        ys, oy = trace(m, sy+depth)
        need(xs[tx]+1 == X and ys[sy]+1 == Y, 'same source reaches prescribed deep cut')
        need(''.join(str(x % 2) for x in xs[:tx]) == A*blocks, 'complete original GE prefix')
        need(''.join(str(y % 2) for y in ys[sy:sy+depth]) == '1'*depth, 'complete source odd run')
        need(J(m) < J(n) and F(3**ox[tx], 2**tx)/F(3**oy[sy], 2**sy) == F(243, 256),
             'original price and entire original gain at deep cut')
        Dn = fullD(n)
        floor = all(J(x) >= J(n) for x in xs)
        afloor = all(J(ancestor(x)) >= J(n) for x in xs)
        if Dn != 9 or not floor or not afloor:
            continue
        Dm = fullD(m)
        need(Dm >= 3*depth-2*sy, 'whole source D with original clock discount')
        a, b = G
        H_previous = None
        max_abs_rho = F(0)
        for u0 in range(depth+1):
            xx, yy = xs[tx+u0], ys[sy+u0]
            need(yy == a*xx+b, 'unchanged affine coordinates through the whole deep run')
            pp = F(3**ox[tx+u0], 2**(tx+u0))
            qq = F(3**oy[sy+u0], 2**(sy+u0))
            need(a*pp/qq == K, 'all later slope increases include full original gains')
            rho = (b+1-a)/(a*(xx+1))
            H = 1+rho
            max_abs_rho = max(max_abs_rho, abs(rho))
            need(H > 0 and (H_previous is None or H <= H_previous),
                 'deep source odd run has zero positive signed-relative charge')
            H_previous = H
            if u0 < depth:
                ii, jj = xx % 2, yy % 2
                aa = a*F(3**jj, 3**ii)
                a, b = aa, (3**jj*b+jj-aa*ii)/2
        input_run_odds = ox[tx+depth]-ox[tx]
        defect = depth-input_run_odds
        found = dict(blocks=blocks, prescribed_depth=depth, n=str(n), m=str(m),
                     cofactor=str(u), input_cut=tx, source_cut=sy,
                     D_n=Dn, D_m=Dm, source_D_lower_bound=3*depth-2*sy,
                     floor_through=tx+depth, ancestor_floor=True, three_divisible=True,
                     original_J_ratio=str(F(J(m), J(n))),
                     D_input_cut=fullD(xs[tx]), D_source_cut=fullD(ys[sy]),
                     source_minus_input_run_odds=defect,
                     original_gain_ratio_at_run_end=str(F(243, 256)*F(3)**(-defect)),
                     run_slope_increase='3^'+str(defect), positive_relative_charge=0,
                     max_abs_relative_carry=str(max_abs_rho))
        break
    late.append(found or dict(blocks=blocks, prescribed_depth=depth, found=False))

ans = dict(tile=tile, original_pair_fixtures=rows, sharp_mismatch_wall=run_rows,
           deep_source_fixtures=deep, late_deep_fixtures=late,
           shadow=dict(numerator_cycle=shadow, word=shadow_word, period=31, odds=18,
                       native_fixed_point='59/17', shifted_fixed_point='76/17', multiplier=str(lam)),
           scope='Exact finite ordinary fixtures and identities; no complete S minimum or infinite supplier asserted.')
# Native controls and the literal shifted-coordinate distinction used above.
controls = []
for q, c, seed in [(3, -1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1), (5, 1, 13), (5, 1, 17)]:
    seq, z = [], seed
    while not seq or z != seed:
        need(z not in seq and len(seq) < 100, 'native control closes at seed')
        seq.append(z)
        z = (q*z+c)//2 if z % 2 else z//2
    controls.append(dict(q=q, c=c, cycle=seq, shifted_odd_additive=str(F(c+2-q, 2))))
need(all(F(r['shifted_odd_additive']) == -1 for r in controls), 'controls do not have the ternary positive deposit identity')
ans['controls'] = controls
(OUT/'credit.json').write_text(json.dumps(ans, indent=2)+'\n')
print(json.dumps(dict(tile=tile, fixtures=[{k:r[k] for k in ['repetitions','pad','D_n','D_m','forward_floor','ancestor_floor','positive_variation_minus_one','signed_net']} for r in rows],
                     deep=[{k:r.get(k) for k in ['depth_at_source_six','found','D_n','D_m','floor_to_input_fourteen','ancestor_floor_to_input_fourteen','three_divisible','floor_refutation_clock']} for r in deep],
                     late=[{k:r.get(k) for k in ['blocks','found','D_n','D_m','floor_through','ancestor_floor','D_input_cut','D_source_cut']} for r in late]), indent=2))
