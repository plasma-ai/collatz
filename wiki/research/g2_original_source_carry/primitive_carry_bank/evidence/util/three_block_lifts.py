"""First exact full-endpoint tests for all three required block languages."""
from .core import require
from fractions import Fraction as F
from .affine import dep
from .tiles import iterate_z

def extend(r, z, k, label, p, q, cs):
    lift_digit = -(p * z + cs[label]) * pow(pow(p, k + 1, q), -1, q) % q
    rr = r + q ** k * lift_digit
    zz = (p * z + cs[label] + p ** (k + 1) * lift_digit) // q
    require(q * zz == p * z + cs[label] + p ** (k + 1) * lift_digit, 'three_block_lifts: q * zz == p * z + cs[label] + p ** (k + 1) * lift_digit')
    return (rr, zz, lift_digit)

def test(name, words):
    length = len(words[0])
    weight = words[0].count('1')
    require(all((len(w) == length and w.count('1') == weight for w in words)), "three_block_lifts: all((len(w) == length and w.count('1') == weight for w in words))")
    p, q = (3 ** weight, 2 ** length)
    cs = tuple(map(dep, words))
    require(p > q and all((c > 0 for c in cs)) and (cs[0] != cs[1]), 'three_block_lifts: p > q and all((c > 0 for c in cs)) and (cs[0] != cs[1])')
    print('LANGUAGE', name, 'blocks', words, 'P,Q,c', p, q, cs, flush=True)
    a = F(cs[1] - cs[0], cs[1] - cs[0])
    b = F(cs[0] - a * cs[0], q - p)
    require((a, b) == (1, 0), 'three_block_lifts: (a, b) == (1, 0)')
    print('CLOSED_ONE_STATE_FILTER', name, 'only positive slope', a, 'offset', b)
    rows = [(0, 0, 0, 0)]
    best = (0, None)
    for k in range(16):
        nxt = []
        for r, z, code, run in rows:
            for label in (0, 1):
                rr, zz, lift_digit = extend(r, z, k, label, p, q, cs)
                zr = run + 1 if lift_digit == 0 else 0
                cc = 2 * code + label
                if zr > best[0]:
                    best = (zr, (k + 1, rr, zz, f'{cc:0{k + 1}b}'))
                nxt.append((rr, zz, cc, zr))
        rows = nxt
    for r, z, code, run in rows:
        depth = 16
        while depth < 40:
            allowed = [e for e in (0, 1) if (p * z + cs[e]) % q == 0]
            require(len(allowed) <= 1, 'three_block_lifts: len(allowed) <= 1')
            if not allowed:
                break
            e = allowed[0]
            z = (p * z + cs[e]) // q
            code = 2 * code + e
            run += 1
            depth += 1
            if run > best[0]:
                best = (run, (depth, r, z, f'{code:0{depth}b}'))
    print('FIXED_LEAF_ZERO_LIFT_BEST', name, best, flush=True)
    if best[1]:
        depth, r, z, code = best[1]
        require(r >= 2 and iterate_z(r, ''.join((words[int(e)] for e in code))) == z, "three_block_lifts: r >= 2 and iterate_z(r, ''.join((words[int(e)] for e in code))) == z")
    for h in range(1, 6):
        for e in (0, 1):
            base = extend(0, 0, 0, e, p, q, cs)
            shifted = extend(0, q ** h, 0, e, p, q, cs)
            require(base[2] == shifted[2], 'three_block_lifts: base[2] == shifted[2]')
            require(shifted[1] - base[1] == p * q ** (h - 1), 'three_block_lifts: shifted[1] - base[1] == p * q ** (h - 1)')
            require((shifted[1] - base[1]) % q ** h != 0, 'three_block_lifts: (shifted[1] - base[1]) % q ** h != 0')
    for code in ('0', '1', '01', '001011'):
        a = p ** len(code)
        bb = q ** len(code)
        e = 0
        for k, label in enumerate(code):
            e = p * e + cs[int(label)] * q ** k
        require(F(-e, a - bb) < 0, 'three_block_lifts: F(-e, a - bb) < 0')
        r = z = 0
        for k, label in enumerate(code * 24):
            r, z, _ = extend(r, z, k, int(label), p, q, cs)
            if (k + 1) % len(code) == 0:
                numerator = (a - bb) * r + e
                require(numerator % q ** (k + 1) == 0 and numerator >= q ** (k + 1), 'three_block_lifts: numerator % q ** (k + 1) == 0 and numerator >= q ** (k + 1)')
    print('PERIODIC_AND_PRECISION_CHECKS', name, 'pass', flush=True)

def main():
    test('GE_bin', ('1101110', '1110110'))
    test('B_9_8', ('110', '101'))
    test('B_2187_2048', ('11110111000', '11110110100'))
    print('ALL BLOCK TESTS PASS. All three unrestricted positive exclusions remain open.')
if __name__ == '__main__':
    main()
