"""Exact one-prefix returns, forcing-59 control, and the bounded single-normal-two repair test."""
from common import require

def run():
    from fractions import Fraction as Q
    from common import source, primitive, v2
    total = 0
    heights = []
    examples = []
    for H in range(3, 257):
        B = 2 ** H
        c = B - 1
        found = []
        for n in range(2, H):
            u = c * pow(3 ** n, -1, B) % B
            r = c - 2 ** n * u
            if not (r > 0 and 3 * r < c):
                continue
            require(u % 2 and v2(c - r) == n and (v2(r + 1) == n), 'u % 2 and v2(c - r) == n and (v2(r + 1) == n)')
            delta = 3 ** n * u - c
            require(delta > 0, 'delta > 0')
            ell = 1 + v2(delta)
            s = delta // 2 ** (ell - 1)
            require(ell > H and s % 2 and (s > 0), 'ell > H and s % 2 and (s > 0)')
            require(s < Q(3, 2) ** n <= 2 ** n - 1 <= r, 's < Q(3, 2) ** n <= 2 ** n - 1 <= r')
            W = r
            for j in range(n):
                aa = v2(3 * W - c)
                require(aa == (ell if j == n - 1 else 1), 'aa == (ell if j == n - 1 else 1)')
                W = (3 * W - c) // 2 ** aa
                if j == n - 1:
                    W = -W
            require(W == s and s < r and (3 * s < c), 'W == s and s < r and (3 * s < c)')
            found.append((r, s, n, ell))
            total += 1
        if found:
            heights.append(H)
        if H in (5, 7, 11, 13, 31, 37, 39, 43):
            examples.append((H, found))
    print('all possible one-prefix crossing returns through H=256:', total, 'heights with returns:', len(heights))
    selected = dict(examples)
    require(selected[5] == [(3,1,2,6)] and selected[11] == [(227,1,2,12)] and selected[31] == [(26512143,1,4,34)] and selected[37] == [], 'accepted all-one return witnesses')
    print('selected exact returns (H; r,s,n,ell):', examples)
    H = 2
    k = 59
    al = [1, 1, 3]
    rev = {2}
    word, sgn, xs, ys, D, M = source(al, rev, H)
    vals = [Q(k * x, D * M) for x in xs + ys]
    require(primitive(word), 'primitive(word)')
    require(all((x.denominator == 1 and x > 0 and int(x) % 2 for x in vals)), 'all((x.denominator == 1 and x > 0 and int(x) % 2 for x in vals))')
    B = 2 ** H
    c = B - 1
    W = 57
    history = [W]
    for i, aa in enumerate(al):
        require(v2(3 * W - k * c) == aa, 'v2(3 * W - k * c) == aa')
        W = (3 * W - k * c) // 2 ** aa
        if i in rev:
            W = -W
        history.append(W)
    require(history == [57, -3, -93, 57], 'history == [57, -3, -93, 57]')
    require(0 < 3 * 57 < k * c and v2(k * c - 57) == 3 > H, '0 < 3 * 57 < k * c and v2(k * c - 57) == 3 > H')
    print('general forcing control:', {'forcing': k, 'source_word': word, 'all_source_phases': [int(x) for x in vals], 'unreduced_difference_path': history, 'seed_returns_equal': True})
    counter = []
    returns = 0
    for H in range(3, 19):
        c = 2 ** H - 1
        for r in range(1, (c - 1) // 3 + 1, 2):
            W = r
            prefix = []
            defects = 0
            seen = set()
            while W not in seen:
                seen.add(W)
                val = 3 * W - c
                if val == 0:
                    break
                aa = v2(val)
                W = val // 2 ** aa
                if aa > H:
                    s = -W
                    returns += 1
                    if defects == 1 and (s >= r or 3 * s >= c):
                        counter.append((H, r, s, tuple(prefix) + (aa,)))
                    break
                if aa not in (1, 2):
                    break
                defects += aa - 1
                if defects > 1:
                    break
                prefix.append(aa)
        if counter:
            break
    print('single-normal-2 repair test: returns', returns, 'nondecrease/large examples', counter[:5])
    special = []
    tested = 0
    for H in range(3, 129):
        c = 2 ** H - 1
        for n in range(3, 3 * H):
            modulus = 2 ** (n + H + 1)
            inv = pow(3 ** n, -1, modulus)
            for m in range(1, min(H, n)):
                num = 3 ** n + 2 ** m * 3 ** (n - m) - 2 ** (n + 1)
                r = c * num * inv % modulus
                tested += 1
                if not 0 < 3 * r < c:
                    continue
                delta = c * num - 3 ** n * r
                if delta <= 0:
                    continue
                ell = v2(delta) - n
                s = delta // 2 ** (n + ell)
                require(ell > H and s > 0 and s % 2, 'ell > H and s > 0 and s % 2')
                al = [1] * (n - 1) + [ell]
                al[m - 1] = 2
                W = r
                for i, aa in enumerate(al):
                    require(v2(3 * W - c) == aa, 'v2(3 * W - c) == aa')
                    W = (3 * W - c) // 2 ** aa
                    if i == n - 1:
                        W = -W
                require(W == s, 'W == s')
                special.append((H, r, s, n, m, ell))
                if s >= r or 3 * s >= c:
                    print('single-2 exact repair counterexample:', special[-1], flush=True)
                    print('word:', al, flush=True)
                    break
            else:
                continue
            break
        else:
            continue
        break
    print('single-2 constrained-source tests:', tested, 'actual returns:', len(special), 'nondecrease/large returns:', [v for v in special if v[2] >= v[1] or 3 * v[2] >= 2 ** v[0] - 1])
    require(total == 55 and len(heights) == 54, 'complete one-prefix window')
    require(tested == 1739262 and len(special) == 13, 'complete single-two window')
    require(not counter and all((v[2] < v[1] and 3 * v[2] < 2 ** v[0] - 1 for v in special)), 'bounded defect repair remains decreasing')
