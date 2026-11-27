"""Recompute the universal powered-path minimum certificate exactly."""

from __future__ import annotations

import importlib.util
import json
from collections import defaultdict, deque
from fractions import Fraction as F
from pathlib import Path
from types import ModuleType

from tools import Checker, evidence_parser

GRAPH = (
    Path(__file__).resolve().parents[2]
    / 'L2930_paired_phase_state_descent/evidence/graph.py'
)


CHECK = None


def require(condition: bool, explanation: str) -> None:
    """Record and enforce one exact inequality or identity."""
    if CHECK is not None:
        CHECK.check(explanation, bool(condition))
    if not condition:
        raise ValueError(explanation)


def load_graph() -> ModuleType:
    """Load the declared graph generator by its corpus path."""
    spec = importlib.util.spec_from_file_location('paired_graph', GRAPH)
    require(spec is not None and spec.loader is not None, 'missing graph module')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def floor_grid(value: F, grid: int) -> F:
    """Round a rational lower bound down to the declared grid."""
    scaled = value * grid
    return F(scaled.numerator // scaled.denominator, grid)


def valuation(value: int) -> int:
    """Return the exact two-valuation of a nonzero integer."""
    require(value != 0, 'zero has no finite two-valuation')
    return (abs(value) & -abs(value)).bit_length() - 1


def small_descent() -> dict:
    """Check every required small ordinary start by actual iteration."""
    longest = 0
    longest_start = None
    for start in range(3, 1802, 2):
        x = start
        for steps in range(1, 100001):
            z = 3 * x + 1
            x = z // 2 ** valuation(z)
            if x < start:
                if steps > longest:
                    longest, longest_start = steps, start
                break
        else:
            raise ValueError(f'no finite descent found for {start}')
    require(longest == 51 and longest_start == 703, 'small descent receipt changed')
    return {
        'starts': 900,
        'largest_start': 1801,
        'most_odd_steps': longest,
        'longest_start': longest_start,
    }


def native_controls() -> list[dict]:
    """Reconstruct the seven controls in their native maps."""
    receipts = []
    for multiplier, forcing, initial in (
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    ):
        values, word, seen = [], [], set()
        x = initial
        for _ in range(1000):
            require(x not in seen, 'native cycle repeated before its initial value')
            seen.add(x)
            values.append(x)
            y = multiplier * x + forcing
            e = valuation(y)
            require(e >= 1, 'native control is not an odd-branch step')
            x = y // 2**e
            word.append(e)
            if x == initial:
                break
        else:
            raise ValueError('native control did not close')
        require(all(v % 2 for v in values), 'native control has an even odd-state')
        receipts.append(
            {
                'multiplier': multiplier,
                'forcing': forcing,
                'values': values,
                'exponents': word,
            }
        )
    return receipts


def certificate() -> dict:
    """Rebuild the graph and perform every universal lower-bound update."""
    graph = load_graph()
    states, edges = graph.build()
    require(
        len(states) == 182 and len(edges) == 681, 'graph is not the declared component'
    )
    zero_out = defaultdict(list)
    zero_indegree = dict.fromkeys(states, 0)
    zero_depth = dict.fromkeys(states, 0)
    for u, v, s, _word in edges:
        if s == 0:
            zero_out[u].append(v)
            zero_indegree[v] += 1
    queue = deque(u for u in states if zero_indegree[u] == 0)
    seen = 0
    while queue:
        u = queue.popleft()
        seen += 1
        for v in zero_out[u]:
            zero_depth[v] = max(zero_depth[v], zero_depth[u] + 1)
            zero_indegree[v] -= 1
            if zero_indegree[v] == 0:
                queue.append(v)
    require(seen == len(states), 'zero-label subgraph has a cycle')
    require(max(zero_depth.values()) == 8, 'zero-label path bound differs')
    incoming, outgoing = defaultdict(list), defaultdict(list)
    prefixes = 0
    for u, v, s, word in edges:
        h, j, b = u
        hh, jj, bb = v
        p = 29 * F(2) ** h * F(3) ** j
        pp = 29 * F(2) ** hh * F(3) ** jj
        require(2 * p + b > 0 and 2 * pp + bb > 0, 'nonpositive boundary guard')
        require(all(e >= 1 for e in word), 'nonpositive output exponent')
        require(
            len(word) == s + 2 + jj - j and sum(word) == s + 4 + h - hh,
            'phase counters fail to match',
        )
        gain = F(3 ** (s + 2), 2 ** (s + 4))
        offset = F((0, 1, 5)[s], 2 ** (s + 4))
        alpha, beta = p, F(b)
        cut = F(1)
        for e in (None, *word):
            if e is not None:
                alpha, beta = 3 * alpha / 2**e, (3 * beta + 1) / 2**e
            require(alpha > 0, 'nonpositive target prefix slope')
            cut = max(cut, min(F(18), F(18) + (1 - beta) / 100) / alpha)
            prefixes += 1
        require(
            alpha == pp * gain and beta == pp * offset + bb,
            'literal affine edge identity failed',
        )
        incoming[v].append((u, gain, cut))
        outgoing[u].append((v, gain, cut, offset / 100))
    require(all(incoming[u] and outgoing[u] for u in states), 'isolated graph state')
    lower = {u: F(1) for u in states}
    stamps = []
    for iteration in range(1, 95):
        updated = {}
        for v in states:
            inc = min(gain * max(lower[u], cut) for u, gain, cut in incoming[v])
            out = min(
                max(cut, (lower[z] - offset) / gain)
                for z, gain, cut, offset in outgoing[v]
            )
            updated[v] = floor_grid(max(lower[v], inc, out), 4096)
            require(updated[v] >= lower[v], 'rounded lower bound went backwards')
        lower = updated
        stamps.append(
            {
                'iteration': iteration,
                'minimum': str(min(lower.values())),
                'at_one': sum(value == 1 for value in lower.values()),
            }
        )
    require(stamps[-2]['minimum'] == '1', 'certificate became strict at another round')
    require(min(lower.values()) == F(4151, 4096), 'incorrect final minimum lower bound')
    require(all(value > 1 for value in lower.values()), 'some state permits a minimum')
    return {
        'states': len(states),
        'edges': len(edges),
        'maximum_zero_run': max(zero_depth.values()),
        'prefixes': prefixes,
        'threshold': 100,
        'grid': 4096,
        'rounds': 94,
        'minimum_lower_bound': str(min(lower.values())),
        'trace': stamps,
        'final_bounds': [[u, str(lower[u])] for u in states],
    }


def main() -> int:
    """Run all exact evidence legs and propagate failures."""
    global CHECK
    evidence_parser(__doc__, quick=False).parse_args()
    CHECK = Checker(quiet=True)
    cert = certificate()
    descent = small_descent()
    controls = native_controls()
    print(
        json.dumps(
            {
                'certificate': {
                    k: v for k, v in cert.items() if k not in ('trace', 'final_bounds')
                },
                'small_descent': descent,
                'native_controls': len(controls),
            },
            indent=2,
        )
    )

    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
