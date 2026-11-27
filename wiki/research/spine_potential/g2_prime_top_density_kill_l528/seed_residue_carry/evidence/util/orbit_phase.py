"""Complete-history phase controls and distinct-prefix occupancy checks."""
from fractions import Fraction as F
from math import comb, log2, isqrt
from .checks import require as need
from .words import prefix, stage as stage_word, valuation as v2

def carry_trace(tape,a=3,b=1):
    rows=prefix(tape,a,b)
    R=[r[2] for r in rows]; C=[r[3] for r in rows]
    E=[(R[i+1]-R[i])//2**i for i in range(len(tape))]
    O=[0]
    for bit in tape: O.append(O[-1]+bit)
    return R,C,E,O

def stage(j,family):
    D=j+8 if family.startswith('L4901') else 8+isqrt(j)
    head=(D+1)*(1 if family.endswith('k1') else 2) if family.startswith('L4901') else 4*D+10
    return stage_word(j,family),head,D,head+3*(D+1)

def depths(tape):
    """d_t = length of the run of ones starting at t (finite tape)."""
    n = len(tape)
    d = [0] * (n + 1)
    for t in range(n - 1, -1, -1):
        d[t] = d[t + 1] + 1 if tape[t] else 0
    return d[:n]

def pd_times(d, horizon_end, closed_tail=None):
    """pd on the finite tape: 3 d_{k+h} - 2h <= 3 d_k for all k+h < len.

    closed_tail: if given, the tape beyond is the cycle (10)^inf, with
    depths <= 1, so finite checking is exact once 2h >= 3.
    """
    n = len(d)
    res = []
    suf = [-10 ** 9] * (n + 1)
    for s in range(n - 1, -1, -1):
        suf[s] = max(3 * d[s] - 2 * s, suf[s + 1])
    for k in range(min(n, horizon_end)):
        if suf[k] + 2 * k <= 3 * d[k]:
            res.append(k)
    return res
def step(x, a=3, b=1):
    return x // 2 if x % 2 == 0 else (a * x + b) // 2

def history(n, a=3, b=1, cap=10000):
    xs, seen = ([], {})
    while n not in seen and len(xs) < cap:
        seen[n] = len(xs)
        xs.append(n)
        n = step(n, a, b)
    return (xs, seen.get(n))

def complete_anchors(xs, cycle_start, V=3):
    need(cycle_start is not None, 'complete positive history')
    cycle = xs[cycle_start:]
    ext = xs + cycle * 2
    ds = [v2(x + 1) for x in ext]
    return [k for k in range(len(xs)) if ds[k] <= V and all((3 * ds[j] - 2 * (j - k) <= 3 * ds[k] for j in range(k, len(ext))))]

def inverse_minimum(y, h, a=3, b=1):
    layer, visited, smallest = ({y}, {y}, y)
    curve = [y]
    for _ in range(h):
        new = set()
        for x in layer:
            new.add(2 * x)
            if (2 * x - b) % a == 0:
                z = (2 * x - b) // a
                if z > 0 and z % 2:
                    new.add(z)
        new -= visited
        visited |= new
        if new:
            smallest = min(smallest, min(new))
        curve.append(smallest)
        layer = new
    return curve

def actual_tests():
    result = []
    for n in (1, 3, 27, 703, 77671, 837799, 1410123943, (4 ** 8 - 1) // 3, 2 ** 30):
        xs, cyc = history(n)
        need(cyc is not None, 'each ternary control closes')
        full = xs + xs[cyc:] * (n.bit_length() + 2)
        R, C, E, O = carry_trace([x % 2 for x in full])
        need(all((r == n for r in R[n.bit_length():])), 'one fixed source')
        anchors = complete_anchors(xs, cyc)
        selected = [k for k in anchors if k < cyc]
        rows = []
        for k in selected:
            y = xs[k]
            inv = inverse_minimum(y, 12)
            need(all(((z + 1) * 3 ** h >= (y + 1) * 2 ** h for h, z in enumerate(inv))), 'inverse height lower bound')
            tail = min(xs[k:])
            rows.append(dict(t=k, state=y, depth=v2(y + 1), bitcount=y.bit_count(), future_minimum=tail, below_98_power=tail ** 50 < y ** 49, inverse_minimum_12=inv[-1]))
        changes = [(xs[j].bit_count() - xs[i].bit_count(), i, j) for i, j in zip(selected, selected[1:])]
        result.append(dict(source=n, preperiod=cyc, period=xs[cyc:], max_state=max(xs), anchors=len(selected), popcount_increase=next((z for z in changes if z[0] > 0), None), popcount_decrease=next((z for z in changes if z[0] < 0), None), original_residue_changes_after_stabilization=sum(E[n.bit_length():]), selected_anchor_rows=rows[:15] + rows[-3:]))
    controls = []
    for a, b, n, cap in ((3, -1, 5, 100), (3, -1, 17, 100), (5, 1, 7, 2000)):
        xs, cyc = history(n, a, b, cap)
        R, C, E, O = carry_trace([x % 2 for x in xs], a, b)
        need(all((r == n for r in R[n.bit_length():])), 'control source stabilizes')
        controls.append(dict(a=a, b=b, n=n, length=len(xs), cycle_start=cyc, cycle=None if cyc is None else xs[cyc:], terminal_bits=xs[-1].bit_length(), no_claim_of_infinite_divergence=cyc is None))
    return (result, controls)

def simple_drop_witnesses():
    rows = []
    for N in (4, 8, 16, 32):
        n = (4 ** N - 1) // 3
        xs, cyc = history(n)
        need(0 in complete_anchors(xs, cyc), 'shallow start globally pd')
        need(v2(n + 1) == 1 and min(xs) == 1, 'arbitrarily large complete pd drop')
        rows.append(dict(N=N, source=str(n), depth=1, hit_one=xs.index(1), min_future=1))
    return rows

def formal_tests():
    rows = []
    for family in ('L4901_k1', 'L4901_k2', 'L4902'):
        tape = []
        anchors = []
        ends = []
        for j in range(12):
            word, off, D, base = stage(j, family)
            anchors.append(len(tape) + off)
            tape.extend(word)
            ends.append(len(tape))
        R, C, E, O = carry_trace(tape)
        x = F(3)
        xs = [x]
        for v in tape:
            x = (3 * x + 1) / 2 if v else x / 2
            xs.append(x)
        need(all((k in pd_times(depths(tape), len(tape)) for k in anchors)), 'known infinite formal anchors pass finite prefix')
        vals = []
        for j, k in enumerate(anchors[:-1]):
            tail = min(xs[k:])
            y = xs[k]
            vals.append(dict(stage=j, t=k, state_log2=log2(y), future_min_log2=log2(tail), future_min_ratio=log2(tail) / log2(y), below_98_power=tail ** 50 < y ** 49, residue_bits=R[k].bit_length(), residue_popcount=R[k].bit_count(), new_original_bits_next_stage=sum(E[k:anchors[j + 1]])))
        rows.append(dict(family=family, scope='formal positive real trace', rows=vals))
    for label, ds in [('depth23_alternating', [2, 3] * 40), ('depth23_thue_morse', [2 + i.bit_count() % 2 for i in range(80)])]:
        tape = [v for d in ds for v in [1] * d + [0]]
        R, C, E, O = carry_trace(tape)
        starts = []
        t = 0
        for d in ds:
            starts.append(t)
            t += d + 1
        need(all((k in pd_times(depths(tape), len(tape)) for k in starts)), 'depth two/three heads pd in prefix')
        rows.append(dict(family=label, scope='formal tape, not fixed integer', length=len(tape), last_residue_bits=R[-1].bit_length(), original_new_bits=sum(E)))
    return rows

def drop_charge_counts():
    tests = []
    for n in (27, 703, 77671, 837799, 1410123943):
        xs, cyc = history(n)
        for m in range(4, max(xs).bit_length()):
            k = m + 1
            low = 1 << max(0, m - 2)
            starts = [t for t, x in enumerate(xs) if 1 << m <= x < 1 << m + 1 and t + k < len(xs)]
            drops = []
            survivors = []
            for t in starts:
                dest = next((t + s for s in range(1, k + 1) if xs[t + s] < low), None)
                if dest is None:
                    survivors.append(t)
                else:
                    drops.append((t, dest))
            need(len(drops) <= k * len({u for u in xs if u < low}), 'charged low-state count')
            factor = F(3 * low + 1, 3 * low) ** k
            q = next((o for o in range(k + 1) if F(3 ** o, 2 ** k) * factor * 2 ** (m + 1) >= low))
            bound = sum((comb(k, o) for o in range(q, k + 1)))
            need(len(survivors) <= bound, 'full-word nondrop count')
            need(len({sum((xs[t + i] % 2 << i for i in range(k))) for t in survivors}) == len(survivors), 'parity word injects shell')
            tests.append(dict(source=n, m=m, starts=len(starts), drop=len(drops), survivors=len(survivors), word_bound=bound))
    return tests

def phase_and_basin_tests():
    need(5 ** 50 < 2 ** 69 * 3 ** 30, 'exact entropy comparison h(3/5)<49/50')
    reachable = {}
    for n in range(1, 28):
        xs, cyc = history(n)
        need(cyc is not None, 'complete smaller-source basin test')
        for x in xs:
            reachable.setdefault(x, n)
    xs, cyc = history(27)
    anchors = complete_anchors(xs, cyc)
    basin = [dict(t=t, state=xs[t], minimum_ancestor=reachable[xs[t]]) for t in anchors]
    need(all((reachable[xs[t]] == 27 for t in anchors if xs[t] > 80)), 'no arbitrary-depth ancestor below 27 at high anchors')
    phases = []
    for k in (1, 2, 4, 8, 16):
        q, p = (8 ** k, 9 ** k)
        B = 5 * (p - q)
        r = q - 5
        y0 = p - 5
        need((p * r + B) // q == y0, 'formal endpoint phase')
        need(-B * pow(p, -1, q) % q == r, 'formal least seed')
        phases.append(dict(blocks=k, least_positive_seed=r, endpoint_phase=y0, real_shadow_error=5))
    checks = 0
    for n in (1, 3, 27, 703, 77671):
        xs, cyc = history(n)
        A = 1
        B = 0
        for L, x in enumerate(xs[:-1]):
            v = x % 2
            A *= 3 ** v
            B = 3 ** v * B + v * 2 ** L
            q = 2 ** (L + 1)
            if q > n:
                r = -B * pow(A, -1, q) % q
                need(r == n and (A * r + B) // q == xs[L + 1], 'phase equals actual state after source stabilization')
                checks += 1
    return dict(source27_basin=basin, formal_110_phase=phases, fixed_source_phase_checks=checks)

def run():
    actual,controls=actual_tests()
    charges=drop_charge_counts()
    formal=formal_tests()
    return dict(actual=actual,controls=controls,complete_drop_family=simple_drop_witnesses(),
                formal=formal,drop_charging=charges,phase_and_basin=phase_and_basin_tests())
