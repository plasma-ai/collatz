"""Exact scaled-pair and terminal-switch evidence, with compressed exponents.

Called by evidence/main.py; --pair-terminal-only selects just this module.
No integer with the enormous B0 bits is constructed. Modular certificates
and affine identities check that family; modest local B values test the
post-entry recurrence only and are not claimed to be original K inputs.
"""

from fractions import Fraction as F

from .guard_returns import affine, load, rank, replay, step, v2


def parity(value):
    value = F(value)
    if value.denominator % 2 == 0:
        raise ValueError('not a two-adic integer')
    return value.numerator % 2


def pair_step(a, b, beta):
    b = F(b)
    if not beta:
        return (a+1, (3*b+1)/2, 1) if parity(b) else (a, b/2, 0)
    if parity(b):
        return a-1, (b-F(3)**(a-1))/2, 0
    return a, (3*b+1-F(3)**a)/2, 1


def to_one(value, cap=20000):
    values = [value]
    for _ in range(cap):
        if value == 1:
            return values
        value = step(value)
        values.append(value)
    raise RuntimeError('unresolved orbit at the declared finite cap')


def affine_prefix(slope, offset, word, check):
    """The variable is divisible by more powers of two than this prefix uses."""
    for letter in word:
        check(parity(slope) == 0 and parity(offset) == int(letter == 'O'),
              'symbolic prefix has the native parity at every step')
        slope /= 2
        offset /= 2
        if letter == 'O':
            slope *= 3
            offset = 3*offset+F(1, 2)
    return slope, offset


