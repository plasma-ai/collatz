from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
import json
from collections import Counter
from pathlib import Path
ROOT = OUT

def val(n, p):
    if not n > 0:
        raise AssertionError
    r = 0
    while n % p == 0:
        r += 1
        n //= p
    return r

def kap(n):
    r = val(n, 3)
    return 2 ** r * (n // 3 ** r)

def rho(n):
    return kap(n // 2 ** val(n, 2) + 1)

def odd_only(n):
    q = kap(n + 1)
    return q if q % 2 == 0 else None

def step(n):
    return (n // 2, 'E') if n % 2 == 0 else ((3 * n + 1) // 2, 'O')

def replay(n, word):
    for ch in word:
        if not (n % 2 == 0) == (ch == 'E'):
            raise AssertionError((n, ch, word))
        n = n // 2 if ch == 'E' else (3 * n + 1) // 2
    return n

def payment(n):
    q = odd_only(n)
    return min(rho(n), q) if q is not None else rho(n)
counts, classes = (Counter(), Counter())
examples = {}
unpaid = []
for R in range(2, 100001, 2):
    if R % 3 == 0:
        continue
    i, w = (val(R, 2), R // 2 ** val(R, 2))
    U = 3 ** i * w
    x, A, r, D = (U - 1, '', 0, -1)
    states = [x]
    minpayment = payment(x)
    counts['originals'] += 1
    for pos in range(100):
        x1, c1 = step(x)
        x2, c2 = step(x1)
        if pos >= 1 and c1 == c2:
            Cnum = 8 * D + 5 * 2 ** pos
            if Cnum % 3 ** r == 0:
                c = Cnum // 3 ** r
                Up = (U - c) // 9 if c1 == 'E' and U > c and ((U - c) % 9 == 0) else 0
                if c1 == 'O':
                    Up = 9 * U + c
                if Up > 0 and Up % 2 and (Up % 3 == 0):
                    counts['native_' + c1 * 2] += 1
                    alt = 'OO' if c1 == 'E' else 'EE'
                    if not replay(Up - 1, A + alt) == x2:
                        raise AssertionError
                    Q = kap(Up)
                    if Q < R:
                        counts['paying_' + c1 * 2] += 1
                        cls = (c1 * 2, A[-3:], i, 'fractional')
                        if c % 8 == 0:
                            a = c // 8
                            k = val(a, 3)
                            boundary = A[-3:]
                            if not boundary in ('EEE', 'EEO', 'OEE'):
                                raise AssertionError
                            target = {'EEE': -5, 'EEO': -3, 'OEE': -2}[boundary]
                            if not replay(-a - 1, A[:-3]) == target:
                                raise AssertionError
                            cls = (c1 * 2, boundary, 'k<i' if k < i else 'k=i' if k == i else 'k>i')
                        classes[str(cls)] += 1
                        before = min(minpayment, payment(x1))
                        through = min(before, payment(x2))
                        row = {'R': R, 'i': i, 'w': w, 'U': U, 'Uprime': Up, 'Q': Q, 'position': pos, 'A': A, 'original': c1 * 2, 'incoming': alt, 'c': c, 'state': x, 'middle': x1, 'meeting': x2, 'min_through_A': minpayment, 'min_before_meeting': before, 'min_through_meeting': through}
                        examples.setdefault(str(cls), row)
                        if before >= R:
                            counts['unpaid_before_meeting'] += 1
                            unpaid.append(row)
                        if through >= R:
                            counts['unpaid_through_meeting'] += 1
                            (ROOT / 'new_unpaid.json').write_text(json.dumps(row, indent=2) + '\n')
                            print('NEW', json.dumps(row), flush=True)
                            break
        if c1 == 'O':
            D = 3 * D + 2 ** pos
            r += 1
        A += c1
        x = x1
        states.append(x)
        minpayment = min(minpayment, payment(x))
    else:
        continue
    break
result = {'rank_bound': 100000, 'clock_bound': 100, 'counts': dict(counts), 'classes': dict(classes), 'examples': examples, 'unpaid_before_meeting': unpaid[:30]}
(ROOT / 'adjacent_probe.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
