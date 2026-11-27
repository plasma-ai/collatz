"""Finite reduced-word availability, trace decoding and native graph comparison."""

from collections import Counter
from functools import lru_cache
from itertools import combinations
from completion_common import F, gcd, ph, phases, numerator, primitive, canonical
from completion_common import decode_carry


def canonical(w):
    return min((w[i:] + w[:i] for i in range(len(w))))


@lru_cache(None)
def cell(k, a, m=3):
    out = []
    D = 2**a - m**k
    for cuts in combinations(range(1, a), k - 1):
        s = (0,) + cuts + (a,)
        w = tuple((s[i + 1] - s[i] for i in range(k)))
        if canonical(w) != w:
            continue
        n = numerator(w, m)
        q = abs(D) // gcd(n, abs(D))
        out.append((w, q, primitive(w)))
    return out


def raw_fold(w, m, b):
    K, A = (len(w), sum(w))
    d = gcd(K, A)
    k, a = (K // d, A // d)
    cs = [F(0)] * k
    s = 0
    for j, z in enumerate(w):
        q, r = divmod(k * s - a * j, k)
        cs[r] += F(2) ** q
        s += z
    cores, heights = ([], [])
    for c in cs:
        v = (c.numerator & -c.numerator).bit_length() - 1
        cores.append(c.numerator >> v)
        heights.append(v - c.denominator.bit_length() + 1)
    result = dict(cores=cores)
    if len(set(cores)) != 1:
        return result
    H = [heights[-a * j % k] + (a * j + k - 1) // k for j in range(k)]
    v = tuple((H[(j + 1) % k] - H[j] + (a if j == k - 1 else 0) for j in range(k)))
    result.update(word=v, positive=min(v) > 0)
    if min(v) > 0:
        q = phases(v, m, b)[0].denominator
        result.update(target_q=q, admitted=phases(w, m, b)[0].denominator % q == 0)
    return result


def analyze(w, m=3, b=1, refine=True):
    w = tuple(w)
    K, A = (len(w), sum(w))
    d = gcd(K, A)
    xs = phases(w, m, b)
    q = xs[0].denominator
    D = abs(2**A - m**K)
    result = dict(w=w, m=m, b=b, K=K, A=A, d=d, q=q, D=D)
    if d == 1:
        return result
    result["raw_fold"] = raw_fold(w, m, b)
    _, starts, _ = ph.seeds(w, m, b)
    rows = []
    for div in range(2, d + 1):
        if d % div:
            continue
        k, a = (K // div, A // div)
        D0 = abs(2**a - m**k)
        available = [
            (v, qq // gcd(qq, abs(b)), per)
            for v, qq, per in cell(k, a, m)
            if q % (qq // gcd(qq, abs(b))) == 0 and per > 1
        ]
        row = dict(
            divisor=div,
            k=k,
            a=a,
            D0=D0,
            available=len(available),
            available_words=[v for v, _, _ in available],
        )
        balanced = []
        for root in range(K):
            wr = w[root:] + w[:root]
            blocks = tuple((wr[j * k : (j + 1) * k] for j in range(div)))
            if any((sum(v) != a for v in blocks)):
                continue
            C = tuple((numerator(v, m) for v in blocks))
            B = F(sum(C), div)
            decoded = []
            for e in (-1, 0, 1):
                z = B + (2**a - m**k) * e
                v = decode_carry(z, k, a, m)
                if v is None:
                    continue
                qt = phases(v, m, b)[0].denominator
                decoded.append(dict(e=e, v=v, q=qt, admitted=q % qt == 0))
            balanced.append(dict(root=root, C=C, B=str(B), decoded=decoded))
        row["balanced"] = balanced
        row["seed_count"] = len(starts.get(k, {}))
        if refine and k in starts:
            r = ph.refine_graph(starts[k], k, m, b, (K, max(xs)), None)
            row["refine"] = dict(
                visited=r["visited"], counts=r["counts"], hits=r["hits"]
            )
            row["same_cell_hits"] = sum(
                (sum(h["word"]) == a and h["period"] == k for h in r["hits"])
            )
        rows.append(row)
    result["reduced"] = rows
    return result


def summary(rows):
    totals = Counter()
    for r in rows:
        totals["sources"] += 1
        if r["d"] == 1:
            totals["coprime"] += 1
            continue
        totals["reducible"] += 1
        raw = r["raw_fold"]
        totals["raw_equal_cores"] += int("word" in raw)
        totals["raw_positive"] += int(raw.get("positive", False))
        totals["raw_admitted"] += int(raw.get("admitted", False))
        rr = r["reduced"]
        avail = any((z["available"] for z in rr))
        totals["target_cell_available"] += avail
        balanced = any((z["balanced"] for z in rr))
        totals["balanced"] += balanced
        decoded = [hit for z in rr for bl in z["balanced"] for hit in bl["decoded"]]
        totals["trace_decodes"] += bool(decoded)
        totals["trace_admitted"] += any((hit["admitted"] for hit in decoded))
        totals["trace_available_miss"] += (
            avail and balanced and (not any((hit["admitted"] for hit in decoded)))
        )
        hits = [h for z in rr for h in z.get("refine", {}).get("hits", [])]
        totals["refine_any_cell"] += bool(hits)
        totals["refine_original_cell"] += any((z.get("same_cell_hits", 0) for z in rr))
        totals["refine_available_miss"] += avail and (not hits)
        totals["refine_without_original_cell"] += not avail and bool(hits)
    return dict(totals)
