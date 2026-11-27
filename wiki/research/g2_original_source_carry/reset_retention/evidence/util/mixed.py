"""Symbolic ordinary originals crossing an unbounded mixed-reset excursion.

The originals are exact positive integers expressed with an enormous power
of two. Modular arithmetic verifies integrality; no 2-adic limit is used.
The input has a literal known convergent tail, giving its complete D exactly.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys


def need(c, msg):
    if not c:
        raise RuntimeError(msg)


def v(n, p):
    need(n != 0, 'nonzero valuation')
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length()-1
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def word(w):
    p, c = 1, 0
    for t, s in enumerate(w):
        if s == '1':
            p *= 3
            c = 3*c+2**t
    return p, c, 2**len(w)


def dlog16(target, r):
    """16 generates the units 1 modulo3, modulo3^r, by v3(16-1)=1."""
    mod = 3**r
    target %= mod
    need(target % 3 == 1, 'ternary logarithm guard')
    e, place = 0, 1
    for j in range(1, r):
        m = 3**(j+1)
        choices = [a for a in range(3) if pow(16, e+a*place, m) == target % m]
        need(len(choices) == 1, 'unique exact ternary lift')
        e += choices[0]*place
        place *= 3
    need(pow(16, e, mod) == target, 'full ternary guard')
    return e


def eval_mod(A, B, E, D, modulus):
    """(A*2^E+B)/D modulo modulus, with integrality compulsory."""
    z = (A*pow(2, E, D*modulus)+B) % (D*modulus)
    need(z % D == 0, 'exact symbolic integer division')
    return (z//D) % modulus


def state_step(state, i, j):
    a, b = state
    aa = a*F(3**j, 3**i)
    return aa, (3**j*b+j-aa*i)/2


U, V = '11101010000', '11000000101'
C, D = '0010', '0101'
MX, MY = '1110101001', '1100000011'
O = (F(5, 3), F(2, 3))
Ereset = (F(5), F(0))
mixed = (F(5, 9), F(5, 9))
s = Ereset
for i, j in zip(MX, MY):
    s = state_step(s, int(i), int(j))
need(s == mixed, 'native ternary mixed-reset bridge')
need(state_step(mixed, 1, 0) == (mixed[0]/3, mixed[1]/3),
     'unbounded actual mixed excursion')
control_endpoints = []
for multiplier, correction in ((3, -1), (5, 1)):
    a, b = Ereset
    for i, j in zip(MX, MY):
        i, j = int(i), int(j)
        aa = a*F(multiplier**j, multiplier**i)
        b = (multiplier**j*b+correction*j-aa*correction*i)/2
        a = aa
    control_endpoints.append(dict(multiplier=multiplier, correction=correction,
                                  a=str(a), b=str(b)))
need(control_endpoints[0]['a'] == '5/9' and control_endpoints[0]['b'] == '-5/9',
     'signed native bridge has the wrong reset intercept')
need(control_endpoints[1]['a'] == '1/5', 'quinary native bridge has the wrong slope')


def construct(L, buffers):
    wx = ('1'*20+C+U)*buffers+'1'*20+C+MX
    wy = ('1'*20+D+V)*buffers+'1'*20+D+MY
    t = len(wx)
    need(t == len(wy), 'fixed relative clocks')
    px, cx, den = word(wx)
    py, cy, _ = word(wy)
    oy = wy.count('1')
    # n = (A*2^E+B)/denom. Final input = 2^L(2^E-1)/3.
    A, B, denom = 2**(t+L), -2**(t+L)-3*cy, 3*py
    target = (1+3*cy*pow(2, -(t+L), 3**(oy+1))) % 3**(oy+1)
    exponent_class = dlog16(target, oy+1)
    # Keep n=0 mod3, hence h=2 mod3: the original n and m=2h-1
    # are both three-divisible. This is one additional ordinary guard.
    choices = []
    for j in range(3):
        power = 4*(exponent_class+j*3**oy)
        if power > 0 and eval_mod(A, B, power, denom, 3) == 0:
            choices.append(power)
    need(len(choices) == 1, 'prescribed three-divisible originals')
    power = choices[0]
    # Select a positive representative; the period preserves every guard.
    period = 4*3**(oy+1)
    while power < max(t+L+32, abs(B).bit_length()+32, denom.bit_length()+t+L+45):
        power += period
    need(power > abs(B).bit_length()+2, 'symbolic positivity')
    # For all 20 q=5 members and 19 proper dyadic truncations, original
    # shifted size is at least (n+1)/2^19. At every native clock s<=t+L+20,
    # C_s <= m+1+2^s-1. The selected exponent makes 2^s <= (m+1)/32.
    need(power >= denom.bit_length()+t+L+45, 'whole finite original completion allowance')
    need(F(2**20, 5**9)*F(33, 32)**9 < 1 and F(1, 2)*F(33, 32)**9 < 1,
         'all thirty-nine original ninth-power credits remain strict')
    need(power % 4 == 0, 'terminal u=(2^E-1)/15 is an odd integer')
    need(eval_mod(A, B, power, denom, 5) == 4, 'n=5h-1')

    # Complete simultaneous binary guard, checked on this exact same n,h.
    mod2 = 2**(t+L+4)
    nr = eval_mod(A, B, power, denom, 5*mod2)
    hr = ((nr+1)//5) % mod2
    xr, yr = (3*hr-1) % mod2, nr % mod2
    st = O
    for clock, (i, j) in enumerate(zip(wx, wy)):
        need(xr % 2 == int(i) and yr % 2 == int(j), 'both whole word guards')
        st = state_step(st, int(i), int(j))
        xr = (3*xr+1)//2 if xr & 1 else xr//2
        yr = (3*yr+1)//2 if yr & 1 else yr//2
        mod2 //= 2
        xr %= mod2
        yr %= mod2
    need(st == mixed, 'same original arrives at mixed reset')
    need(xr % 2**L == 2**L-1 and yr % 2**L == 0, 'mixed-run full guard')
    need((px*(3*F(A, 5*denom))+0) == F(9, 5)*2**L*den/3,
         'source endpoint leading coordinate')
    # Direct affine identity in both coordinates (Z=2^E).
    hA, hB = F(A, 5*denom), F(B+denom, 5*denom)
    source_end_A = px*3*hA/den
    source_end_B = (px*(3*hB-1)+cx)/den
    need(source_end_A == F(3, 5)*2**L and source_end_B == -F(3, 5)*2**L-1,
         'actual source endpoint = 9*2^L*(2^E-1)/15-1')
    input_end_A = py*F(A, denom)/den
    input_end_B = (py*F(B, denom)+cy)/den
    need(input_end_A == F(2**L, 3) and input_end_B == -F(2**L, 3),
         'actual input endpoint and known whole future')

    # Ternary valuations at all cuts are decided without expanding 2^E.
    # Keep enough precision and reject, rather than silently truncate, zero.
    precision = 64
    M3 = 3**precision
    y3 = eval_mod(A, B, power, denom, M3)
    y2 = eval_mod(A, B, power, denom, 2**(t+L+8))
    g = F(1)
    min_ratio = F(1)
    first_floor_failure = None
    vt = []
    suffix = wy+'0'*L+'1'
    initial_depth = 20
    need(v(y2+1, 2) == initial_depth, 'original input depth')
    for clock in range(t+L+1):
        dnow = v(y2+1, 2)
        three = (y3+1) % M3
        need(three != 0, 'enough full ternary precision')
        vnow = v(three, 3)
        vt.append(vnow)
        ratio = g**9*F(2)**(8*(initial_depth-dnow))*F(2, 3**9)**vnow
        # Shifted positive native steps give z_t >= g_t*z_0. Thus this
        # exact asymptotic ratio is a rigorous lower bound, not a float fit.
        min_ratio = min(min_ratio, ratio)
        if ratio < 1 and first_floor_failure is None:
            first_floor_failure = clock
        if clock == t+L:
            break
        bit = int(suffix[clock])
        need(y2 & 1 == bit, 'retained complete input guard')
        y2 = (3*y2+1)//2 if bit else y2//2
        y3 = ((3*y3+1) if bit else y3)*pow(2, -1, M3) % M3
        g *= F(3 if bit else 1, 2)
    # The tail after the mixed excursion is (2^E-1)/3, then 2^(E-1),
    # then literal halvings to the 1,2 cycle. Its full D is 3 there and
    # max(0,3-2L)=0 at the mixed entrance (L>=2).
    depth = 0
    Dstart = 0
    for clock in range(t-1, -1, -1):
        depth = depth+1 if wy[clock] == '1' else 0
        Dstart = max(3*depth, Dstart-2)
    need(Dstart == 60, 'whole input D, using exact terminal tail')
    bank = []
    # All cofactor-bank members for q=5: 1<=k<=20. Do not infer that the
    # exhibited k=1 depth spike is a joint obstruction to the whole bank.
    for k in range(1, 21):
        need(2**k < 5**9, 'originally paid finite bank')
        ma = 2**k*A
        mb = 2**k*(B+denom)-5*denom
        md = 5*denom
        mm = eval_mod(ma, mb, power, md, 2**(t+k+L+512))
        for _ in range(k):
            need(mm & 1, 'same member initial k odd steps')
            mm = (3*mm+1)//2
        state = (F(5, 3**k), F(5, 3**k)-1)
        defect = 0
        for j in wy:
            i = mm & 1
            state = state_step(state, i, int(j))
            defect += int(j)-i
            mm = (3*mm+1)//2 if i else mm//2
        dd = v(mm+1, 2)
        need(dd < L+500, 'source depth uses enough binary precision')
        need(state[0] == F(5, 3**k)*F(3)**defect,
             'whole original count and odd conductor')
        bank.append(dict(k=k, original='2^k*h-1', price_ratio=str(F(2**k, 5**9)),
                         source_clock=t+k, a=str(state[0]), b=str(state[1]),
                         count_defect=defect, depth_at_input_D0=dd))
    need(bank[0]['depth_at_input_D0'] == L, 'exhibited same-source spike')
    return dict(L=L, buffers=buffers, entrance_clock=t,
                exponent=str(power), exponent_bits=power.bit_length(),
                original_n=dict(A=str(A), B=str(B), denominator=str(denom), variable='2^exponent'),
                original_h='(n+1)/5', original_m='2h-1', original_source_clock=1,
                original_J_ratio='2/1953125', original_depth=20, input_full_D=60,
                entrance_input_D=0, entrance_source_depth=L,
                entrance_source_D_lower=3*L, input_word=wy, source_word_after_initial_1=wx,
                core_floor_through_clock=t+L, minimum_core_lower_ratio=str(min_ratio),
                first_core_lower_bound_failure=first_floor_failure,
                max_stripped_ternary_order=max(vt), literal_input_future='converges to 1,2',
                all_39_whole_completion_credit_through_native_clock=t+L+20,
                relative_completion_upper='33/32',
                entire_q5_cofactor_bank=bank)


def check_general_family_constants():
    """Exact finite constants in the proof that every L admits a buffer."""
    W = '1'*20+D+V
    H = '1'*20+D+MY
    p, c, q = word(W)
    growth = F(p, q)
    fixed = F(-c, p-q)
    need(growth > 1 and fixed.denominator % 3 != 0, 'growing buffer with ternary-unit denominator')
    need(fixed.numerator*pow(fixed.denominator, -1, 3) % 3 == 2,
         'n=0 mod3 gives v3(n-fixed)=0')
    output = {}
    for name, w in [('period', W), ('last', H)]:
        g, cc, odds = F(1), F(0), 0
        floor1, floor0, vals = [], [], []
        for tau in range(len(w)+1):
            shifted = g*fixed+cc+1
            need(shifted != 0, 'nonzero shifted rational cut')
            tern = v(shifted.numerator, 3)-v(shifted.denominator, 3)
            tail = (W+W)[tau:] if name == 'period' else H[tau:]+'0'
            depth = len(tail)-len(tail.lstrip('1'))
            ratio1 = growth**9*g**9*F(2)**(8*(20-depth))*F(2, 3**9)**tern
            floor1.append(ratio1)
            vals.append(tern)
            need(26+odds > tern, 'one full buffer stabilizes each ternary valuation')
            if name == 'period' and tau < len(w):
                need(odds != tern, 'first buffer valuation decided without cancellation')
                tt = min(odds, tern)
                ratio0 = g**9*F(2)**(8*(20-depth))*F(2, 3**9)**tt
                floor0.append(ratio0)
            if tau < len(w):
                bit = int(w[tau])
                cc = (3*cc+1)/2 if bit else cc/2
                g *= F(3 if bit else 1, 2)
                odds += bit
        need(min(floor1) >= 2**42, 'all later buffered original core floors, strict margin')
        if floor0:
            need(min(floor0) >= 1, 'first buffered original core floor')
        output[name] = dict(max_ternary_valuation=max(vals),
                            minimum_one_buffer_ratio=str(min(floor1)),
                            first_buffer_floor=not floor0 or min(floor0) >= 1)
    ph, ch, qh = word(H)
    mixed_fixed = (ph*fixed+ch)/qh
    need(mixed_fixed.denominator > 1, 'mixed fixed image cannot equal a negative power of two')
    need(mixed_fixed.denominator % 3 != 0, 'terminal ternary valuations finite')
    return dict(period_slope=str(growth), period_fixed_point=str(fixed),
                mixed_fixed_image=str(mixed_fixed), checks=output,
                universal_step='For fixed L, each v3(mixed_fixed+2^r), 0<=r<=L, is finite. '
                'Choose N with 26N+26 larger than their maximum, then increase N until all '
                'positive leading core-price ratios on these finitely many cuts are at least one.')


if __name__ == "__main__":
    rows = []
    for L in (4, 8, 16, 32, 64, 128):
        for buffers in range(L//3+5):
            row = construct(L, buffers)
            if row['first_core_lower_bound_failure'] is None:
                rows.append(row)
                print('L', L, 'buffers', buffers, 'clock', row['entrance_clock'],
                      'exponent bits', row['exponent_bits'], 'full D input', row['input_full_D'],
                      'cut D', 0, 'source >=', 3*L, 'core floor passed', flush=True)
                break
        else:
            raise RuntimeError('no buffered core-floor witness')
    general_constants = check_general_family_constants()
    Path(sys.argv[1]).write_text(json.dumps(dict(rows=rows, general_constants=general_constants,
        native_bridge_control_endpoints=control_endpoints,
        scope='Exact finite ordinary witnesses and a universal symbolic construction; no global S minimum.'), indent=1)+'\n')
