"""Original-source comparison witnesses and finite output-guard checks."""
import itertools
from util import compilers as comp
def native_source(digits, residue, modulus):
    m = 8 ** len(digits)
    value = -sum((e * 8 ** i * 9 ** (len(digits) - 1 - i) for i, e in enumerate(digits))) * pow(9 ** len(digits), -1, m) % m
    value += m * ((residue - value) * pow(m, -1, modulus) % modulus)
    return value or m * modulus

def native_run(source, digits):
    states = [source]
    for e in digits:
        if not (9 * states[-1] + e) % 8 == 0:
            raise ArithmeticError('Certificate obligation failed: (9 * states[-1] + e) % 8 == 0')
        states.append((9 * states[-1] + e) // 8)
    return states

def recodings():
    selector = (0, 1, 1, 0, 0, 1)
    digits = tuple((b for a in selector for b in (a, a)))
    output = tuple((b for a in selector for b in (a, 1 - a)))
    g0 = native_source(digits, 8, 17)
    h0 = (g0 - 8) // 17
    gs, hs = (native_run(g0, digits), native_run(h0, output))
    if not (0 < h0 < g0 and all((17 * hs[t] - gs[t] == -8 for t in range(0, len(gs), 2)))):
        raise ArithmeticError('Certificate obligation failed: 0 < h0 < g0 and all((17 * hs[t] - gs[t] == -8 for t in range(0, len(gs), 2)))')
    first = {'u': 1, 'v': 17, 'g0': str(g0), 'h0': str(h0), 'digits': ''.join(map(str, digits)), 'output': ''.join(map(str, output)), 'carries': [17 * h - g for h, g in zip(hs, gs)]}
    tokens = (0, 1, 0, 1, 1, 0, 0, 1)
    digits = tuple((b for token in tokens for b in ((0,) if token == 0 else (1, 1))))
    out_a = tuple((b for token in tokens for b in ((0,) if token == 0 else (0, 1))))
    out_b = tuple((b for token in tokens for b in ((0,) if token == 0 else (1, 0))))
    g0 = native_source(digits, 0, 17)
    ha0, hb0 = (8 * g0 // 17, 9 * g0 // 17)
    gs, aa, bb = (native_run(g0, digits), native_run(ha0, out_a), native_run(hb0, out_b))
    if not (0 < ha0 < g0 and 0 < hb0 < g0):
        raise ArithmeticError('Certificate obligation failed: 0 < ha0 < g0 and 0 < hb0 < g0')
    if not all((a + b == g for a, b, g in zip(aa, bb, gs))):
        raise ArithmeticError('Certificate obligation failed: all((a + b == g for a, b, g in zip(aa, bb, gs)))')
    if not all((a + b == e for a, b, e in zip(out_a, out_b, digits))):
        raise ArithmeticError('Certificate obligation failed: all((a + b == e for a, b, e in zip(out_a, out_b, digits)))')
    second = {'u': [8, 9], 'v': 17, 'g0': str(g0), 'outputs': [str(ha0), str(hb0)], 'digits': ''.join(map(str, digits)), 'output_digits': [''.join(map(str, out_a)), ''.join(map(str, out_b))], 'carries': [17 * a - 8 * g for a, g in zip(aa, gs)]}
    return [first, second]

def guard_tests():
    checked = 0
    for u, v in ((1, 2), (7, 8), (15, 16), (8, 9), (8, 17)):
        a = (v & -v).bit_length() - 1
        lookahead = (a + 2) // 3
        graph = comp.carry_graph(u, v)
        horizon = 5
        sources = {native_source(bits, 0, 1) for bits in itertools.product((0, 1), repeat=horizon)}
        sources.update((9664, 4374016, 434769975929407))
        for g0 in sorted(sources):
            digits, gs = ([], [g0])
            for _ in range(horizon):
                e = -9 * gs[-1] % 8
                if e not in (0, 1):
                    break
                digits.append(e)
                gs.append((9 * gs[-1] + e) // 8)
            if len(digits) != horizon:
                continue
            for c0 in graph:
                if (u * g0 + c0) % v:
                    continue
                paths = [(c0, [c0], [])]
                for e in digits:
                    paths = [(nxt, cs + [nxt], outs + [eta]) for c, cs, outs in paths for nxt, ee, eta in graph[c] if ee == e]
                for _, cs, outs in paths:
                    values = [u * g + c for g, c in zip(gs, cs)]
                    if not all((h % v == 0 for h in values[:horizon - lookahead + 1])):
                        raise ArithmeticError('Certificate obligation failed: all((h % v == 0 for h in values[:horizon - lookahead + 1]))')
                    for i in range(horizon - lookahead):
                        if not 8 * values[i + 1] == 9 * values[i] + v * outs[i]:
                            raise ArithmeticError('Certificate obligation failed: 8 * values[i + 1] == 9 * values[i] + v * outs[i]')
                    checked += 1
    if not checked > 0:
        raise ArithmeticError('Certificate obligation failed: checked > 0')
    return checked
