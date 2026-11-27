"""Exact finite checks supporting the stated mathematical proofs."""
from fractions import Fraction
from .boundary import source_path,need,fixed_case,N0,P

def run_checks():
    need(3 ** 100 * 5 ** 51 > 2 ** 100 * 11 ** 51, 'strict efficiency coefficient51/100')
    need(Fraction(11, 5) ** 4 > 6 and Fraction(11, 5) ** 2 > 3, 'entry constant cost')
    need(Fraction(11, 15) * Fraction(22, 25) * Fraction(33, 35) > Fraction(1, 2), 'small-anchor losses')
    need(Fraction(13, 81) + Fraction(1, 16) < Fraction(1, 2), 'carry half-margin')
    need(3 ** 100 > 2 ** 151 and 3 ** 10 < 2 ** 16, 'leading and excess exponents')
    count = 0
    for root in range(2, 129):
        if root in (5, 7, 10):
            continue
        k = next((k for k in range(20) if Fraction(11, 5) ** k > max(Fraction(6), Fraction(root - 1, 5))))
        stack = [(root, 0, 0, 0)]
        while stack:
            a, p, e, l = stack.pop()
            count += 1
            if root not in (2, 3, 4):
                need(a >= 6, 'large-anchor ancestor floor')
            need(100 * (e + k) > 51 * p, 'all-word efficiency test')
            if l == 16:
                continue
            stack.append((2 * a, p, e + 1, l + 1))
            if a % 3 == 1:
                stack.append(((2 * a + 1) // 3, p + 1, e, l + 1))
    j = fixed_case()['j']
    N = N0 + P * j
    A = 2 * N // 3 + 2
    src = source_path(A, 256)
    need(all((c + 2 ** (s + 1) < 0 for s, (_, c, _) in enumerate(src))), 'all first256 shifted shadows negative')
    need(A - 256 >= 1000 * 257 and A >= 512, 'uniform large-source bounds')
    entries = []
    for s in [1, 4, 11, 18, 32]:
        odds, C, source = src[s - 1]
        B = C + 2 ** s
        modulus = 3 ** (s + 1)
        v = B * pow(2 ** s, -1, modulus) % modulus
        stack = [(v, 0, 0, 0, '')]
        states = 0
        leaves = 0
        cycles = []
        max_anchor = 0
        while stack:
            v, o, b, l, w = stack.pop()
            states += 1
            if l == s:
                need((B - b) % 3 ** o == 0, 'integer shadow after dyadic clearing')
                anchor = 1 - (B - b) // 3 ** o
                leaves += 1
                max_anchor = max(max_anchor, anchor)
                need(2 <= anchor < 13 * 3 ** s, 'uniform entry anchor bound')
                if anchor in (5, 7, 10):
                    need(anchor == 10 and o == odds and (w == source[::-1]), 'only actual backtracking enters the critical cycle')
                    cycles.append(dict(anchor=anchor, odd_count=o, word=w))
                continue
            mod = 3 ** (s + 1 - o)
            stack.append(((2 * v - 1) % mod, o, 2 * b + 3 ** o, l + 1, w + 'E'))
            if v % 3 == 0:
                stack.append((2 * v // 3 % (mod // 3), o + 1, 2 * b, l + 1, w + 'O'))
        entries.append(dict(s=s, states=states, leaves=leaves, max_anchor=max_anchor, cycle_entries=cycles))
    out = dict(j=j, N=N, A=A, ancestor_prefix_tests=count, entries=entries, all_passed=True, scope='Tests of the stated all-word theorem, not a replacement for its proof; exact source shadow sign through256 and complete inverse-entry enumerations at1,4,11,18,32.')
    return out
