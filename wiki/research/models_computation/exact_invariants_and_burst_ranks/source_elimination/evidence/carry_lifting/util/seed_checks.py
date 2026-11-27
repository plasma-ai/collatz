from pathlib import Path
from fractions import Fraction
import json

def need(ok, label):
    if not ok:
        raise ValueError(label)

def run_checks():
    P = Path(__file__).resolve().parents[2]
    f = json.loads((P / 'late_boundary/assets/fixed_source.json').read_text())
    N = f['N0'] + f['P'] * f['j']
    A = 2 * N // 3 + 2

    def aff(w, initial=0):
        c = initial
        a = 0
        for t, z in enumerate(w):
            if z == 'O':
                c = 3 * c + 2 ** t
                a += 1
        return (len(w), a, c)

    def actual(exponent, center, L):
        n = (pow(3, exponent, 2 ** L) - center) % 2 ** L
        w = ''
        for _ in range(L):
            bit = 'O' if n % 2 else 'E'
            w += bit
            n = (3 * n + 1) // 2 if bit == 'O' else n // 2
        return w

    def fail(x, w):
        for i, b in enumerate(w):
            if x % 2 != (b == 'O'):
                return (i, x % 2, b)
            x = (3 * x + 1) // 2 if b == 'O' else x // 2
        return None
    out = []
    for fname, delta, dc in [('long_words.json', 4, 10), ('power_words.json', 9, 1)]:
        d = json.loads((P / 'late_donors/assets' / fname).read_text())
        s, v = (d['source_word'], d['donor_word'])
        L = len(s)
        ks = aff(s, -10)
        kv = aff(v, -dc)
        need(ks[2] == kv[2] and ks[1] + delta == kv[1], 'ks[2] == kv[2] and ks[1] + delta == kv[1]')
        ws = actual(A, 10, L)
        wv = actual(A - delta, dc, L)
        cs = aff(s)[2]
        cv = aff(v)[2]
        mod = 2 ** L
        guard = -ks[2] * pow(3, -ks[1], mod) % mod
        diff = (pow(3, A, mod) - guard) % mod
        vd = (diff & -diff).bit_length() - 1 if diff else L
        source_failure = fail((pow(3, A, mod) - 10) % mod, s)
        donor_failure = fail((pow(3, A - delta, mod) - dc) % mod, v)
        # Reversing the physical donor word produces its shifted inverse
        # bias. The 180-letter seed has zero carry already at this suffix;
        # the 61-letter seed has shifted constant -9 instead.
        inverse_u, inverse_beta, inverse_d = 1, 0, 1
        for letter in v[::-1]:
            if letter == 'O':
                inverse_u, inverse_beta, inverse_d = (2*inverse_u,
                    2*inverse_beta, 3*inverse_d)
            else:
                inverse_u, inverse_beta = (2*inverse_u, 2*inverse_beta+inverse_d)
        need(inverse_u == 2**L and inverse_d == 3**kv[1], 'complete reverse counts')
        need(inverse_beta == ks[2]+2**L+(dc-1)*inverse_d,
             'whole seed inverse bias and carry mechanism')
        carry_unit = (ks[2]+2**L-inverse_beta)//inverse_d
        need(carry_unit == 1-dc, 'shifted seed constant after full suffix')
        ss = aff(ws, -10)
        sv = aff(wv, -dc)
        out.append(dict(seed=fname, L=L, delta=delta, source_odds=ks[1], donor_odds=kv[1], suffix_carry_unit=carry_unit, inverse_bias=inverse_beta, signed_K=ks[2], physical_c_source=cs, physical_c_donor=cv, guard=guard, actual_Y_residue=pow(3, A, mod), difference_v2=vd, source_first_failure=source_failure, donor_first_failure=donor_failure, actual_source_word=ws, actual_donor_word=wv, actual_source_signed=ss, actual_donor_signed=sv))
    need(aff('OEE')[2] == 1 and aff('EEO')[2] == 4, "aff('OEE')[2] == 1 and aff('EEO')[2] == 4")
    need(aff('OEEEO')[2] == 19 and aff('EOOEE')[2] == 10, "aff('OEEEO')[2] == 19 and aff('EOOEE')[2] == 10")
    D = f['D']
    C0 = f['C0']
    price_rows = []
    for h in range(1, 23):
        L = 2 ** (40 + 3 * h) - D * 3 ** (2 * h)
        K = (5 * D - C0) * 2 ** (3 * h + 4)
        need(N > abs(K).bit_length() + 1, 'N > abs(K).bit_length() + 1')
        price_rows.append(dict(h=h, L=L, K=K, pays=L > 0))
    need(all((z['pays'] for z in price_rows[:20])) and (not price_rows[20]['pays']), "all((z['pays'] for z in price_rows[:20])) and (not price_rows[20]['pays'])")
    controls = []
    for a, c, n in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        x = n
        word = ''
        seen = set()
        while x not in seen:
            seen.add(x)
            letter = 'O' if x % 2 else 'E'
            word += letter
            x = (a * x + c) // 2 if letter == 'O' else x // 2
        need(x == n, 'x == n')
        controls.append(dict(a=a, c=c, n=n, word=word))
    source256 = actual(A, 10, 256)
    need('EE' not in source256, "'EE' not in source256")
    calibration = []
    for j in (0, 1, 25, f['j']):
        Atest = 2 * (f['N0'] + f['P'] * j) // 3 + 2
        vals = []
        for row in out:
            d = (pow(3, Atest, 2 ** row['L']) - row['guard']) % 2 ** row['L']
            vals.append(dict(seed=row['seed'], native=not d, first_wrong_letter=None if not d else (d & -d).bit_length()))
        calibration.append(dict(j=str(j), guards=vals))
    return dict(N=str(N), A=str(A), j=str(f['j']), pairs=out, rebase_price_rows=price_rows, controls=controls, source_first_256_has_EE='EE' in source256, calibration=calibration)
