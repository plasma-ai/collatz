"""Exact future-guard test with full ordinary source costs.

The imported pole construction and cover are retained with the pole-excursion
evidence owner; all paths resolve within the corpus. No finite trajectory asserts an infinite realizer.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import sys

sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('pole_inputs', HERE.parents[3]/'pole_excursions/evidence/main.py')
pole = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pole)
from projective_windows import need, step, depth


def ceil_log2(x):
    n = x.numerator.bit_length()-x.denominator.bit_length()
    if F(2)**n < x:
        n += 1
    return n


def at(n, times):
    targets = set(times)
    answer, p = {}, F(1)
    for t in range(max(times)+1):
        if t in targets:
            answer[t] = (n, p)
        p *= F(3 if n % 2 else 1, 2)
        n = step(n)
    return answer


def inverse_length_floor(cost):
    # Every literal inverse word of length h has multiplier <=(3/2)^h.
    h, bound = 0, F(1)
    while bound < cost:
        h, bound = h+1, bound*F(3, 2)
    return h


def one_variant(r, loop, guard, config):
    u, z = loop['input'], loop['output']
    L, ramp, q = len(u), loop['ramp'], 6*r+1
    bits = '1'*ramp+u+'1'*guard+'0'
    n = pole.residue(bits)+(1 << len(bits))*config["binary_lift"]
    m = (17*n-15)//32
    need(32*m == 17*n-15 and 0 < m < n, 'ordinary original pole pair')
    endpoint = ramp+L+guard+config["post_guard_search"]
    profiles, values = pole.paired_envelopes(n, m, endpoint)
    need(profiles[ramp][0:3:2] == (15, 5), 'entrance lost global pd depth five')
    pole.literal_pair(n, m, '1'*ramp+u, '1'*ramp+z, paid=True)
    eligible = [(j-ramp, row[1], row[2]) for j, row in enumerate(profiles)
                if ramp <= j <= ramp+L and row[2] <= 5 and row[0] == 3*row[2]]
    need(eligible, 'no eligible original entrance')
    if guard != 5:
        c = 3*guard-2*L+5
        need(c in (3, 4, 5), 'chosen guard arithmetic')
        need(all(t <= 2 and ey >= 18*r-3 for t, ey, _ in eligible),
             'complete guard selection obstruction failed')
        need(profiles[ramp+q][0] > 12 and profiles[ramp+q][1] >= 12*r-15,
             'old shifted cut survived the future guard')
    shifted = ramp+q
    ret = ramp+L
    xx = at(n, [shifted, shifted+1, ret])
    yy = at(m, [shifted, shifted+1, ret])
    x, px = xx[shifted]
    y, py = yy[shifted]
    xL, _ = xx[ret]
    yL, _ = yy[ret]
    d, A = 2*r-1, F(17, 32)
    need(py/px == 3**d, 'original count difference')
    need(F(y+1)-A*3**d*(x+1) == F(3**(d+1), 2), 'post-burst pole gap')
    need(F(yL+1) == A*(xL+1), 'return pole gap')
    need(x % 2 == 1 and y % 2 == 0, 'first post-burst branches')
    need(y+1 >= 1 << (L-q), 'return lies inside every paid window horizon')
    amin = F(y+1, x+1)
    C = amin*px/py
    need(A < C < F(9, 10), 'original capped source payment')
    need(m+1 <= F(y+1)/py <= F(9, 10)*(x+1)/px, 'finite source sublevel')
    # Uniform over ALL positive resets with nonpositive initial gap.
    D = F(3**(d+1), 2)
    lam = F(xL+1, 3**d*(x+1))
    lower = 1/(lam*(3*D+1))
    cstar = A+(D+F(1, 3))/(3**d*(x+1))
    czero = A+(D+1)/(3**d*(x+1))
    need(C < cstar < F(9, 10), 'three-gap minimizing source cap')
    ratios = []
    for c in (C, cstar, czero, (C+F(9, 10))/2, F(9, 10), F(2), F(100)):
        a = c*3**d
        g0 = F(y+1)-a*(x+1)
        g1 = F(yy[shifted+1][0]+1)-(a/3)*(xx[shifted+1][0]+1)
        gL = F(yL+1)-c*(xL+1)
        need(g0 <= 0 and gL < 0 and g1 == (g0+1)/2,
             'post-burst exact gap recurrence')
        ratio = max(abs(g0), abs(g1))/abs(gL)
        need(ratio >= lower, 'all-slope monotonic comparison')
        need((ratio == lower) == (c == cstar), 'sharp three-gap comparison')
        nonzero = [abs(v) for v in (g0, g1, gL) if v]
        full_ratio = max(nonzero)/min(nonzero)
        need(full_ratio >= lower, 'nonzero ratio in its actual coordinates')
        if c == cstar:
            need(full_ratio == lower, 'actual three-gap extremum')
        if c == czero:
            need(g1 == 0, 'second isolated-zero case')
        ratios.append({'C': str(c), 'gap_ratio_local_return': str(ratio)})
    # Before enumerating an inverse bank, test its absolute multiplier ceiling.
    cost = amin*px/F(9, 10)
    least_length = inverse_length_floor(cost)
    need(least_length > 32, 'length-32 inverse bank unexpectedly sufficient')
    # The already-paid original word is an actual longer inverse certificate.
    original_word = pole.word(m, shifted)
    need(original_word.count('1') == ('1'*ramp+z[:q]).count('1'),
         'original output count')
    need(pole.word(m, shifted) == '1'*ramp+z[:q], 'original inverse word literal')
    need(F(3**original_word.count('1'), 2**shifted) == py,
         'original inverse multiplier')
    recovery = ramp+L+guard-5
    recovery_profile = profiles[recovery]
    recovery_x, recovery_y = values[recovery]
    need(depth(recovery_x) == 5 and depth(recovery_y) == 0,
         'post-guard pole cut depths')
    later = [(j-ramp, row[1], row[2]) for j, row in enumerate(profiles)
             if ramp+L < j and row[2] <= 5 and row[0] == 3*row[2]]
    # First test of the repair: scan certified full-depth windows while
    # charging the SAME original source, beyond the preset terminal guard.
    dcount, selected, rejected = 0, None, []
    for t, (xt, yt) in enumerate(values):
        if t >= shifted:
            ex, ey, dx, _ = profiles[t]
            if dx <= 5 and ex == 3*dx:
                ratio = F(yt+1, xt+1)*F(3)**(-dcount)
                if ey <= 15 and ratio <= F(9, 10):
                    selected = dict(offset=t-ramp, input_depth=dx,
                                    full_output_D=ey, normalized_cost=str(ratio),
                                    input_bits=xt.bit_length(), output_bits=yt.bit_length())
                    break
                if len(rejected) < 8:
                    rejected.append(dict(offset=t-ramp, D_y=ey,
                                         normalized_cost=str(ratio)))
        dcount += yt % 2-xt % 2
    need(selected is not None, 'future-sensitive first test found no paid window')
    need(selected['input_bits'] > 20 and selected['output_bits'] > 20,
         'selected test reached the terminal small orbit')
    row = dict(r=r, L=L, ramp=ramp, guard=guard,
               source=str(n), companion=str(m), source_bits=n.bit_length(),
               shifted_offset=q, shifted_input_bits=x.bit_length(),
               shifted_output_bits=y.bit_length(),
               entrance_profile=profiles[ramp], shifted_profile=profiles[shifted],
               eligible_closed_excursion_cuts=eligible,
               minimum_closed_excursion_Dy=min(v[1] for v in eligible),
               shifted_slope=str(amin), shifted_normalized_C=str(C),
               shifted_reset_ratio_lower=str(lower),
               shifted_reset_ratio_lower_log2_ceiling=ceil_log2(lower),
               inverse_required_multiplier=str(cost), inverse_length_floor=least_length,
               original_inverse_length=shifted, original_inverse_word=original_word,
               source_cap='9/10', reset_checks=ratios,
               recovery_offset=recovery-ramp, recovery_profile=recovery_profile,
               best_later_cut=min(later, key=lambda v:v[1]) if later else None,
               future_sensitive_selection=selected,
               first_rejected_cuts=rejected,
               finite_search_end=endpoint-ramp)
    print(json.dumps({k: row[k] for k in ('r','L','guard','source_bits',
          'shifted_profile','minimum_closed_excursion_Dy',
          'shifted_reset_ratio_lower_log2_ceiling','inverse_length_floor',
          'recovery_profile','future_sensitive_selection')}), flush=True)
    return row


def main(config, output):
    need(8*27**13 < 32**13, 'full ordinary future cutoff')
    need(125 > 32, 'quinary growth does not pay the ternary cutoff')
    cover = {row['residue']: row for row in json.loads(
        (pole.HERE/'assets/carry_cover.json').read_text())}
    results = []
    for r in config["pole_parameters"]:
        loop = pole.closed_loop(r, cover)
        if r == 2:
            for multiplier, offset in ((3, -1), (5, 1)):
                state = pole.P
                for e, f in zip(loop['input'], loop['output']):
                    state = pole.transition(state, int(e), int(f), multiplier, offset)
                need(state != pole.P, 'unchanged closed pole identity survived cousin control')
        for guard in (5, 2*len(loop['input'])//3):
            results.append(one_variant(r, loop, guard, config))
    baseline, changed = results[::2], results[1::2]
    need([v['shifted_profile'][1] for v in baseline] == [0]*7,
         'baseline full output envelopes')
    need([v['minimum_closed_excursion_Dy'] for v in changed] ==
         [33, 105, 231, 969, 1797, 4857, 7737], 'exact changed-guard minima')
    need([v['shifted_profile'][1] for v in changed] ==
         [11, 57, 141, 634, 1185, 3226, 5146], 'exact changed shifted envelopes')
    need([v['future_sensitive_selection']['offset'] for v in changed] ==
         [185, 136, 266, 923, 1736, 4572, 7123], 'exact selected offsets')
    need([v['future_sensitive_selection']['full_output_D'] for v in changed] ==
         [0, 6, 4, 4, 9, 15, 3], 'exact selected output envelopes')
    need([v['inverse_length_floor'] for v in baseline] ==
         [49, 47, 98, 362, 727, 1880, 2865], 'exact inverse length lower bounds')
    (output/'pole_guard_budget.json').write_text(json.dumps(dict(
        results=results,
        controls='The unchanged r=2 closed pole identity fails for both 3x-1 and 5x+1; the quinary growth factor 125/32 exceeds one.',
        scope='Fourteen ordinary finite pairs; all full envelopes use a proved finite future cutoff. The input source varies across pairs. No cofinal supplier or infinite ordinary realizer.'),
        indent=2)+'\n')
