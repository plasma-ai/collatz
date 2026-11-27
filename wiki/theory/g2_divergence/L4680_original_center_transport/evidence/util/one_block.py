"""Complete one-odd-block predecessor test: every even exponent, not a box.

If J(u)<J(n), u=2^k(2^e*x+1)/3^k-1, and e>=1, then
2^e*x+1<3^L for L=ceil(log2 J(n)). For each k, J(u) increases with e;
the least positive e with 2^e*x=-1 modulo 3^k is therefore sufficient.
The base-two discrete logarithms lift monotonically modulo 2*3^(k-1).
Once their least positive representative exceeds the exact bound on e,
all subsequent k are excluded as well. No numerical logarithm gates a case.
"""
from checks import require
import json
from math import log2
from transport import HERE, EV, val
from core import T, d, Jless

def J(x):
    return (x + 1) * (x + 1 >> d(x)) ** 8

def candidates(x, Jn, ceiling):
    result = []
    k0 = val(x + 1, 3)
    if k0:
        u = 2 ** k0 * ((x + 1) // 3 ** k0) - 1
        result.append((u, 0, k0))
    if x % 3 == 0:
        return (result, 0)
    emax = ((ceiling - 2) // x).bit_length() - 1
    residue = 1 if x % 3 == 1 else 0
    modulus, period, k = (3, 2, 1)
    examined = 0
    while True:
        emin = residue if residue else period
        if emin > emax:
            break
        require((pow(2, emin, modulus) * (x % modulus) + 1) % modulus == 0, 'one_block: obligation 37')
        cofactor = ((x << emin) + 1) // modulus
        u = (cofactor << k) - 1
        result.append((u, emin, k))
        examined += 1
        next_mod = 3 * modulus
        for digit in range(3):
            next_residue = residue + digit * period
            if (pow(2, next_residue, next_mod) * (x % next_mod) + 1) % next_mod == 0:
                break
        else:
            raise AssertionError('unique discrete log lift')
        residue = next_residue
        modulus = next_mod
        period *= 3
        k += 1
    return (result, examined)

def cheaper(u, Jn):
    z = u + 1
    depth = d(u)
    w = z >> depth
    if depth + 9 * (w.bit_length() - 1) >= Jn.bit_length():
        return False
    return w ** 9 << depth < Jn

def exhaustive_check():
    for n in range(3, 150):
        jn = J(n)
        L = (jn - 1).bit_length()
        cap = 3 ** L
        for x in range(1, 100):
            fast, _ = candidates(x, jn, cap)
            fast_cheaper = any((cheaper(u, jn) for u, e, k in fast))
            slow = False
            emax = ((cap - 2) // x).bit_length() - 1
            for e in range(emax + 1):
                v = (x << e) + 1
                k = val(v, 3)
                if k:
                    u = (v // 3 ** k << k) - 1
                    slow |= J(u) < jn
            require(fast_cheaper == slow, ('one_block: obligation 78', (n, x)))

def scan(name, n, horizon):
    jn = J(n)
    L = (jn - 1).bit_length()
    cap = 3 ** L
    x = n
    violations = []
    checks = 0
    largest_e = 0
    largest_k = 0
    for t in range(horizon + 1):
        cand, count = candidates(x, jn, cap)
        checks += len(cand)
        for u, e, k in cand:
            largest_e = max(largest_e, e)
            largest_k = max(largest_k, k)
            if cheaper(u, jn):
                violations.append(dict(clock=t, e=e, k=k, ancestor=str(u), log2_price_ratio=log2(J(u)) - log2(jn)))
        x = T(x)
    result = dict(horizon=horizon, n_bits=n.bit_length(), all_even_exponents=True, candidate_checks=checks, largest_minimal_exponent=largest_e, largest_checked_odd_block=largest_k, violations=violations)
    print(name, {k: v if k != 'violations' else len(v) for k, v in result.items()}, flush=True)
    return result
if __name__ == '__main__':
    exhaustive_check()
    c = json.loads((EV / 'assets/circuits.json').read_text())
    mg = json.loads((EV / 'assets/margins.json').read_text())
    p = json.loads((HERE / 'preload.json').read_text())
    out = {'stress': scan('stress', int(c['final']['n']), 785)}
    for f in mg['fixtures']:
        name = 'margin_mod' + str(f['mod3'])
        out[name] = scan(name, int(f['n']), 962)
    for f in p['rows'][0]['literal_fixtures']:
        name = 'preload_mod' + str(f['mod3'])
        out[name] = scan(name, int(f['n_hex'], 16), 4953)
    expected = {'stress': (8547, 27378), 'margin_mod0': (10547, 32376),
                'margin_mod1': (10551, 32376), 'preload_mod0': (61091, 168734),
                'preload_mod1': (61099, 168734)}
    require(set(out) == set(expected), 'all five predecessor fixtures checked')
    for name, row in out.items():
        require(not row['violations'], (name, 'no cheaper one-block ancestor'))
        require((row['candidate_checks'], row['largest_minimal_exponent']) == expected[name],
                (name, 'complete predecessor domain'))
    (HERE / 'one_block.json').write_text(json.dumps(out, indent=2) + '\n')
