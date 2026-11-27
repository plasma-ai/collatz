"""A natural-number height rank for rapid parameter growth and exact slow-drift failures."""
import json
from pathlib import Path
from core import H, J, terminal_source, replay, native_replay, affine

def rank(A, m):
    ell = (A + 144).bit_length() - 1
    return max(0, ell - 24 * m + 24)

def check():
    if not 3 ** 1020 < 2 ** 1617:
        raise ValueError('3 ** 1020 < 2 ** 1617')
    good = []
    for start, count, extra in ((1, 12, 0), (31, 8, 0), (63, 8, 0), (64, 8, 0), (127, 5, 0), (8, 5, 7)):
        exponents = [start]
        for _ in range(count):
            m = exponents[-1]
            exponents.append(m + (m + 62) // 63 + extra)
        word = ''.join((J * m + H for m in exponents))
        A, b = terminal_source(word)
        tops = replay(A, word)
        endpoint, native = native_replay(A, word)
        if not endpoint == b:
            raise ValueError('endpoint == b')
        at = 0
        values = []
        for m in exponents:
            values.append(rank(tops[at], m))
            at += len(J) * m + len(H)
        if not all((x > y for x, y in zip(values, values[1:]))):
            raise ValueError('all((x > y for x, y in zip(values, values[1:])))')
        good.append(dict(exponents=exponents, A=A, b=b, ranks=values, native_clock=native))
    failures = []
    for m in (64, 67, 80, 128):
        word = J * m + H + J * (m + 1) + H
        A, b = terminal_source(word)
        tops = replay(A, word)
        B = tops[len(J) * m + len(H)]
        failures.append(dict(m=m, next_m=m + 1, A=A, B=B, b=b, source_rank=rank(A, m), next_rank=rank(B, m + 1)))
    if not any((x['source_rank'] <= x['next_rank'] for x in failures)):
        raise ValueError("any((x['source_rank'] <= x['next_rank'] for x in failures))")
    quadratic = []
    for m in (32, 64, 128):
        A, b = terminal_source(J * m)
        quadratic.append(dict(m=m, A=A, bits=A.bit_length(), ell_minus_m_squared=(A + 144).bit_length() - 1 - m * m))
    if not all((x['ell_minus_m_squared'] < 0 for x in quadratic)):
        raise ValueError("all((x['ell_minus_m_squared'] < 0 for x in quadratic))")
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(rapid=good, additive_failures=failures, quadratic_failures=quadratic), indent=2) + '\n')
    print('rapid-change families', len(good), 'additive rank pairs', [(x['m'], x['source_rank'], x['next_rank']) for x in failures])
if __name__ == '__main__':
    check()
