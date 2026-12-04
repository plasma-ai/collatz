"""A whole-product cylinder with a close gap but no support-local strict form."""
import json
from itertools import combinations

from gmpy2 import mpq, mpz

from window_probe import OUTPUT, build, triangle, val, strip, need, lg
from response import Source


def main():
    src = Source()
    labs = [6, 22, 34, 40, 43, 50]
    vectors = {}
    for a, b in combinations(labs, 2):
        vectors[((a, 1), (b, -1))] = None
    for labels in combinations(labs, 3):
        st, vv, z, tri = src.form(labels)
        vectors[vv] = None
    forms = []
    for v in vectors:
        z = sum((c*src.n[t] for t, c in v), mpz(0))
        if z:
            forms.append((v, z, (val(z, 2), val(z, 3))))
    need(len(forms) == 35, 'fifteen pairs and twenty distinct original triangles')
    need(all(strip(z) >= src.D for v, z, br in forms), 'no strict local original value')
    maxima = [max(br[p] for v, z, br in forms) for p in (0, 1)]
    fixed = set(range(32)) | set(range(len(src.blocks)-9, len(src.blocks)))
    # This is 32 initial random blocks, 8 terminal random blocks, and closing.
    need(len(fixed) == 41, 'forty random blocks plus deterministic closing')
    for t in labs:
        bits, i = 0, t
        while bits < maxima[0]+1:
            need(src.at[i % src.K] in fixed, 'all required future parity blocks fixed')
            bits += src.w[i % src.K]
            i += 1
        for i in range(t-maxima[1]-1, t):
            need(src.at[i % src.K] in fixed, 'all required past ternary blocks fixed')
    first, second = src.form((22, 40, 43)), src.form((6, 34, 50))
    orientation = 1 if first[0] > second[0] else -1
    outside_z = src.n[16]-src.n[20]
    outside_branch = (val(outside_z, 2), val(outside_z, 3))
    for t in (16, 20):
        bits, i = 0, t
        while bits < outside_branch[0]+1:
            need(src.at[i % src.K] in fixed, 'outside witness future valuation fixed')
            bits += src.w[i % src.K]
            i += 1
        for i in range(t-outside_branch[1]-1, t):
            need(src.at[i % src.K] in fixed, 'outside witness past valuation fixed')
    extrema = []
    for choice in ('min', 'max'):
        word = list(src.w)
        for j, (a, b, kind) in enumerate(src.blocks):
            if j in fixed:
                continue
            if kind == 'c':
                word[a:b] = [1, 1, 1, 3] if choice == 'min' else [3, 1, 1, 1]
            elif kind == 'd':
                word[a:b] = [2, 4] if choice == 'min' else [4, 2]
        D, n, hs = build(word)
        need(D == src.D, 'same literal denominator and multiplier')
        need([hs[t] for t in labs] == [src.h[t] for t in labs], 'support heights fixed throughout cylinder')
        # Every pairwise mantissa order has the same sign at both endpoints.
        HH = max(src.h[t] for t in labs)
        for a, b in combinations(labs, 2):
            old = (src.n[a] << (HH-src.h[a]))-(src.n[b] << (HH-src.h[b]))
            new = (n[a] << (HH-hs[a]))-(n[b] << (HH-hs[b]))
            need(old*new > 0, 'normalized ordering fixed throughout cylinder')
        norms = []
        for v, z, br in forms:
            zz = sum((c*n[t] for t, c in v), mpz(0))
            need(z*zz > 0, 'local value sign fixed throughout cylinder')
            need((val(zz, 2), val(zz, 3)) == br, 'exact endpoint valuation agrees with cylinder argument')
            need(strip(zz) >= D, 'all local norms nonstrict at both real extrema')
            norms.append(mpq(strip(zz), D))
        z1 = sum((c*n[t] for t, c in first[1]), mpz(0))
        z2 = sum((c*n[t] for t, c in second[1]), mpz(0))
        gap = orientation*mpq(strip(z1)-strip(z2), D)
        need(0 < gap < 2, 'every completion gives the same distinct close gap orientation')
        zz = n[16]-n[20]
        need(zz*outside_z > 0 and (val(zz, 2), val(zz, 3)) == outside_branch,
             'outside strict witness sign and actual branch fixed')
        need(0 < strip(zz) < D, 'cylinder has a strict original pair outside the gap support')
        extrema.append(dict(choice=choice, gap=gap, local_min=min(norms)))
    gaplo = min(r['gap'] for r in extrema)
    gaphi = max(r['gap'] for r in extrema)
    localmin = min(r['local_min'] for r in extrema)
    # Short outward rational certificates, decided exactly.
    scale = 10**9
    import gmpy2 as g
    low = mpq(g.floor(gaplo*scale), scale)
    high = mpq(g.ceil(gaphi*scale), scale)
    floor_norm = int(g.floor(localmin))
    need(0 < low < high < 2 and floor_norm >= 1, 'short outward certificates')
    profile = src.profile(first, second, fixed)[0]
    global_profile = src.profile(first, second)[0]
    need(global_profile['response_coins'] == 0,
         'no usable response even with only the label blocks fixed')
    out = dict(K=src.K, E=src.E, input=src.seed, labels=labs, support_heights=[src.h[t] for t in labs],
               forms=len(forms), first=first[1], second=second[1], branches=profile['branches'],
               fixed_blocks=sorted(fixed), fixed_random_blocks=40,
               cylinder_probability_power2=-72, max_local_v2=maxima[0], max_local_v3=maxima[1],
               gap_orientation=orientation, close_gap_outward=[str(low), str(high)], all_local_norms_at_least=floor_norm,
               free_random_blocks=len(src.blocks)-len(fixed), response_coins=profile['response_coins'])
    out['outside_strict_pair'] = dict(labels=[16, 20], branch=outside_branch, all_completions=True)
    need(src.blocks[len(src.blocks)-9][2] == 'd', 'eight terminal random blocks have two choices')
    (OUTPUT/'local_certificate.json').write_text(json.dumps(out, indent=1))
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    main()
