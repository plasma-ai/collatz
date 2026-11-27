from support import require

"""First test of combining the two distinct field norms by their gcd."""
from depth_audit import OUT, sp, z, words, depths, poly, S
from math import gcd
import json
out = {'tested': 0, 'extra_place_collisions': [], 'gcd_bound_failures': [], 'repaired_by_gcd': [], 'counts': {'single_beta': 0, 'single_alpha': 0, 'gcd_strict': 0}, 'native_cycles': []}
for K in range(2, 10):
    for A in range(K + 1, 2 * K):
        if gcd(A, K) != 1 or 2 ** A <= 3 ** K:
            continue
        for w in words(A, K):
            if w != min((w[j:] + w[:j] for j in range(K))):
                continue
            wr, es = depths(w)
            D = 2 ** A - 3 ** K
            n2 = abs(int(sp.resultant(z ** K - 2, poly(es, K, 2), z)))
            n3 = abs(int(sp.resultant(z ** A - 3, poly(es, A, 3), z)))
            G = gcd(n2, n3)
            s = S(wr)
            rec = {'word': wr, 'D': D, 'S': s, 'N2': n2, 'N3': n3, 'G': G, 'gcd_D_G': gcd(D, G), 'gcd_D_S': gcd(D, s)}
            out['tested'] += 1
            out['counts']['single_beta'] += n2 < D
            out['counts']['single_alpha'] += n3 < D
            out['counts']['gcd_strict'] += G < D
            if n2 >= D and n3 >= D and (G < D) and (len(out['repaired_by_gcd']) < 8):
                out['repaired_by_gcd'].append(rec)
            if G >= D and len(out['gcd_bound_failures']) < 8:
                out['gcd_bound_failures'].append(rec)
            if gcd(D, G) != gcd(D, s) and len(out['extra_place_collisions']) < 8:
                out['extra_place_collisions'].append(rec)
for w, mu, c in [((1, 1, 1, 2, 1, 1, 4), 3, 1), ((1, 1, 5), 5, 1), ((1, 3, 3), 5, 1), ((1, 1, 3), 3, 5)]:
    wr, es = depths(w)
    A, K = (sum(wr), len(wr))
    D = 2 ** A - mu ** K
    n2 = abs(int(sp.resultant(z ** K - 2, poly(es, K, 2), z)))
    nm = abs(int(sp.resultant(z ** A - mu, poly(es, A, mu), z)))
    require(c ** K * n2 % D == 0 and c ** A * nm % D == 0, 'failed obligation: c ** K * n2 % D == 0 and c ** A * nm % D == 0')
    out['native_cycles'].append({'word': wr, 'mu': mu, 'c': c, 'D': D, 'N2': n2, 'Nmu': nm, 'G_forced': gcd(c ** K * n2, c ** A * nm)})
(OUT / 'cross_norms.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
