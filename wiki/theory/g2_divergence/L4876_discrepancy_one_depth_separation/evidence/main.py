"""Finite replay of explicit formal words; infinite conclusions are in the proof."""

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise ValueError(message)


def envelope(word):
    result, run = [0] * (len(word) + 1), 0
    for t in range(len(word) - 1, -1, -1):
        run = run + 1 if word[t] == '1' else 0
        result[t] = max(3 * run, result[t + 1] - 2)
    return result


def check_words():
    u = v = ''
    blocks = []
    for j in range(9):
        r = 8 * 2**j
        start = len(u)
        require(start == 3 * r - 24, 'block start')
        u += '1' * (3 * r // 8) + '0' + '1' * (5 * r // 8) + '0' * (2 * r - 1)
        v += '1' * r + '0' * (2 * r)
        blocks.append((start, r))
    require(len(u) == len(v) == 12264, 'finite domain')
    discrepancy = 0
    for f, e in zip(map(int, u), map(int, v)):
        discrepancy += f - e
        require(discrepancy in (-1, 0), 'prefix weight difference')
    require(discrepancy == 0, 'final equal weights')
    du, dv = envelope(u), envelope(v)
    for start, r in blocks[:-1]:
        require(du[start + r + 1] == 0, 'input quiet cut')
        require(5 * min(dv[start:start + 3 * r]) >= 6 * r, 'output score bound')
    a, b, mismatch = 1, 2, None
    for t, (f, e) in enumerate(zip(map(int, u), map(int, v))):
        actual = (b + e) % 2
        if actual != f:
            mismatch = t, f, actual, e
            break
        an = a + actual - e
        k = actual + min(a, 0) - min(an, 0)
        b = (3**k * b + 3**max(-an, 0) * actual - 3**max(an, 0) * e) // 2
        a = an
    require(mismatch == (3, 0, 1, 1), 'first arithmetic mismatch')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        check_words()
        checker.check('nine formal block pairs and first arithmetic mismatch', True)
    except Exception as error:
        checker.check('nine formal block pairs and first arithmetic mismatch', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