def run(check):
    data = load('pair_terminal.json')
    for a in range(-3, 4):
        for s in range(1, 20):
            for p in range(1, 20):
                b = F(s)-F(3)**a*p
                aa, bb, bit = pair_step(a, b, p % 2)
                check(bit == s % 2 and F(step(s)) == F(3)**aa*step(p)+bb,
                      'scaled-pair table agrees with literal integer orbits')
    old = load('burst_switch.json')
    r4 = old['r4_normalized']
    source = r4['n']
    for _ in range(r4['post_gap']['source_clock']):
        source = step(source)
    companion = step(r4['odd_part'])
    check(source == r4['post_gap']['source'] and
          companion == r4['post_gap']['companion'] and source-27*companion == -10 and
          rank(r4['odd_part']) == r4['companion_rank'] < r4['R'],
          'r4 normalization enters the same pair table at the stated actual clocks')
    terminal = old['complement_merger']
    a, b = 1, F(2)
    sw = ''
    first_identity = None
    for t, letter in enumerate(terminal['companion_tail'], 1):
        a, b, bit = pair_step(a, b, int(letter == 'O'))
        sw += 'O' if bit else 'E'
        if (a, b) == (0, 0) and first_identity is None:
            first_identity = t
    check(sw == terminal['source_tail'] and first_identity == 147,
          'retained long terminal is exactly the same automaton path')
    a, b = 4, F(-19)
    for e in range(10):
        aa, bb, _ = pair_step(a, b, 1)
        check(2*bb+F(3)**aa == (b if parity(b) else 3*b+1),
              'every tested carry-43 gap uses the exact successor carry')
        a, b, _ = pair_step(a, b, 0)

    isolated = data['isolated_equal_time']
    s, p, a, b = 3*isolated['q']-1, isolated['q']-1, 1, F(2)
    for _ in range(isolated['time']):
        check(s != p, 'isolated equality is the first equal-time meeting')
        a, b, _ = pair_step(a, b, p % 2)
        s, p = step(s), step(p)
    check(s == p == isolated['value'] and
          (a, b) == (isolated['a'], isolated['b']) != (0, 0),
          'integer equality need not be an affine identity state')

    row = data['carry43_literal']
    ns, ps = to_one(row['n']), to_one(row['p'])
    check(len(ns)-1 == row['source_sigma'] and len(ps)-1 == row['companion_sigma'],
          'carry-43 hitting times replay exactly')
    check(rank(row['n']) == row['R'] and rank(row['p']) == row['p_rank'] < row['R'],
          'carry-43 original-rank eligibility')
    pay = row['first_rank_drop']
    check(all(rank(x) >= row['R'] for x in ns[:pay]) and rank(ns[pay]) < row['R'],
          'carry-43 first payment is exact')
    t, u, value = row['meeting']
    check(ns[t] == ps[u] == value and t > pay,
          'opposite scaled phases allow a later unequal-time merger')
    check([len(ns)-1-46, len(ps)-1-5] == row['scaled_hitting_times'] and
          (row['scaled_hitting_times'][0]-row['scaled_hitting_times'][1]) % 2 == 1,
          'the phase obstruction is scoped to equal-time meetings')

    row = data['centered_ratio_merger']
    ns, ps = to_one(row['n']), to_one(row['m'])
    r = rank(row['n'])
    check((row['m']+1)*row['w'] == (row['n']+1)*row['u'] and rank(row['m']) < r,
          'non-power ratio companion is eligible')
    check(ns[row['source_clock']] == ps[row['companion_clock']] == row['value'] and
          all(rank(x) >= r for x in ns[:row['first_rank_drop']]) and
          rank(ns[row['first_rank_drop']]) < r,
          'non-power ratio has a literal merger before source rank payment')

    row = data['centered_packet_loss']
    ns, ps = to_one(row['n']), to_one(row['m'])
    h, u, w = row['H'], row['u'], row['w']
    check(row['n'] == 8**h*row['K']-5 and
          w*(row['m']+5) == u*(row['n']+5) and rank(row['m']) < rank(row['n']),
          'centered packet loss keeps its original eligible companion')
    d = row['lag_blocks']
    check(u*9**d >= w*8**d and u*9**(d-1) < w*8**(d-1),
          'minimal domination lag for the centered packet')
    check(all(ps[3*(j+d)] >= ns[3*j] for j in range(h-d+1)),
          'centered packet domination holds on its stated clock interval')
    check(len(ps)-1 == row['companion_sigma'] and max(ps) == row['companion_peak'] and
          ps.index(max(ps)) == row['companion_peak_clock'],
          'complete centered-companion orbit and peak')
    check(ns[row['source_clock']] == row['source_value'] > max(ps) and
          all(rank(x) >= rank(row['n']) for x in ns[:row['first_rank_drop']]) and
          rank(ns[row['first_rank_drop']]) < rank(row['n']),
          'pointwise domination fails after the packet before payment at every companion clock')

    family = data['compressed_family']
    b0, period = family['B0'], family['period']
    check(b0 % 6 == 0 and b0 > 72 and period == 10*3**32,
          'compressed exponent range and period')
    check(pow(2, b0+19, 3**33) == (117065+2*3**32) % 3**33 and b0 % 10 == 8,
          'compressed original is integral and retains its ternary and eleven guards')
    check(pow(2, period, 3**33) == pow(2, period, 11) == 1,
          'period preserves both native integer congruences')
    check((pow(2, b0+19, 11)-117065)*pow(3**32, -1, 11) % 11 == 9 and
          -117065*pow(3**32, -1, 32) % 32 == 23,
          'K equals 119 modulo 1056')
    for j in range(16):
        aa = 2*(b0+period*j)//3+3
        check((aa % 64 == 35) == (j == family['terminal_j_residue']),
              'complete merger residue partition of the compressed family')
    check((2*period*family['terminal_j_modulus']//3) % 64 == 0,
          'the merger subprogression preserves the full native parity guard')
    check(affine_prefix(F(2**55, 3**32), F(-117065*2**36, 3**32)-5,
                        family['source_prefix'], check) == (81, -19),
          'literal original source prefix arrives at the carry-43 input')
    check(affine_prefix(F(2**14, 729), F(-4729, 729),
                        family['companion_prefix'], check) == (1, 0),
          'literal original companion prefix arrives at the pure power of two')
    c = F(2**55, 3**32)
    check(c < F(81, 4) and F(9, 2)*F(9, 8)**14 > c and
          F(81, 64)*F(9, 8)**24 > c and 3**23 > 2**36 and 3**25 > 2**39,
          'all strict coefficients consumed by the nonpayment proof')
    for b in data['local_B_panel']:
        x, aa = 2**b, 2*b//3+3
        values = replay(81*x-19, 'OEE'+'OEO'*(b//3-1), check)
        check(values[-1] == 3**aa-7 and all(rank(y) > c*x-4 for y in values),
              'finite local negative-offset replay and rank lower bound')
        m = 2*3**(aa-1)-1
        z, companion = values[-1]//4, step(step(m))
        check(rank(m) == 2**aa < x and companion == 2*z+3 and companion % 2 == z % 2 == 1,
              'new ternary companion is strictly eligible and restores an odd checkpoint')
        h, g = v2(step(z)), v2(step(companion))
        zz, xx = step(z)//2**h, step(companion)//2**g
        check(g == v2(aa+1) and
              ((g == 2 and h >= 2 and xx == 2**(h-1)*zz+1) or
               (g >= 3 and h == 1 and 2**(g-2)*xx == zz+1)),
              'both successor branches retain the actual even gaps')
    ws, wp = family['terminal_source_word'], family['terminal_companion_word']
    ds, bs = affine(ws)
    dp, bp = affine(wp)
    check(ds == F(2, 3)*dp and bs == F(11, 3)*dp+bp,
          'terminal words are an affine identity for m=(2S+11)/3')
    for aa in data['terminal_A_panel']:
        ss, mm = 3**aa-7, 2*3**(aa-1)-1
        ns, ms = replay(ss, ws, check), replay(mm, wp, check)
        check(ns[-1] == ms[-1] == (3**(aa+2)+13)//128 and ns[-1] % 2 == 1,
              'short terminal words and final odd guard replay')
        expected = {(3**(aa-1)-1)//2, (3**(aa+1)+47)//64}
        check({rank(y) for y in ns} == expected,
              'source ranks throughout the seven-letter terminal match the proof')
    for mult, add, start in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        cycle, value = [], start
        while value not in cycle and len(cycle) < 100:
            cycle.append(value)
            value = step(value, mult, add)
        check(value == start and 1 not in cycle and
              all(step(y, mult, add) in cycle for y in cycle),
              'whole native nonterminal cycle keeps its component indicator')
        check(all(step(y, mult, add) % 2 == 0 for y in range(3, 64, 4)),
              'native controls fail the source OO entry guard')
