"""Complete finite remainder through 63 for the repunit quotient lemma."""
from collections import defaultdict
import json
from affine_responses import need, HERE

def repunit_check(limit):
    groups = defaultdict(list)
    for d in range(2, limit + 1):
        for a in range(1, d):
            if d % a:
                continue
            q = ((1 << d) - 1) // ((1 << a) - 1)
            r = 0
            while q % 3 == 0:
                q //= 3
                r += 1
            groups[q].append((d, a, r))
    unequal = []
    max_delta = 0
    pairs = 0
    for unit, patterns in groups.items():
        for i, p in enumerate(patterns):
            for q in patterns[i + 1:]:
                pairs += 1
                max_delta = max(max_delta, abs(p[2] - q[2]))
                if p[0] != q[0]:
                    unequal.append((unit, p, q))
                    need(unit in (1, 7) and p[0] <= 6 and (q[0] <= 6), 'exact obligation: unit in (1, 7) and p[0] <= 6 and (q[0] <= 6)')
                else:
                    need(tuple(sorted((p[1], q[1]))) in ((1, 2), (3, 6)), 'exact obligation: tuple(sorted((p[1], q[1]))) in ((1, 2), (3, 6))')
    need(max_delta <= 2, 'exact obligation: max_delta <= 2')
    return dict(limit=limit, pairs=pairs, max_ternary_difference=max_delta, unequal=unequal)

if __name__ == '__main__':
    result=repunit_check(63)
    need(result['pairs']==42 and result['max_ternary_difference']==2,
         'full finite repunit remainder has the stated coverage')
    (HERE/'repunit_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
