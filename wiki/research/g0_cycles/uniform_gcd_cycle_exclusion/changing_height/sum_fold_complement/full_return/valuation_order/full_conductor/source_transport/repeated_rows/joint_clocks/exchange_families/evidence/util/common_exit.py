"""Target-height changed-forcing test of the first-common-exit obstruction."""
from paths import ASSETS, write_result
from pathlib import Path
from math import gcd
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exchange_parity import one, inspect, need
from one_defect import changed_map_controls


def main():
    rows = []
    templates = json.loads((ASSETS / 'common_exit_templates.json').read_text())
    for template in templates:
        H, J = template['H'], template['J']
        gamma = [1]*J + [H+1,H+4]
        n, k = len(gamma), 7
        rev = {r*n+J for r in range(k)} | {n-1,6*n-1}
        source = one(H,k,gamma,rev)
        need(source is not None, 'original primitive source')
        need(source['f'] == template['f'] and source['rank'] == template['rank']
             and source['source_pairs'][0] == template['first_pair'],
             'retained complete countercontrol forcing, rank and initial pair')
        diagnostics = inspect(source)
        c, t, a = (1 << H)-1, k*n, k*sum(gamma)
        d = diagnostics['escape_witnesses'][0]['d']
        diagnostics['actual_mean_denominator_divides_height'] = c % d == 0
        diagnostics['sum_guard_gcd'] = gcd((1 << H)+1, (1 << a)-3**t)
        diagnostics['difference_guard_gcd'] = gcd(c, (1 << a)+3**t)
        need(not diagnostics['actual_mean_denominator_divides_height'],
             'the changed-forcing countercontrol misses actual forcing-one height divisibility')
        rows.append(dict(source=source, diagnostics=diagnostics))
    # A retained single path, not an opening denominator-orbit census: its
    # high common reversal resets to a small seed at the actual height.
    d, H, seed = 127, 7, 7
    word = [1,1,2,5,1,1,1,2,1,3,1,1,1,2,3,2,1,1,3,10]
    z, path = seed, [seed]
    for j, alpha in enumerate(word):
        numerator = 3*z-d
        need(numerator % (1 << alpha) == 0 and (numerator >> alpha) % 2,
             'exact retained reset path')
        z = numerator // (1 << alpha)
        if j == len(word)-1:
            z = -z
        path.append(z)
    need(z == 1 and 3*z < d and z <= seed and ((1 << H)-1) % d == 0,
         'actual-height small common reset')
    sd_resets = []
    for height in (5,11,17,23,29,35):
        modulus = (1 << height)-1
        crossing = ((1 << height)-5)//9
        magnitude = ((1 << height)+1)//3
        need(crossing % 2 and 0 < 3*crossing < modulus,
             'the all-one-prefix family has an actual crossing seed')
        need(3*crossing-modulus == -2*magnitude and magnitude % 2
             and 3*magnitude+modulus == (1 << (height+1)),
             'exact word (1,H+1) resets at a common reversal')
        sd_resets.append(dict(H=height,d=modulus,seed=crossing,
                              magnitude=magnitude,word=[1,height+1],output=1))
    out = dict(controls=changed_map_controls(), rows=rows,
               actual_height_reset=dict(H=H,d=d,seed=seed,word=word,path=path,output=z),
               certified_sd_resets=sd_resets)
    write_result('common_exit.json', out)
    print(json.dumps(dict(controls=out['controls'], rows=[dict(H=r['source']['H'],
        J=len(r['source']['gamma'])-2, rank=r['source']['rank'],
        forcing_digits=len(str(r['source']['f'])), diagnostics=r['diagnostics']) for r in rows]),indent=2))

    return out


if __name__ == '__main__':
    main()
