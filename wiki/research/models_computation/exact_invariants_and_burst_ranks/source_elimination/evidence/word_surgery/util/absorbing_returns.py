"""Quarter-shadow absorption after an arbitrary finite paired-return code."""
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from quarter import W, V, price_table
from arithmetic import replay, require, rho, vp
from arithmetic import affine, native_residue, controlled_replay
P = 'EOEEEO'
PQ = 'EOEOOE'
DRIVER = ['OOOOOOOOOOOOEOEEEEEEEO', 'OOOOOOOOOOOEOOEEEEEEEO']
UPPER = ['EEOOOOOOOOOOEEEOOOEOEE', 'EEOOOOOOOOOEEOOEOOEOEE']
F = 'OEEOEEEEOEO'
G = 'EOEEOEOOOEE'
A = 4782969
N = 4194304
BS = [6867833, 6886265]
GUARDS = [2469887, 4007935]

def absorption_tree(depth=11):
    active = [(0, 3, -1, 1, 0, '', '')]
    absorbed = []
    counts = []
    for t in range(depth):
        nxt = []
        for res, au, bu, al, bl, wu, wl in active:
            for bit in (0, 1):
                z = res + bit * 2 ** t
                require((au * z + bu) % 2 ** t == 0 and (al * z + bl) % 2 ** t == 0, 'prefix guard integrality')
                pu = (au * z + bu) // 2 ** t % 2
                pl = (al * z + bl) // 2 ** t % 2
                an = au * (3 if pu else 1)
                bn = bu * (3 if pu else 1) + (2 ** t if pu else 0)
                cn = al * (3 if pl else 1)
                dn = bl * (3 if pl else 1) + (2 ** t if pl else 0)
                wn = wu + ('O' if pu else 'E')
                vn = wl + ('O' if pl else 'E')
                if (an, bn) == (cn, dn):
                    m = z or 2 ** (t + 1)
                    for m0 in [m, m + 2 ** (t + 1)]:
                        require(replay(3 * m0 - 1, wn)[-1] == replay(m0, vn)[-1], 'absorbing guard replay')
                    absorbed.append({'clock': t + 1, 'residue': z, 'modulus': 2 ** (t + 1), 'upper': wn, 'lower': vn})
                else:
                    nxt.append((z, an, bn, cn, dn, wn, vn))
        active = nxt
        counts.append({'clock': t + 1, 'unmerged': len(active), 'new_absorbing_guards': sum((a['clock'] == t + 1 for a in absorbed))})
    mass = sum((Fraction(1, a['modulus']) for a in absorbed))
    require(mass == Fraction(409, 2048) and len(active) == 1639, 'absorption partition')
    require(any((a['residue'] == 1754 and a['clock'] == 11 and (a['upper'] == F) and (a['lower'] == G) for a in absorbed)), 'retained exit')
    return {'depth': depth, 'counts': counts, 'minimal_cylinders': absorbed, 'covered_residues_mod_2048': 409, 'residual_residues_mod_2048': 1639}

def code_check(code):
    original = P + ''.join((UPPER[e] for e in code)) + F
    incoming = PQ + ''.join((DRIVER[e] for e in code)) + G
    a, c, d = affine(original)
    a1, c1, d1 = affine(incoming)
    require(a1 == 9 * a and d == d1 and (c - a == c1 - a1), 'composed quarter identity')
    base, mod = native_residue(original)
    stronger, mod2 = native_residue(original + 'O')
    rows, threshold = price_table(original)
    fixtures = []
    for i in [threshold, threshold + 7]:
        w = (stronger + 1) * pow(3 ** i, -1, mod2) % mod2
        while w % 3 == 0:
            w += mod2
        U = 3 ** i * w
        R = 2 ** i * w
        Q = R // 4
        path = replay(U - 1, original)
        source = replay(U // 9 - 1, incoming)
        require(path[-1] == source[-1], 'composed quarter merger')
        require(replay(Q - 1, 'O' * (i - 2) + incoming)[-1] == path[-1], 'source head')
        m = (3 * U + 31) // 64
        checkpoints = []
        for e in code:
            require(m % N == GUARDS[e], 'actual code checkpoint guard')
            checkpoints.append(m)
            m = (A * m + BS[e]) // N
        require(m % 2048 == 1754, 'actual absorbing exit')
        require(path[6 + 22 * len(code)] == 3 * m - 1 and source[6 + 22 * len(code)] == m, 'original quarter shadow lost')
        for row, y in zip(rows, path):
            require(vp(y, 2) == row['binary_order'], 'composed binary guard')
            forward = Fraction(*row['alpha']) * U + Fraction(*row['beta'])
            require(forward == rho(y) and forward > R, 'composed unpaid forward')
            k = vp(y + 1, 3)
            q = 2 ** k * ((y + 1) // 3 ** k)
            if q % 2 == 0:
                require(q >= R, 'composed unpaid odd-only')
        fixtures.append({'i': i, 'w': w, 'R': R, 'Q': Q, 'U': U, 'meeting': path[-1], 'checkpoints': checkpoints, 'exit_m': m})
    return {'code': ''.join(map(str, code)), 'length': len(original), 'original_word': original, 'incoming_word': incoming, 'U_guard': [base + 1, mod], 'strong_U_guard': [stronger + 1, mod2], 'shifted_carry': c - a, 'nonpayment_threshold': threshold, 'fixtures': fixtures}

def main():
    for e in (0, 1):
        ad, cd, dd = affine(DRIVER[e])
        au, cu, du = affine(UPPER[e])
        require(ad == au == A and dd == du == N and (cd == BS[e]), 'return affine data')
        require(cu - au == 3 * cd - N, 'upper-driver return identity')
        require(native_residue(DRIVER[e]) == (GUARDS[e], N), 'driver guard')
    af, cf, df = affine(F)
    ag, cg, dg = affine(G)
    require(ag == 3 * af and cf - af == cg and (df == dg == 2048), 'absorbing identity')
    require(native_residue(G) == (1754, 2048), 'absorbing native guard')
    codes = [code_check(code) for size in range(4) for code in itertools.product((0, 1), repeat=size)]
    require(codes[1]['original_word'] == W and codes[1]['incoming_word'] == V, 'discovery word decomposition')
    controls = []
    for mult, const in [(3, -1), (5, 1)]:
        a = controlled_replay(3 * 1754 - 1, F, mult, const)
        b = controlled_replay(1754, G, mult, const)
        require(not (a['native'] and b['native'] and (a['states'][-1] == b['states'][-1])), 'absorbing control survives')
        controls.append({'multiplier': mult, 'constant': const, 'upper': a, 'lower': b})
    result = {'seed_original': P, 'seed_quarter': PQ, 'exit_upper': F, 'exit_driver': G, 'return_driver': DRIVER, 'return_upper': UPPER, 'return_guards': GUARDS, 'exit_guard': [1754, 2048], 'absorption_tree': absorption_tree(), 'codes': codes, 'controls': controls}
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'guard': [1754, 2048], 'codes_tested': len(codes), 'code_thresholds': [[c['code'], c['nonpayment_threshold']] for c in codes], 'absorbing_guards': len(result['absorption_tree']['minimal_cylinders']), 'covered_mod2048': 409}, indent=2))
if __name__ == '__main__':
    main()
