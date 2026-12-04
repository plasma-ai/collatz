from bootstrap import OUTPUT

"""Exact single-gap checks; all outputs are finite records, not tail bounds."""
from pathlib import Path
from itertools import combinations, product
from collections import Counter
import json
import random
import sys
import gmpy2 as g
from gmpy2 import mpz, mpq
import gap_source as sgr
HERE = Path(__file__).resolve().parent

def small_word(seed=0):
    rng = random.Random(seed)
    tau = [rng.randrange(2) for _ in range(10)]
    word = []
    for t in tau:
        word.extend((1, 1, 1, 1) if t else sgr.BLOCKS[rng.randrange(4)])
    word.append(5 + 2 * sum(tau))
    return (word, tau)

def v(n, p):
    return None if n == 0 else sgr.val(n, p)

def affine(w):
    P, B = (mpq(1), mpq(0))
    for e in w:
        P, B = (3 * P / (mpz(1) << e), (3 * B + 1) / (mpz(1) << e))
    return (P, B)

def invariant_audit():
    out = {'binary': None, 'ternary': None}
    corrected_checks = 0
    independent_identity_checks = 0
    for seed in range(10):
        word, tau = small_word(seed)
        src = sgr.literal(word)
        K, D = (src['K'], src['D'])
        variants = {}
        for j, t in enumerate(tau):
            if t:
                continue
            variants[j] = []
            for block in sgr.BLOCKS:
                ww = word[:]
                ww[4 * j:4 * j + 4] = block
                variants[j].append(sgr.literal(ww))
        for a, b in combinations(range(K), 2):
            T = {a: mpz(1), b: mpz(-1)}
            for l, f in ((a, b), (b, a)):
                r = sgr.sgr(src, T, l, f)
                if not r['A']:
                    continue
                s2, s3 = (sgr.val(r['A'], 2), sgr.val(r['A'], 3))
                W = [word[(f + i) % K] for i in range(K - r['steps'])]
                pW, bW = affine(W)
                betaW = bW * (mpz(1) << src['E'] - r['FG'])
                B0 = mpq(0)
                for m, c in T.items():
                    nu = (m - f) % K
                    pm, bm = affine(W[:nu])
                    Phi = sgr.esum(src, f, m) if m != f else 0
                    B0 += c * (mpz(3) ** (nu + r['steps']) * betaW / (mpz(1) << Phi) + D * bm)
                if not (B0 == r['B'] and B0.denominator == 1):
                    raise ArithmeticError('exact obligation at source line 71')
                independent_identity_checks += 1
                free = [j for j in variants if (4 * j - l) % K + 3 < r['steps']]
                if not free or not r['DT']:
                    continue
                first = min(free, key=lambda j: (4 * j - l) % K)
                last = max(free, key=lambda j: (4 * j - l) % K)
                S = sgr.esum(src, l, 4 * first) if 4 * first != l else 0
                d = r['steps'] - (4 * last - l) % K
                for name, p, j, oldcut, newcut in (('binary', 2, first, s2 + S + 5, s2 + S + 1), ('ternary', 3, last, s3 + d, s3 + d - 3)):
                    baseline = sgr.val(r['DT'], p)
                    vals = [v(sum((c * ss['n'][m] for m, c in T.items())), p) for ss in variants[j]]
                    if baseline < newcut:
                        if not len(set(vals)) == 1:
                            raise ArithmeticError(('corrected invariant fails', seed, T, l, f, p, vals))
                        corrected_checks += 1
                    if out[name] is None and baseline < oldcut and (len(set(vals)) > 1):
                        out[name] = dict(seed=seed, word=word, labels=[a, b], coefficients=[1, -1], gap=[l, f], block=j, vals=vals, baseline=baseline, oldcut=oldcut, newcut=newcut, A=str(r['A']), B=str(r['B']), DT=str(r['DT']), S=S, d=d)
        if seed >= 1 and all(out.values()):
            break
    if not all(out.values()):
        raise ArithmeticError('expected the old invariance tests to fail')
    return dict(counterexamples=out, corrected_checks=corrected_checks, independent_identity_checks=independent_identity_checks)

def recipes_and_joint():
    word = [1, 1, 1, 3] * 10 + [5]
    labels = [0, 1, 37, 40]
    nums = {m: [] for m in labels}
    recipes = set()
    height_sets = {m: set() for m in labels}
    gammas = []
    for choices in product(range(4), repeat=4):
        ww = word[:]
        for j, b in enumerate(choices):
            ww[4 * j:4 * j + 4] = sgr.BLOCKS[b]
        gam = mpz(0)
        exp = 0
        for e in ww[:16]:
            gam = 3 * gam + (mpz(1) << exp)
            exp += e
        gammas.append(gam)
        vv = word[:]
        for j, b in enumerate(choices, 1):
            vv[4 * j:4 * j + 4] = sgr.BLOCKS[b]
        src = sgr.literal(vv)
        for m in labels:
            nums[m].append(src['n'][m])
            height_sets[m].add(src['h'][m])
        C = sgr.canonical(src, (0, 37, 40))
        recipes.add(tuple(sorted(((m, int(c)) for m, c in C.items()))))
    for m in labels:
        if not 65 * max(nums[m]) <= 179 * min(nums[m]):
            raise ArithmeticError('exact obligation at source line 183')
        if not len(height_sets[m]) <= 3:
            raise ArithmeticError('exact obligation at source line 184')
    checks = 0
    for u in range(31):
        for v3 in range(18):
            B2 = {j for j in range(4) if 6 * j + 4 <= u}
            B3 = {j for j in range(4) if 16 - 4 * j <= v3}
            modulus = (mpz(1) << u) * mpz(3) ** v3
            buckets = Counter((int(x % modulus) for x in gammas))
            if not max(buckets.values()) <= 4 ** (4 - len(B2 | B3)):
                raise ArithmeticError('exact obligation at source line 192')
            checks += 1
    return dict(completions=256, joint_residue_thresholds=checks, height_sets={str(k): sorted(v) for k, v in height_sets.items()}, canonical_recipes=len(recipes), state_ratio_bound='179/65')
