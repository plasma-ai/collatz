"""Source-only nonlinear order-statistic profile test. Exact author experiment.

No target profile is an input. All real coefficients of every tested span
are covered by normalized power pivots, with native integrality checked.
"""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from math import gcd
from pathlib import Path
import argparse
import json
import time

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def require(test, message):
    if not test:
        raise RuntimeError(message)


def source(word, g=3, sign=1):
    a, rho = 0, 0
    for e in word:
        rho = g * rho + (1 << a)
        a += e
    d = (1 << a) - g ** len(word)
    xs = [Fraction(sign * rho, d)]
    for e in word:
        xs.append((g * xs[-1] + sign) / (1 << e))
    require(xs.pop() == xs[0], 'source closure')
    require(min(xs) > 0, 'positive source')
    phase = min(range(len(xs)), key=xs.__getitem__)
    word = word[phase:] + word[:phase]
    xs = xs[phase:] + xs[:phase]
    c = sign * xs[0].denominator
    return word, [int(x * abs(c)) for x in xs], c, d


def charge(word, z, g):
    return [(1 << e) * z[(i + 1) % len(z)] - g * z[i]
            for i, e in enumerate(word)]


def rotations(word, xs, c, g):
    result = []
    for r in range(len(word)):
        heights = [sum(word[(i + j) % len(word)] for j in range(r))
                   for i in range(len(word))]
        low = min(heights)
        heights = [h - low for h in heights]
        z = [xs[(i + r) % len(word)] << heights[i] for i in range(len(word))]
        require(charge(word, z, g) == [c << h for h in heights], 'rotation')
        result.append(z)
    return result


def inverse_numerator(rows):
    (a,b,c),(d,e,f),(g,h,i) = rows
    adj = [[e*i-f*h,c*h-b*i,b*f-c*e],
           [f*g-d*i,a*i-c*g,c*d-a*f],
           [d*h-e*g,b*g-a*h,a*e-b*d]]
    det = a*adj[0][0] + b*adj[1][0] + c*adj[2][0]
    if det < 0:
        det, adj = -det, [[-x for x in r] for r in adj]
    return det, adj


def power_height(value):
    return value.bit_length() - 1 if value > 0 and not value & (value - 1) else None


def shifted(values, power):
    return [Fraction(v) * (Fraction(2) ** power) for v in values]


def crossing_shifts(left,right):
    lo = min(Fraction(a,b) for a,b in zip(left,right))
    hi = max(Fraction(a,b) for a,b in zip(left,right))
    if lo == hi:
        return []
    lower,upper = 0,0
    while Fraction(2) ** lower >= lo:
        lower -= 1
    while Fraction(2) ** upper <= hi:
        upper += 1
    return [s for s in range(lower+1,upper) if lo < Fraction(2) ** s < hi]


def all_shift_menu(profiles):
    """Connected crossing graphs, isolated components, and the original span."""
    a,b,c = profiles
    ab,ac,bc = crossing_shifts(a,b),crossing_shifts(a,c),crossing_shifts(b,c)
    result = set()
    result.update((s,t) for s in ab for t in ac)
    result.update((s,s+v) for s in ab for v in bc)
    result.update((t-v,t) for t in ac for v in bc)
    for left,right,isolated,shifts in ((0,1,2,ab),(0,2,1,ac),(1,2,0,bc)):
        for s in shifts:
            offsets = [0,0,0]
            offsets[right] = s
            core = [shifted(profiles[j],offsets[j]) for j in (left,right)]
            for direction in (-1,1):
                q = 0
                while True:
                    zz = shifted(profiles[isolated],q)
                    if direction < 0:
                        separated = all(z < min(u,v) for z,u,v in zip(zz,*core))
                    else:
                        separated = all(z > max(u,v) for z,u,v in zip(zz,*core))
                    if separated:
                        break
                    q += direction
                offsets[isolated] = q
                result.add((offsets[1]-offsets[0],offsets[2]-offsets[0]))
    return [None,*sorted(result)]


