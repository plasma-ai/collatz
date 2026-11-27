"""Complete all-length paid join fixture and formal shifted-index control."""

from fractions import Fraction
import json
from pathlib import Path


def output_path(name):
    path = Path(__file__).resolve().parents[1] / "output"
    path.mkdir(exist_ok=True)
    return path / name



def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def trajectory(n):
    xs = []
    seen = {}
    while n not in seen:
        seen[n] = len(xs)
        xs.append(n)
        n = T(n)
    return xs, seen[n]


def depth(x):
    k = 0
    while (x + 1) % 2 == 0:
        k += 1
        x = (x - 1) // 2
    return k


def full_join_fixture(n):
    source, entry = trajectory(n)
    if not (source[entry:] in ([1, 2], [2, 1])):
        raise RuntimeError('Failed obligation: source[entry:] in ([1, 2], [2, 1])')
    envelopes = [0] * len(source)
    envelopes[-1] = 3 if source[-1] == 1 else 1
    for t in range(len(source) - 2, -1, -1):
        envelopes[t] = max(3 * depth(source[t]), envelopes[t + 1] - 2)
    union = {}
    rows = []
    for m in range(1, n):
        xs, cycle = trajectory(m)
        if not (xs[cycle:] == [1, 2] or xs[cycle:] == [2, 1]):
            raise RuntimeError('Failed obligation: xs[cycle:] == [1, 2] or xs[cycle:] == [2, 1]')
        for L, x in enumerate(xs):
            union.setdefault(x, []).append((m, L))
        hit = next(t for t, x in enumerate(source) if x in set(xs))
        rows.append(dict(m=m, first_input_hit=hit, output_hit=xs.index(source[hit]),
                         common_state=source[hit], cycle_start=cycle,
                         finite_trajectory=xs))
    first = next(t for t, x in enumerate(source) if x in union)
    winners = union[source[first]]
    if not (first == 59 and (15, 1) in winners):
        raise RuntimeError('Failed obligation: first == 59 and (15, 1) in winners')
    return dict(n=n, complete_initial_envelope=envelopes[0],
                first_paid_join=first, common_state=source[first], winners=winners,
                all_lengths_empty_input_clocks=[0, first - 1],
                input_floor_before_first_join=min(source[:first]),
                clock21=dict(state=source[21], depth=depth(source[21]),
                             complete_envelope=envelopes[21]),
                first_forward_descent=next(t for t, x in enumerate(source) if x < n),
                shallow_pd_before_first_join=[t for t in range(first)
                                             if envelopes[t] == 3 * depth(source[t])],
                rows=rows)


def shifted_control(levels=12):
    # Input: concatenate (110)^(100j) 0^j, j=1,2,... .
    # Output: one initial odd branch, then exactly the input tape.
    tape = "".join("110" * (100 * j) + "0" * j for j in range(1, levels + 1))
    p = [t for t, bit in enumerate(tape) if bit == "1"]
    q = [0] + [t + 1 for t in p]
    deltas = [q[k] - p[k] for k in range(len(p))]
    peak = deltas[0]
    drawdown = 0
    spikes = []
    for k, delta in enumerate(deltas):
        peak = max(peak, delta)
        drawdown = max(drawdown, peak - delta)
        if k and p[k] - p[k - 1] > 2:
            spikes.append(dict(k=k, input_gap=p[k] - p[k - 1], delta=delta,
                               drawdown=drawdown))
    if not (all(q[k + 1] - p[k] == 1 for k in range(len(p)))):
        raise RuntimeError('Failed obligation: all((q[k + 1] - p[k] == 1 for k in range(len(p))))')
    if not (deltas[0] == 0):
        raise RuntimeError('Failed obligation: deltas[0] == 0')
    # Literal failure: input label 5 has actual first two parities 10,
    # whereas the formal input asks for 11. The paid output 3 joins it
    # algebraically after its first odd branch, and fails literally one
    # clock later. This is a formal-word control only.
    if not (T(3) == 5 and T(5) == 8):
        raise RuntimeError('Failed obligation: T(3) == 5 and T(5) == 8')
    input_state = Fraction(5)
    for bit in tape[:2]:
        input_state = (3 * input_state + 1) / 2 if bit == "1" else input_state / 2
    if not (input_state == Fraction(25, 2)):
        raise RuntimeError('Failed obligation: input_state == Fraction(25, 2)')
    return dict(input_label=5, paid_output_label=3, formal_join_clocks=[0, 1],
                first_input_literal_failure=1, first_output_literal_failure=2,
                complete_input_depth_bound=2, complete_output_depth_bound=3,
                tested_levels=levels, ordinary_same_index_drawdown=drawdown,
                fixed_shift_q_k_plus_1_minus_p_k=1, spikes=spikes)


result = dict(complete_join=full_join_fixture(27), shifted_formal=shifted_control())
output_path("join_checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: {a: b for a, b in v.items() if a not in ("rows", "spikes")}
                  for k, v in result.items()}, indent=2))
