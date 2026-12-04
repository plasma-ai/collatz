"""Complete incoming-run decoders with cutoffs derived from the original source."""
from functools import lru_cache
from arithmetic import require, step, replay, vp, trajectory
from heads import root


def ceilings(original):
    H = original.bit_length()
    H1 = (3 ** H).bit_length()
    H2 = (3 ** (H1 + 1)).bit_length()
    return (H, H1, H2)

def two_run_head(y, original):
    require(y > 1 and y % 3 and (original > 2), 'y > 1 and y % 3 and (original > 2)')
    H, H1, H2 = ceilings(original)
    best = None
    if y < original:
        return {'head': y, 'word': '', 'p': 0, 'q': 0, 'r': 0, 's': 0}
    ys = y
    for s in range(H2 + 1):
        if ys >= 2 ** H2:
            break
        a, p = root(ys)
        if p and a < original and (best is None or a < best['head']):
            word = '1' * p + '0' * s
            replay(a, word, y)
            best = {'head': a, 'word': word, 'p': p, 'q': 0, 'r': 0, 's': s}
        t = vp(ys + 1, 3)
        for r in range(1, t + 1):
            v = 2 ** r * ((ys + 1) // 3 ** r) - 1
            if v <= 1 or v % 3 == 0:
                continue
            if v.bit_length() > H1:
                continue
            x = 2 * v
            for q in range(1, H1 + 1):
                if x >= 3 ** H:
                    break
                a, p = root(x)
                if p and a < original and (best is None or a < best['head']):
                    word = '1' * p + '0' * q + '1' * r + '0' * s
                    replay(a, word, y)
                    best = {'head': a, 'word': word, 'p': p, 'q': q, 'r': r, 's': s}
                x *= 2
        ys *= 2
    return best

def small_oracle():
    all_paths = {}
    for a in range(2, 160):
        if a % 3 == 0:
            continue
        x = a
        word = ''
        runs = 0
        prev = '0'
        for j in range(200):
            if x == 1:
                break
            bit = str(x % 2)
            if bit == '1' and prev == '0':
                runs += 1
            if runs > 2:
                break
            word += bit
            prev = bit
            x = step(x)
            all_paths.setdefault(x, []).append((a, word))
        else:
            raise AssertionError(('oracle cap', a))
    checked = 0
    for n in [7, 11, 31, 67, 91, 127, 159]:
        for y in sorted(all_paths):
            if y < n or y > 6 * n or y % 3 == 0:
                continue
            real = [a for a, _ in all_paths[y] if a < n]
            expected = min(real) if real else None
            actual = two_run_head(y, n)
            require((actual['head'] if actual else None) == expected, (n, y, actual, expected))
            checked += 1
    return checked

@lru_cache(maxsize=None)
def tail_two(y, n):
    return two_run_head(y, n)

def three_run_head(y, n):
    base = tail_two(y, n)
    if base is not None:
        return {'head': base['head'], 'word': base['word'], 'blocks': 2}
    H, H1, H2 = ceilings(n)
    peak_two = 3 ** (H1 + 1)
    peak_three = 3 ** (H2 + 1)
    ys = y
    for s in range(peak_three.bit_length() + 1):
        if ys >= peak_three:
            break
        t = vp(ys + 1, 3)
        for r in range(1, t + 1):
            v = 2 ** r * ((ys + 1) // 3 ** r) - 1
            if not 1 < v < peak_two or v % 3 == 0:
                continue
            prefix = tail_two(v, n)
            if prefix is None:
                continue
            word = prefix['word'] + '1' * r + '0' * s
            replay(prefix['head'], word, y)
            return {'head': prefix['head'], 'word': word, 'blocks': 3, 'cut': v, 'prefix': prefix, 'r': r, 's': s}
        ys *= 2
    return None

@lru_cache(maxsize=None)
def peak(n, r):
    if r == 0:
        return n - 1
    return 3 ** peak(n, r - 1).bit_length() - 1

@lru_cache(maxsize=None)
def incoming(y, n, r):
    if y < n:
        return (y, '')
    if r == 0 or y > peak(n, r):
        return None
    if r == 2:
        got = two_run_head(y, n)
        return None if got is None else (got['head'], got['word'])
    ys = y
    while ys <= peak(n, r):
        s = (ys // y).bit_length() - 1
        t = vp(ys + 1, 3)
        for p in range(1, t + 1):
            v = 2 ** p * ((ys + 1) // 3 ** p) - 1
            if not 1 < v <= peak(n, r - 1) or v % 3 == 0:
                continue
            prev = incoming(v, n, r - 1)
            if prev is not None:
                a, word = prev
                full = word + '1' * p + '0' * s
                replay(a, full, y)
                return (a, full)
        ys *= 2
    return None

def oracle():
    paths = {}
    for a in range(2, 128):
        if a % 3 == 0:
            continue
        x = a
        runs = 0
        old = '0'
        for bit in trajectory(a):
            if bit == '1' and old == '0':
                runs += 1
            if runs > 4:
                break
            old = bit
            x = step(x)
            paths.setdefault(x, []).append((a, runs))
    count = 0
    for n in [7, 31, 127]:
        for y, pairs in paths.items():
            if not n <= y <= 6 * n or y % 3 == 0:
                continue
            for r in [1, 3, 4]:
                expected = any((a < n and k <= r for a, k in pairs))
                got = incoming(y, n, r)
                require((got is not None) == expected, (n, y, r, got, expected))
                count += 1
    return count