def inspect(word, c, g, minimum, zs, det, hs, counts, hits, coeffs):
    k = len(word)
    f = [e + hs[(i + 1) % k] - hs[i] for i,e in enumerate(word)]
    if min(f) < 1:
        counts['illegal_height'] += 1
        return
    require(min(zs) > 0, 'positive inverse')
    require(charge(word, zs, g) == [det*c*(1 << h) for h in hs], 'charge identity')
    counts['legal_rational'] += 1
    if min(Fraction(z, det << h) for z,h in zip(zs,hs)) >= minimum:
        counts['not_smaller'] += 1
        return
    counts['strict_rational'] += 1
    if any(z % (det << h) for z,h in zip(zs,hs)):
        counts['native_admission_failure'] += 1
        return
    ys = [z // (det << h) for z,h in zip(zs,hs)]
    require(all(y % 2 == 1 for y in ys), 'native parity')
    require(charge(f, ys, g) == [c] * k, 'literal native cycle')
    counts['strict_native'] += 1
    div = det
    for v in coeffs:
        div = gcd(div, abs(v))
    hits.append({'height':hs, 'target_word':f, 'target_states':ys,
                 'minimum':min(ys), 'maximum':max(ys),
                 'coefficient_numerators':[v//div for v in coeffs],
                 'coefficient_denominator':det//div})


def pair(word,c,g,minimum,profiles):
    rows = list(zip(*(charge(word,z,g) for z in profiles)))
    cap, k = sum(word)-len(word), len(word)
    counts, hits, seen = Counter(), [], set()
    for i in range(k):
        a,b = rows[i]
        j = next((j for j,(d,e) in enumerate(rows) if a*e-b*d), None)
        if j is None:
            counts['rank_one'] += 1
            return counts, hits
        d,e = rows[j]
        det = a*e-b*d
        adj = [[e,-b],[-d,a]]
        if det < 0:
            det,adj = -det,[[-v for v in row] for row in adj]
        polys = [[sum(row[s]*adj[s][r] for s in range(2)) for r in range(2)] for row in rows]
        for t in range(cap+1):
            counts['normalized_pivots'] += 1
            hs = []
            for u,v in polys:
                value = u + (v << t)
                if value % det:
                    break
                h = power_height(value//det)
                if h is None or h > cap:
                    break
                hs.append(h)
            if len(hs) != k or tuple(hs) in seen:
                continue
            seen.add(tuple(hs))
            counts['power_profiles'] += 1
            coeffs = [c*(u+(v << t)) for u,v in adj]
            zs = [sum(v*z[j] for v,z in zip(coeffs,profiles)) for j in range(k)]
            inspect(word,c,g,minimum,zs,det,hs,counts,hits,coeffs)
    return counts,hits


def span(word,c,g,minimum,profiles):
    rows = list(zip(*(charge(word,z,g) for z in profiles)))
    k,cap = len(word),sum(word)-len(word)
    counts,hits,seen = Counter(),[],set()
    for i in range(k):
        pivot = None
        for j in range(k):
            if all(rows[i][0]*rows[j][s] == rows[j][0]*rows[i][s] for s in (1,2)):
                continue
            for l in range(k):
                det,adj = inverse_numerator([rows[i],rows[j],rows[l]])
                if det:
                    pivot = (j,l,det,adj)
                    break
            if pivot:
                break
        if pivot is None:
            for a,b in ((0,1),(0,2),(1,2)):
                if any(rows[t][a]*rows[u][b] != rows[u][a]*rows[t][b]
                       for t in range(k) for u in range(k)):
                    answer = pair(word,c,g,minimum,[profiles[a],profiles[b]])
                    answer[0]['rank_two'] += 1
                    return answer
            return Counter(rank_one=1),[]
        j,l,det,adj = pivot
        polys = []
        for row in rows:
            coeff = [sum(row[s]*adj[s][r] for s in range(3)) for r in range(3)]
            div = gcd(det, gcd(gcd(abs(coeff[0]),abs(coeff[1])),abs(coeff[2])))
            polys.append((*[v//div for v in coeff],det//div))
        # Early rejection uses restrictive rows first, without dropping any.
        polys.sort(key=lambda row: (row[3],sum(v != 0 for v in row[:3])), reverse=True)
        original_polys = [[sum(row[s]*adj[s][r] for s in range(3)) for r in range(3)] for row in rows]
        for h1,h2 in product(range(cap+1),repeat=2):
            counts['normalized_pivots'] += 1
            for a,b,d,den in polys:
                value = a+(b << h1)+(d << h2)
                if value <= 0 or value % den:
                    break
                v = value//den
                if v & (v-1) or v > 1 << cap:
                    break
            else:
                hs = [((a+(b << h1)+(d << h2))//det).bit_length()-1
                      for a,b,d in original_polys]
                if tuple(hs) in seen:
                    continue
                seen.add(tuple(hs))
                counts['power_profiles'] += 1
                coeffs = [c*(a+(b << h1)+(d << h2)) for a,b,d in adj]
                zs = [sum(v*z[j] for v,z in zip(coeffs,profiles)) for j in range(k)]
                inspect(word,c,g,minimum,zs,det,hs,counts,hits,coeffs)
    return counts,hits


def fixtures():
    data = json.loads((ASSETS/'profiles.json').read_text())
    result = [(r['name'],r['word'],r['multiplier'],1) for r in data]
    result += [('small11222',[1,1,2,2,2],3,1),('five13',[1,1,5],5,1)]
    return result


def run_fixture(name,word,g,sign,shift_cap,mode,family):
    word,xs,c,det = source(word,g,sign)
    profiles = rotations(word,xs,c,g)
    counts,hits,seen = Counter(),[],set()
    k = len(word)
    triples = ([(r,(r+1)%k,(r+2)%k) for r in range(k)] if family == 'consecutive'
               else [(0,r,s) for r,s in combinations(range(1,k),2)])
    for number,indices in enumerate(triples):
        base = [profiles[j] for j in indices]
        menu = (all_shift_menu(base) if shift_cap < 0 else
                list(product(range(-shift_cap,shift_cap+1),repeat=2)))
        for choice in menu:
            s,t = choice if choice is not None else (0,0)
            lo = min(0,s,t)
            shifted = [[z << (v-lo) for z in profiles[j]]
                       for j,v in zip(indices,(0,s,t))]
            if choice is None:
                selection = shifted
            elif mode == 'ordered':
                selection = [list(row) for row in zip(*(sorted(row) for row in zip(*shifted)))]
            elif mode == 'hinges':
                # One actual source plus two source-conditioned lower envelopes.
                selection = [shifted[0], [min(a,b) for a,b in zip(shifted[0],shifted[1])],
                             [min(a,b) for a,b in zip(shifted[0],shifted[2])]]
            else:
                selection = shifted
            # Normalize each column's common dyadic scale; same real span.
            for z in selection:
                power = min((v & -v).bit_length()-1 for v in z)
                for i in range(k):
                    z[i] >>= power
            sig = tuple(sorted(map(tuple,selection)))
            if sig in seen:
                continue
            seen.add(sig)
            tally,examples = span(word,c,g,min(xs),selection)
            counts.update(tally)
            counts['spans'] += 1
            for example in examples:
                hits.append({'rotations':indices,'relative_shifts':[0,s,t],**example})
        if number % 100 == 99:
            print(json.dumps({'progress':name,'triples_done':number+1,'counts':dict(counts)}),flush=True)
    return {'name':name,'word':word,'multiplier':g,'forcing':c,'determinant':det,
            'source_minimum':min(xs),'source_maximum':max(xs),'mode':mode,
            'shift_cap':shift_cap,'family':family,'counts':dict(counts),'successes':hits}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--shift-cap',type=int,default=1)
    parser.add_argument('--names',nargs='*')
    parser.add_argument('--mode',choices=['original','ordered','hinges'],default='ordered')
    parser.add_argument('--family',choices=['consecutive','rooted'],default='consecutive')
    args = parser.parse_args()
    rows = []
    start = time.monotonic()
    for fixture in fixtures():
        if args.names and fixture[0] not in args.names:
            continue
        row = run_fixture(*fixture,args.shift_cap,args.mode,args.family)
        rows.append(row)
        print(json.dumps({key:value for key,value in row.items() if key not in ('word','successes')}),flush=True)
        print(json.dumps({'elapsed_seconds':time.monotonic()-start,'hits':len(row['successes'])}),flush=True)
        (HERE/f'{args.mode}_{args.family}_{args.shift_cap}.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__ == '__main__':
    main()
