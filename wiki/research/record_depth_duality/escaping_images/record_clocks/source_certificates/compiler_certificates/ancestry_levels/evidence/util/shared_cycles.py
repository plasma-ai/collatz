"""Exact finite algorithms; failures remain active under Python -O."""

from math import gcd


def e9_cycles(D):
    known = set()
    cycles = []
    for start in range(5 * D, 7 * D + 1):
        if gcd(start, D) != 1 or start in known:
            continue
        m = start
        path, pos, bits = ([], {}, [])
        while 5 * D <= m <= 7 * D and m not in known and (m not in pos):
            options = [
                (e, (9 * m - (5 + 2 * e) * D) // 8)
                for e in (0, 1)
                if (9 * m - (5 + 2 * e) * D) % 8 == 0
            ]
            if not options:
                break
            if not len(options) == 1:
                raise ArithmeticError('len(options) == 1')
            pos[m] = len(path)
            path.append(m)
            e, m = options[0]
            bits.append(str(e))
        else:
            if m in pos:
                cyc = path[pos[m] :]
                code = ''.join(bits[pos[m] :])
                avoiding = '000' not in code * 3 and '111' not in code * 3
                cycles.append(dict(values=cyc, code=code, avoiding=avoiding))
        known.update(path)
        known.add(start)
    return cycles


def primitive(word):
    return all(
        (
            word != word[:d] * (len(word) // d)
            for d in range(1, len(word))
            if len(word) % d == 0
        )
    )
