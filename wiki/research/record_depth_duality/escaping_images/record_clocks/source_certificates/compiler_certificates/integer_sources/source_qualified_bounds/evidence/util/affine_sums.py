"""A source-qualified affine window sum, with the constant kept in its price."""
from .check_support import need, output_path
from fractions import Fraction as F
from itertools import product
import json
from .native import original
from .signed import tile_pair, tile_zero_double

def graph():
    edges = []
    for x, y, z in product((0, 1), repeat=3):
        e = x + y + z - 1
        if e in (0, 1):
            c = -64 - 17 * x - 8 * y
            cp = -64 - 17 * y - 8 * z
            need(8 * cp == 9 * c + 217 * x - 64 * e, '8 * cp == 9 * c + 217 * x - 64 * e')
            edges.append((c, e, x, cp))
    need(len(edges) == 6, 'len(edges) == 6')
    return edges

def signed73(g, e, G):
    edges = [(0, 0, 0, 0), (0, 1, 0, -8), (-8, 0, 0, -9), (-9, 1, 1, -9), (-9, 0, 1, -1), (-1, 1, 1, 0)]
    rows = []
    for s in (0, 1):
        for c0 in (0, -1, -8, -9):
            num = 64 * g[s] + c0
            if num % 73 or not 0 < num // 73 < G:
                continue
            c = c0
            length = 0
            for digit in e[s:]:
                possible = [ed for ed in edges if ed[0] == c and ed[1] == digit]
                need(len(possible) <= 1, 'len(possible) <= 1')
                if not possible:
                    break
                c = possible[0][3]
                length += 1
            else:
                raise AssertionError('old signed bank still admits the full input')
            rows.append(dict(start=s, carry=c0, root=num // 73, accepted_steps=length))
    need(64 * 81 * G - 9 * 64 >= 73 * 64 * G, '64 * 81 * G - 9 * 64 >= 73 * 64 * G')
    return rows

def main():
    runs = [2, 1, 1, 2, 2, 1, 2, 1, 1, 1, 2, 2, 1, 2, 1, 2, 2, 1, 1, 2, 1, 2, 1, 1, 2, 2, 1, 1, 2, 1, 2, 1, 1, 2, 2, 1, 2, 2, 1, 1, 2, 1, 1, 2, 1, 2, 2, 1, 1, 2, 1, 2, 1, 1, 2, 2, 1, 2]
    eta = [i % 2 for i, n in enumerate(runs) for _ in range(n)]
    N = len(eta) - 2
    need(eta[:2] == [0, 0], 'eta[:2] == [0, 0]')
    need(all((len(set(eta[t:t + 3])) == 2 for t in range(N))), 'all((len(set(eta[t:t + 3])) == 2 for t in range(N)))')
    e = [sum(eta[t:t + 3]) - 1 for t in range(N)]
    values = original(eta)
    base = values[0] + values[1] + values[2] + 1
    coefficient = 217 * 8 ** N
    lift17 = (8 - base) * pow(coefficient, -1, 17) % 17
    lift = lift17 + 17 * ((-base - coefficient * lift17) * pow(17 * coefficient, -1, 73) % 73)
    lift += 17 * 73
    a = [y + lift * 9 ** t * 8 ** (N + 2 - t) for t, y in enumerate(values)]
    g = [a[t] + a[t + 1] + a[t + 2] + 1 for t in range(N + 1)]
    G = g[0]
    A = a[0]
    need(0 < A < G and G % 17 == 8 and (G % 73 == 0), '0 < A < G and G % 17 == 8 and (G % 73 == 0)')
    c = [-64 - 17 * eta[t] - 8 * eta[t + 1] for t in range(N + 1)]
    need(all((217 * a[t] == 64 * g[t] + c[t] for t in range(N + 1))), 'all((217 * a[t] == 64 * g[t] + c[t] for t in range(N + 1)))')
    need(all((8 * g[t + 1] == 9 * g[t] + e[t] for t in range(N))), 'all((8 * g[t + 1] == 9 * g[t] + e[t] for t in range(N)))')
    need(all((8 * a[t + 1] == 9 * a[t] + eta[t] for t in range(N + 2))), 'all((8 * a[t + 1] == 9 * a[t] + eta[t] for t in range(N + 2)))')
    need(all((8 * c[t + 1] == 9 * c[t] + 217 * eta[t] - 64 * e[t] for t in range(N))), 'all((8 * c[t + 1] == 9 * c[t] + 217 * eta[t] - 64 * e[t] for t in range(N)))')
    need(G // 8 > 8 ** (N - 1), 'G // 8 > 8 ** (N - 1)')
    tests17 = []
    for s in range(N):
        for u, offset, kind in ((1, -8, 'pairs'), (8, 0, 'zero_double'), (9, 0, 'zero_double')):
            num = u * g[s] + offset
            if num <= 0 or num % 17 or num // 17 >= G:
                continue
            ok = tile_pair(e[s:]) if kind == 'pairs' else tile_zero_double(e[s:])
            tests17.append(dict(start=s, u=u, root=num // 17, prefix_compatible=ok))
            need(not ok, 'not ok')
    need(tests17 and tests17[0]['start'] == 0 and (tests17[0]['u'] == 1), "tests17 and tests17[0]['start'] == 0 and (tests17[0]['u'] == 1)")
    need((9 ** 25 - 17 * 8 ** 25) * G >= 8 ** 26, '(9 ** 25 - 17 * 8 ** 25) * G >= 8 ** 26')
    need(8 * 9 ** 7 >= 17 * 8 ** 7 and 9 * 9 ** 6 >= 17 * 8 ** 6, '8 * 9 ** 7 >= 17 * 8 ** 7 and 9 * 9 ** 6 >= 17 * 8 ** 6')
    tests73 = signed73(g, e, G)
    need(tests73 and tests73[0]['start'] == 0 and (tests73[0]['carry'] == 0), "tests73 and tests73[0]['start'] == 0 and (tests73[0]['carry'] == 0)")
    edges = graph()
    residues = {str(c): -c * pow(64, -1, 217) % 217 for c in (-64, -72, -81, -89)}
    need(set(residues.values()) == {1, 25, 191, 215}, 'set(residues.values()) == {1, 25, 191, 215}')
    dilations = []
    for j in (1, 2, 3):
        out = [digit for digit in eta for _ in range(j)]
        av = original(out)
        inp = [out[t] + out[t + j] + out[t + 2 * j] - 1 for t in range(len(out) - 2 * j)]
        gv = [av[t] + av[t + j] + av[t + 2 * j] + 1 for t in range(len(inp) + 1)]
        u = 8 ** (2 * j)
        v = u + 8 ** j * 9 ** j + 9 ** (2 * j)
        cv = [v * av[t] - u * gv[t] for t in range(len(gv))]
        need(v % 2 and all((digit in (0, 1) for digit in inp)), 'v % 2 and all((digit in (0, 1) for digit in inp))')
        need(all((-(v - 2 * u) <= z <= -u for z in cv)), 'all((-(v - 2 * u) <= z <= -u for z in cv))')
        need(all((8 * gv[t + 1] == 9 * gv[t] + inp[t] for t in range(len(inp)))), 'all((8 * gv[t + 1] == 9 * gv[t] + inp[t] for t in range(len(inp))))')
        need(all((8 * cv[t + 1] == 9 * cv[t] + v * out[t] - u * inp[t] for t in range(len(inp)))), 'all((8 * cv[t + 1] == 9 * cv[t] + v * out[t] - u * inp[t] for t in range(len(inp))))')
        need(0 < av[0] < gv[0] and F(9, 8) ** j < 3 * gv[0], '0 < av[0] < gv[0] and F(9, 8) ** j < 3 * gv[0]')
        dilations.append(dict(j=j, input_length=len(inp), slope=str(F(u, v)), source=gv[0], donor=av[0]))
    result = dict(source=G, donor=A, N=N, lift=lift, original_price=str(F(A, G)), input_digits=''.join(map(str, e)), output_digits=''.join(map(str, eta)), edges=edges, initial_residues=residues, den17=tests17, den73=tests73, all_retained_kernel_windows_unaffordable=True, dilations=dilations)
    with open(output_path(__file__), 'w') as stream:
        json.dump(result, stream, indent=2)
