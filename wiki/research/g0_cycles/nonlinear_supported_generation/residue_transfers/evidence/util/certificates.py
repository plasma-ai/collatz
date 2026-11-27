"""Exact potentials, predecessor identities and native controls."""

from audit import need, OUT
from fractions import Fraction as Q
from math import gcd
import json
from pathlib import Path
from phase_rules import carry, decode, word
from uniform_shifts import scc
from ternary_shifts import positive_cycle
from ternary_triples import clock_audit


def numerators(w):
    K, A = (len(w), sum(w))
    D = 2**A - 3**K
    c = carry(w)
    ns = [c]
    for a in w:
        z = 3 * ns[-1] + D
        need(z % 2**a == 0, 'z % 2 ** a == 0')
        ns.append(z // 2**a)
    need(ns[-1] == c, 'ns[-1] == c')
    return (D, ns[:-1])


def main():
    here = Path(__file__).parent
    old = json.loads((OUT / 'joint_shifts.json').read_text())
    js = [j for j in range(-1924, 848, 2) if j % 59]
    potential = positive_cycle(js, old['edges'])
    need(potential['positive_cycle'] is None, "potential['positive_cycle'] is None")
    need(
        max(potential['potential'].values()) == 9,
        "max(potential['potential'].values()) == 9",
    )
    need(len(old['edges']) == 4284, "len(old['edges']) == 4284")
    need(142**5 < 2**8 * 47**5, '142 ** 5 < 2 ** 8 * 47 ** 5')
    need(3**12 > 2**19, '3 ** 12 > 2 ** 19')
    need(
        (128 - 331) * pow(243, -1, 256) % 256 == 55,
        '(128 - 331) * pow(243, -1, 256) % 256 == 55',
    )
    need((27 * 55 + 19) // 32 == 47, '(27 * 55 + 19) // 32 == 47')
    rr = json.loads((OUT / 'ternary_triples.json').read_text())
    audits = []
    for label, ee in [
        ('decoded', rr['edges']),
        ('compared', [e for e in rr['edges'] if e['comparison'] is not None]),
    ]:
        vertices = sorted({e[k] for e in ee for k in ('j', 'jp')})
        audit = clock_audit(vertices, ee)
        live = [r['vertices'] for r in audit if r['clock_live']]
        need(
            live == ([[-19]] if label == 'decoded' else []),
            "live == ([[-19]] if label == 'decoded' else [])",
        )
        audits.append(dict(label=label, components=audit))
    loops = [e for e in rr['edges'] if e['j'] == e['jp'] == -19]
    for e in loops:
        source = word(e['bs'])
        need(e['bs'][-1] == 2, "e['bs'][-1] == 2")
        need(
            tuple(e['target']) == source[-3:] + source[:-3],
            "tuple(e['target']) == source[-3:] + source[:-3]",
        )
        need(carry((1, 1, 2)) == 19, 'carry((1, 1, 2)) == 19')
    blocks = [(3, 2)] * 50 + [(4, 2)]
    bs = tuple((b for block in blocks for b in block))
    w = word(bs)
    D, ns = numerators(w)
    need(
        D > 0 and (len(w), sum(w)) == (612, 970),
        'D > 0 and (len(w), sum(w)) == (612, 970)',
    )
    need(min(ns) > 55 * D, 'min(ns) > 55 * D')
    target = w[-3:] + w[:-3]
    Dt, ts = numerators(target)
    need(Dt == D and sorted(ts) == sorted(ns), 'Dt == D and sorted(ts) == sorted(ns)')
    for i in range(0, len(w), 12):
        need(
            Q(16 * ns[i] - 19 * D, 27 * D) == Q(ns[(i - 3) % len(w)], D),
            'Q(16 * ns[i] - 19 * D, 27 * D) == Q(ns[(i - 3) % len(w)], D)',
        )
    d = D // gcd(D, ns[0])
    need(d > 1 and d % 3, 'd > 1 and d % 3')
    cycle_control = dict(
        bs=bs,
        K=len(w),
        A=sum(w),
        D=D,
        C=ns[0],
        primitive_offset=d,
        minimum=str(Q(min(ns), D)),
        minimum_float=float(Q(min(ns), D)),
        target_rotation=-3,
        same_global_minimum=True,
    )
    low_paths = []
    for n in range(55, 1380, 256):
        if n % 3 == 0:
            continue
        x = n
        seen = set()
        path = []
        while x != 1:
            need(x not in seen, 'x not in seen')
            seen.add(x)
            path.append(x)
            z = 3 * x + 1
            x = z // (z & -z)
        path.append(1)
        low_paths.append(path)
    need(
        [r[0] for r in low_paths] == [55, 311, 823, 1079],
        '[r[0] for r in low_paths] == [55, 311, 823, 1079]',
    )
    small = json.loads((OUT / 'small_scales.json').read_text())
    small_checks = []
    for rec in small:
        h = {3: 1, 9: 2}[rec['q']]
        jpred = {3: -1, 9: -5}[rec['q']]
        decoded_live = [
            a['vertices'] for a in rec['panels'][0]['components'] if a['clock_live']
        ]
        compared_live = [
            a['vertices'] for a in rec['panels'][1]['components'] if a['clock_live']
        ]
        need(
            decoded_live == [[jpred]] and compared_live == [],
            'decoded_live == [[jpred]] and compared_live == []',
        )
        for e in rec['edges']:
            if e['j'] == e['jp'] == jpred:
                source = word(e['bs'])
                need(
                    tuple(e['target']) == source[-h:] + source[:-h],
                    "tuple(e['target']) == source[-h:] + source[:-h]",
                )
        small_checks.append(
            dict(
                p=rec['p'],
                q=rec['q'],
                predecessor=jpred,
                decoded_edges=len(rec['edges']),
            )
        )
    charts = json.loads((OUT / 'mixed_charts.json').read_text())
    checked = 0
    for e in charts['edges']:
        vi, vj = (charts['vertices'][e['j']], charts['vertices'][e['jp']])
        source = word(e['bs'])
        target = e['target']
        K, A = (len(source), sum(source))
        kt, at = (len(target), sum(target))
        need(
            kt == K + vi['h'] - vj['h'] and at == A + vi['s'] - vj['s'],
            "kt == K + vi['h'] - vj['h'] and at == A + vi['s'] - vj['s']",
        )
        for x in (Q(0), Q(1)):
            yi = (2 ** vi['s'] * x + vi['j']) / 3 ** vi['h']
            lhs = (3**kt * yi + carry(target)) / 2**at
            xn = (3**K * x + carry(source)) / 2**A
            rhs = (2 ** vj['s'] * xn + vj['j']) / 3 ** vj['h']
            need(lhs == rhs, 'lhs == rhs')
        checked += 1
    need(checked == 5060, 'checked == 5060')
    live = charts['panels'][0]['summary']['clock_live_components']
    need(len(live) == 1, 'len(live) == 1')
    need(
        all((v['predecessor_word'] is not None for v in live[0])),
        "all((v['predecessor_word'] is not None for v in live[0]))",
    )
    for panel in charts['panels'][1:]:
        need(
            panel['summary']['clock_live_components'] == [],
            "panel['summary']['clock_live_components'] == []",
        )
    native = json.loads((OUT / 'native_controls.json').read_text())['native_controls']
    control_words = {}
    for name, rec in native.items():
        w = rec['word']
        has_prefix = any(
            (
                tuple((w[(i + t) % len(w)] for t in range(5))) == (1, 1, 3, 1, 1)
                for i in range(len(w))
            )
        )
        need(not has_prefix, 'not has_prefix')
        control_words[name] = dict(
            m=rec['m'], d=rec['d'], word=w, U_prefix_present=has_prefix
        )
    out = dict(
        shift59_nonpositive_potential=potential,
        ternary_clock_audits=audits,
        predecessor_loop_count=len(loops),
        predecessor_control=cycle_control,
        low_boundary_trajectories=low_paths,
        native_controls=control_words,
        small_ternary_checks=small_checks,
        mixed_chart_affine_checks=checked,
    )
    (OUT / 'certificates.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        json.dumps(
            dict(
                shift59_edges=len(old['edges']),
                potential_max=9,
                ternary_only_clock_component=[-19],
                predecessor_loops=len(loops),
                control_minimum=cycle_control['minimum_float'],
                finite_low_boundary_starts=[p[0] for p in low_paths],
            ),
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
