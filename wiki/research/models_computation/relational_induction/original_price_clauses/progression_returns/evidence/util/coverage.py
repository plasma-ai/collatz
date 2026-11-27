"""Exact finite smaller-orbit bank, with a separate capped-search comparison."""
from collections import Counter
from .common import orbit, require

def back_search(v, avoid, n, cap, maxdepth):
    out = []
    stack = [(v, 0, 0, True)]
    while stack:
        w, L, k, first = stack.pop()
        if L > 0 and 0 < w < n:
            out.append((w, L, k))
            continue
        if L >= maxdepth:
            continue
        c = 2 * w
        if c <= cap and (not (first and c == avoid)):
            stack.append((c, L + 1, k, False))
        if w % 3 == 2:
            c = (2 * w - 1) // 3
            if c > 0 and (not (first and c == avoid)):
                stack.append((c, L + 1, k + 1, False))
    return out

def run(N):
    bank = {}
    counts = Counter()
    examples = {}
    hard = 0
    cmp = Counter()
    changed = []
    residual = []
    bounded_x = []
    head_j = []
    first_clock_zero = 0
    expanded = 0
    nonexpanding = []
    zero_examples = []
    for n in range(1, N):
        xs = orbit(n)
        if 1 not in xs:
            raise RuntimeError(('nonconvergent finite cycle', n))
        b = n.bit_length() - 1
        h = n - (1 << b)
        if n > 1 and n % 2 and all((x >= n for x in xs[1:b + 1])):
            require(len(xs) > b, 'len(xs) > b')
            hard += 1
            i = next((i for i, v in enumerate(xs) if v in bank))
            v = xs[i]
            sols = bank[v]
            minlen, minodd, mineven = sols
            if i == 0:
                first_clock_zero += 1
                if len(zero_examples) < 6:
                    zero_examples.append({'n': n, 'head': minlen[2], 'clock': minlen[0]})
            if v < n or 3 ** minlen[1] > 2 ** minlen[0]:
                expanded += 1
            else:
                nonexpanding.append({'n': n, 'i': i, 'word': minlen})
            k = sum((x % 2 for x in xs[:i]))
            hs = orbit(h)
            if i <= b:
                cat = 'W0' if minodd[1] <= k else 'W1'
                rec = None
            else:
                odd = [0]
                for x in xs[:i]:
                    odd.append(odd[-1] + x % 2)
                rec = None
                for i0 in range(b, i):
                    kk = odd[i] - odd[i0]
                    s = i - i0
                    if minodd[1] > kk:
                        continue
                    for j, y in enumerate(hs):
                        if (xs[i0] - y) % (1 << s) == 0:
                            rec = (i0, j, s, kk, (xs[i0] - y) // (1 << s))
                            break
                    if rec:
                        break
                cat = 'R' if rec else 'A' if mineven[0] - mineven[1] <= 1 else 'X'
                if rec:
                    head_j.append(rec[1])
            counts[cat] += 1
            row = {'n': n, 'h': h, 'b': b, 'i': i, 'v': v, 'short': minlen, 'minodd': minodd, 'mineven': mineven, 'cat': cat, 'recharge': rec}
            if len(examples.setdefault(cat, [])) < 10:
                examples[cat].append(row)
            if cat == 'X':
                residual.append(row)
            if v < n:
                bs = [(v, 0, 0)]
            else:
                bs = back_search(v, xs[i - 1], n, 64 * max(v, n), 3 * b + 12)
            if not bs:
                cmp['missed_earliest'] += 1
                if len(changed) < 20:
                    changed.append(row)
            else:
                cmp['same_earliest'] += 1
                if i > b:
                    bm, L, kp = min(bs, key=lambda s: (s[1], s[0]))
                    br = False
                    for i0 in range(b, i):
                        s = i - i0
                        kk = sum((x % 2 for x in xs[i0:i]))
                        if kp <= kk and any(((xs[i0] - y) % (1 << s) == 0 for y in hs)):
                            br = True
                            break
                    bc = 'R' if br else 'A' if any((L - K <= 1 for _, L, K in bs)) else 'X'
                    cmp[bc + '->' + cat] += 1
                    if bc == 'X':
                        bounded_x.append(row)
        odd = 0
        for j, v in enumerate(xs):
            row = (j, odd, n)
            if v not in bank:
                bank[v] = [row, row, row]
            else:
                old = bank[v]
                if (j, n) < (old[0][0], old[0][2]):
                    old[0] = row
                if (odd, j, n) < (old[1][1], old[1][0], old[1][2]):
                    old[1] = row
                if (j - odd, j, n) < (old[2][0] - old[2][1], old[2][0], old[2][2]):
                    old[2] = row
            odd += v % 2
    return {'N': N, 'hard': hard, 'classes': dict(counts), 'comparison': dict(cmp), 'first_clock_zero': first_clock_zero, 'zero_examples': zero_examples, 'expanded_grammar_pass': expanded, 'nonexpanding': nonexpanding, 'examples': examples, 'missed_examples': changed, 'X': residual, 'bounded_X': bounded_x}
