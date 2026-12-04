"""Exact prefix-fibre and recentered-transfer tests on complete native sources; no forcing theorem."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from .checks import word_data, pattern_data, v2, check_certificate
from .inverse import candidates, decode

def need(condition, message):
    if not condition:
        raise ValueError(message)

def data(bits, p=3, offset=1):
    r, k = (0, 0)
    for t, b in enumerate(bits):
        if b == '1':
            r = p * r + offset * 2 ** t
            k += 1
    return (2 ** len(bits) - p ** k, r)

def primitive(bits):
    for a in range(1, len(bits) + 1):
        if len(bits) % a == 0 and bits == bits[:a] * (len(bits) // a):
            return bits[:a]
    raise AssertionError

@lru_cache(None)
def reverse_membership(n, k, r):
    """Last-one transfer; returns the unique word, or None."""
    if r < 0 or not 0 <= k <= n:
        return None
    if k == 0:
        return '0' * n if r == 0 else None
    if r % 3 == 0:
        return None
    hits = []
    for t in range(k - 1, n):
        delta = r - 2 ** t
        if delta < 0 or delta % 3:
            continue
        head = reverse_membership(t, k - 1, delta // 3)
        if head is not None:
            hits.append(head + '1' + '0' * (n - t - 1))
    need(len(hits) <= 1, 'len(hits) <= 1')
    return hits[0] if hits else None

def fibre_counts(word, p=3, offset=1, cap=12):
    D, rr = word_data(word, p, offset)
    W = primitive(''.join(('1' + '0' * (e - 1) for e in word)))
    A = len(W)
    zero = Counter()
    near = Counter()
    reduced = Counter()
    zero_weight = Counter()
    for n in range(1, cap + 1):
        for mask in range(2 ** n):
            u = ''.join((str(mask >> j & 1) for j in range(n)))
            du, ru = data(u, p, offset)
            N = du * rr[0] - D * ru
            if N == 0:
                zero[n] += 1
                need(n % A == 0 and u == W * (n // A), 'n % A == 0 and u == W * (n // A)')
                continue
            c = v2(N)
            if abs(N // 2 ** c) >= D:
                continue
            near[n] += 1
            if '1' not in u:
                zero_weight[n] += 1
                need(0 < Fraction((2 ** n - 1) * rr[0], D) < 1, '0 < Fraction((2 ** n - 1) * rr[0], D) < 1')
            if not u.startswith(W):
                reduced[n] += 1
            else:
                tail = u[A:]
                need(tail, 'tail')
                dt, rt = data(tail, p, offset)
                need(N == 2 ** A * (dt * rr[0] - D * rt), 'N == 2 ** A * (dt * rr[0] - D * rt)')
        need(zero[n] == int(n % A == 0), 'zero[n] == int(n % A == 0)')
        need(near[n] == reduced[n] + near[n - A], 'near[n] == reduced[n] + near[n - A]')
        positive = near[n] - zero_weight[n]
        reduced_positive = reduced[n] - zero_weight[n]
        need(positive == near[n - A] - zero_weight[n - A] + reduced_positive + zero_weight[n - A], 'positive == near[n - A] - zero_weight[n - A] + reduced_positive + zero_weight[n - A]')
    return dict(p=p, offset=offset, word=word, D=D, rho=rr, raw_D=2 ** sum(word) - p ** len(word), primitive_bits=W, cap=cap, zero=[zero[n] for n in range(1, cap + 1)], nonzero=[near[n] for n in range(1, cap + 1)], reduced=[reduced[n] for n in range(1, cap + 1)], zero_weight=[zero_weight[n] for n in range(1, cap + 1)])

def boundary(word, p=3, offset=1):
    need(word[-1] >= 2, 'word[-1] >= 2')
    D, rho = word_data(word, p, offset)
    W = ''.join(('1' + '0' * (e - 1) for e in word))
    t = W.rfind('1')
    need(W[t:t + 2] == '10', "W[t:t + 2] == '10'")
    u = W[:t] + '01' + W[t + 2:]
    dw, rw = data(W, p, offset)
    du, ru = data(u, p, offset)
    need(du == dw and rw * D == dw * rho[0], 'du == dw and rw * D == dw * rho[0]')
    need(ru - rw == offset * 2 ** t, 'ru - rw == offset * 2 ** t')
    N = du * rho[0] - D * ru
    need(N == -offset * D * 2 ** t, 'N == -offset * D * 2 ** t')
    need(Fraction(N, D * 2 ** v2(N)) == -offset, 'Fraction(N, D * 2 ** v2(N)) == -offset')
    row = [0] * len(word)
    row[0] -= p
    row[1 % len(word)] += 2 ** word[0]
    need(sum((a * b for a, b in zip(row, rho))) == offset * D, 'sum((a * b for a, b in zip(row, rho))) == offset * D')
    need(sum(row) % 2, 'sum(row) % 2')
    return dict(p=p, offset=offset, word=word, D=D, rho=rho, source_bits=W, swapped_bits=u, swapped_position=t, comparison_D=du, comparison_r=ru, N=N, residual=-offset, literal=[-a for a in row])

def recenter_failure():
    w = [1, 1, 1, 2, 3]
    u = '111001100100110101110110011010111'
    D, rho = word_data(w)
    du, r = data(u)
    x, c, q = (rho[0], 3, -3)
    records = []
    for _ in range(2):
        b = x % 2
        need(int(u[0]) == b, 'int(u[0]) == b')
        xr = (3 * x + D) // 2 if b else x // 2
        rr = (3 * r + du) // 2 if b else r // 2
        cr = c - 1
        rawq = 3 * q if b else q
        newq = (rawq + D) % (2 * D) - D
        h = (rawq - newq) // (2 * D)
        rnew = rr + 2 ** (cr + 1) * h
        decoded = decode(len(u), u.count('1'), rnew, [3 ** k for k in range(34)])
        need(du * xr - D * rnew == 2 ** cr * newq, 'du * xr - D * rnew == 2 ** cr * newq')
        records.append(dict(source_rho=x, next_rho=xr, old_q=q, raw_q=rawq, centered_q=newq, c=cr, h=h, rotated_r=rr, recentered_r=rnew, decoded=decoded, r_mod_3=rnew % 3))
        if decoded is None:
            need(rnew == 206873857743 and rnew % 3 == 0, 'rnew == 206873857743 and rnew % 3 == 0')
            break
        x, c, q, r, u = (xr, cr, newq, rnew, decoded)
    hits = list(candidates(w, 33, [3 ** k for k in range(34)]))
    need([(z['rot'], z['k'], z['c'], z['q']) for z in hits] == [(0, 20, 3, -3), (1, 20, 2, -9)], "[(z['rot'], z['k'], z['c'], z['q']) for z in hits] == [(0, 20, 3, -3), (1, 20, 2, -9)]")
    return dict(steps=records, all_reduced_at_n33=hits)

def padded_family(word, bits, cap=24):
    D, rho = word_data(word)
    n, k, A, K = (len(bits), bits.count('1'), sum(word), len(word))
    du, r = data(bits)
    N = du * rho[0] - D * r
    c = v2(N)
    q = N // 2 ** c
    powers = [3 ** j for j in range(k + K * cap + 1)]
    records = []
    previous = None
    for t in range(cap + 1):
        nn, kk = (n + t * A, k + t * K)
        dd = 2 ** nn - 3 ** kk
        a = dd * rho[0] * pow(2 ** c, -1, D) % D
        need(a, 'a')
        qq = a if a % 2 else a - D
        rr = (dd * rho[0] - 2 ** c * qq) // D
        uu = decode(nn, kk, rr, powers)
        need(qq == (3 ** (K * t) * q + D) % (2 * D) - D, 'qq == (3 ** (K * t) * q + D) % (2 * D) - D')
        if previous is not None:
            oldn, oldq, oldr = previous
            h = (3 ** K * oldq - qq) // (2 * D)
            need(rr == 3 ** K * oldr + 2 ** oldn * rho[0] + 2 ** (c + 1) * h, 'rr == 3 ** K * oldr + 2 ** oldn * rho[0] + 2 ** (c + 1) * h')
        records.append(dict(t=t, n=nn, k=kk, c=c, q=qq, r_mod_3=rr % 3, success=uu is not None))
        previous = (nn, qq, rr)
    need([r['t'] for r in records if r['success']] == [0], "[r['t'] for r in records if r['success']] == [0]")
    need(all((r['r_mod_3'] == 0 for r in records if r['t'] % 3 == 1)), "all((r['r_mod_3'] == 0 for r in records if r['t'] % 3 == 1))")
    return dict(word=word, bits=bits, cap=cap, records=records, scope='Finite t<=24; t=1 mod 3 rejected for all t by modular proof.')

def verify_transfer():
    subjects = [(3, 1, [1, 1, 1, 2, 3]), (3, 1, [1, 1, 1, 3, 2]), (3, 1, [1, 1, 3]), (3, 1, [1, 2, 2]), (3, 1, [1, 1, 1, 1, 7]), (3, -1, [1, 2]), (3, -1, [1, 1, 1, 2, 1, 1, 4]), (5, 1, [1, 1, 5]), (5, 1, [1, 3, 3]), (3, 1, [2])]
    counts = [fibre_counts(w, p, c) for p, c, w in subjects]
    boundaries = [boundary(w * rep, p, c) for p, c, w in subjects for rep in (1, 2, 4)]
    for p, c, w in subjects[5:]:
        for rep in (2, 4):
            rec = fibre_counts(w * rep, p, c)
            need(not any(rec['nonzero']), "not any(rec['nonzero'])")
            counts.append(rec)
    for n in range(1, 8):
        powers = [3 ** k for k in range(n + 1)]
        for k in range(n + 1):
            bound = 2 ** (n - k) * (3 ** k - 2 ** k)
            for r in range(bound + 1):
                need(reverse_membership(n, k, r) == decode(n, k, r, powers), 'reverse_membership(n, k, r) == decode(n, k, r, powers)')
    w = [1, 1, 1, 1, 7]
    W = ''.join(('1' + '0' * (e - 1) for e in w))
    tail = check_certificate(w, W + '0')
    need(tail['n'] == 12 and tail['valuation'] == 11, "tail['n'] == 12 and tail['valuation'] == 11")
    need(tail['normalized_residual'] == '211/1805', "tail['normalized_residual'] == '211/1805'")
    padded = [padded_family([1, 1, 1, 2, 3], '111001100100110101110110011010111'), padded_family([1, 1, 1, 3, 2], '11110011011101001110100111001110011110010010111101')]
    need(len(counts) == 20, 'complete fibre subject domain')
    need(len(boundaries) == 30, 'complete boundary subject domain')
    need(len(padded) == 2, 'both padded source families')
