"""Exact classification of the observed rows and shared-source carry controls."""

from collections import defaultdict
from fractions import Fraction
from .recurrence_scope import orbit, require
from .recurrence_fixture import prefix
from .recurrence_zero_tail import carry_pair


def run(search):
    lam = Fraction(3**53, 2**84)
    groups = []
    checked_edges = 0
    for report in search['reports']:
        by_source = defaultdict(list)
        for e in report['events']:
            require(
                Fraction(e['initial_label']) * 2 ** e['j'] == lam,
                ('different relative label', report['n'], e),
            )
            by_source[e['m']].append(e)
        for m, events in by_source.items():
            events.sort(key=lambda e: (e['t'], e['s']))
            require(len({e['initial_label'] for e in events}) == 1, 'changing label')
            require(len({e['s'] for e in events}) == 1, 'output clock advanced')
            for left, right in zip(events, events[1:]):
                r, k = (right['t'] - left['t'], right['s'] - left['s'])
                px, py = (prefix(left['x'], r), prefix(left['y'], k))
                ax, ex = (Fraction(3 ** px['O'], 2**r), Fraction(px['C'], 2**r))
                ay, ey = (Fraction(3 ** py['O'], 2**k), Fraction(py['C'], 2**k))
                a, b = (Fraction(left['a']), Fraction(left['b']))
                ap, bp = (Fraction(right['a']), Fraction(right['b']))
                require(
                    ay * a == ap * ax and ay * b + ey == ap * ex + bp,
                    ('edge not exactly propagated', left, right),
                )
                checked_edges += 1
            tail, complete = orbit(events[0]['y'])
            require(complete, 'unfinished endpoint future')
            future_max = max(tail[1:])
            require(future_max < events[0]['y'], 'endpoint not last peak')
            groups.append(
                dict(
                    n=report['n'],
                    m=m,
                    count=len(events),
                    value=events[0]['y'],
                    future_max=future_max,
                    input_span=[events[0]['t'], events[-1]['t']],
                    fixed_output_clock=events[0]['s'],
                    label=events[0]['initial_label'],
                )
            )
    controls = []
    for n in (270271, 270271 + 2**146 * 255):
        for q, c in ((3, 1), (3, -1), (5, 1)):
            length = n.bit_length() + 32
            rows = carry_pair(n, 5, length, q, c)
            require(
                all((r['bit'] == 0 for r in rows if r['t'] > n.bit_length())),
                ('nonzero tail', n, q, c),
            )
            controls.append(
                dict(
                    n=n,
                    q=q,
                    c=c,
                    last_source_bit=n.bit_length() - 1,
                    endpoint_time=length,
                    input_endpoint=rows[-1]['x'],
                    output_endpoint=rows[-1]['y'],
                    zero_tail_steps=32,
                )
            )
    result = dict(
        relative_label=str(lam),
        event_count=sum((g['count'] for g in groups)),
        groups=groups,
        checked_exact_edges=checked_edges,
        changing_label_edges=0,
        source_carry_controls=controls,
    )
    return result
