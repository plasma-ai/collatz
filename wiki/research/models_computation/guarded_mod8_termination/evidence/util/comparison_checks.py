"""Exact diagnostic checks for the natural comparison attack.

These checks falsify the untruncated TLS, exercise a killed middle component,
and check controls and a genuine finite matched segment. They do not verify
the quantified comparison theorem or any SAT/DRAT statement.
"""
from fractions import Fraction
from itertools import product
from matched_family import T, V_both, segment
import random

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def matmul(a, b):
    return tuple((tuple((sum((x * y for x, y in zip(row, col))) for col in zip(*b))) for row in a))

def power_word(w, mats):
    a = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for b in w:
        a = matmul(a, mats[b])
    return a

def run_square(w):
    return sum((len(x) ** 2 for x in ''.join(w).split('1')))

def main():
    n0 = ((1, 1, 1), (0, 1, 2), (0, 0, 1))
    n1 = ((1, 0, 0), (0, 0, 0), (0, 0, 1))
    mats = {'0': n0, '1': n1}
    checked = 0
    for length in range(11):
        total = 0
        for digits in product('01', repeat=length):
            value = power_word(digits, mats)[0][2]
            require(value == run_square(digits), 'value == run_square(digits)')
            detour = sum((1 if j == i + 1 else 2 for i in range(length) for j in range(i + 1, length + 1) if all((b == '0' for b in digits[i:j]))))
            require(value == detour, 'value == detour')
            require(all((power_word(digits, mats)[i][i] in (0, 1) for i in range(3))), 'all((power_word(digits, mats)[i][i] in (0, 1) for i in range(3)))')
            total += value
            checked += 1
        expected = Fraction(3 * length, 2) - 2 + Fraction(2, 2 ** length)
        require(Fraction(total, 2 ** length) == expected, 'Fraction(total, 2 ** length) == expected')
    print('zero-run matrix, detour identity and exact expectation:', checked, 'words')
    require(T(5) == 8, 'T(5) == 8')
    require(run_square(bin(5)[3:]) == 1, 'run_square(bin(5)[3:]) == 1')
    require(run_square(bin(8)[3:]) == 9, 'run_square(bin(8)[3:]) == 9')
    require(all((n % 3 for n in (5, 8))), 'all((n % 3 for n in (5, 8)))')
    print('diagnostic is not a weak-descent counterexample: V(5)=1 < V(8)=9')
    residues = [n for n in range(24) if n % 2 and n % 8 != 7 and n % 3]
    require(residues == [1, 5, 11, 13, 17, 19], 'residues == [1, 5, 11, 13, 17, 19]')
    require(sorted((n % 3 for n in residues)) == [1, 1, 1, 2, 2, 2], 'sorted((n % 3 for n in residues)) == [1, 1, 1, 2, 2, 2]')
    require({T(n) % 3 for n in residues} == {2}, '{T(n) % 3 for n in residues} == {2}')
    print('odd guarded input residues are balanced mod 3; all images are 2 mod 3')
    w5 = {0: '00', 1: '01', 2: '11'}
    carry_cases = 0
    patterns = set()
    for q in range(16):
        for bit in (0, 1):
            for carry in range(3):
                lower = w5[carry][::-1] + '00'
                pattern = f'{q:04b}' + str(bit) + lower
                require(len(pattern) == 9, 'len(pattern) == 9')
                patterns.add(pattern)
                require(int('1' + pattern[:4], 2) % 16 == q, "int('1' + pattern[:4], 2) % 16 == q")
                for incoming in range(3):
                    got = incoming
                    for digit in lower[::-1]:
                        got = (3 * int(digit) + got) // 2
                    require(got == carry, 'got == carry')
                    carry_cases += 1
    require(len(patterns) == 96, 'len(patterns) == 96')
    print('all 96 labelled A-rule forcing words:', carry_cases, 'carry tests')
    for a, b, cycle in ((3, -1, [5, 7, 10]), (5, 1, [17, 43, 108, 54, 27, 68, 34])):
        parity = ''.join((str(n % 2) for n in cycle))
        for i, n in enumerate(cycle):
            nxt = n // 2 if n % 2 == 0 else (a * n + b) // 2
            require(nxt == cycle[(i + 1) % len(cycle)], 'nxt == cycle[(i + 1) % len(cycle)]')
        require('111' not in parity * 3, "'111' not in parity * 3")
        print('cycle control preserved:', a, b, cycle, 'parities', parity)
    rng = random.Random(19)
    found = None
    for trial in range(32):
        sigma, x0, x1, m = segment(32, rng, s=24)
        if x0 % 3 == 0:
            continue
        x = x0
        for parity in sigma:
            require(x % 2 == int(parity), 'x % 2 == int(parity)')
            require(x % 3 != 0, 'x % 3 != 0')
            y = x
            for _ in range(5):
                require(y % 8 != 7, 'y % 8 != 7')
                y = T(y)
            x = T(x)
        require(x == x1, 'x == x1')
        endpoint = x1
        for _ in range(5):
            require(endpoint % 8 != 7, 'endpoint % 8 != 7')
            endpoint = T(endpoint)
        require(x0 % 2 ** 24 == x1 % 2 ** 24, 'x0 % 2 ** 24 == x1 % 2 ** 24')
        if V_both(x0) > 0 and V_both(x1) == 0:
            found = (trial, m, x0.bit_length(), x1.bit_length(), V_both(x0))
            break
    require(found == (6, 400, 1236, 1239, 308), 'found == (6, 400, 1236, 1239, 308)')
    print('matched finite segment drops the naive global coefficient:', found)
    print('all diagnostics passed; no general theorem or termination certificate checked')
if __name__ == '__main__':
    main()
