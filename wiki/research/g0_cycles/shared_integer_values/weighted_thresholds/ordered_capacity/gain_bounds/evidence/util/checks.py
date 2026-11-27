"""Literal controls, exact rational witnesses and ordinary reset paths."""

from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path

from .common import actual_cycle, all_record_exposures, cycle, need, numerator, path, records, valuation

P, C, QA = 531441, 607537, 131072
R, S, QB = 59049, 70025, 65536
D = P-QA
EA = [2,1,2,1,2,3,1,3,1,1,2,1]
FA = [1,1,1,1,1,2,2,1,1,1,1,1]
FB = [1,1,1,1,2,2,1,2,1,1]
STARTS = (3,7,27,31,97,703,9663,77671,837799,670617279)


def model():
    source = Path(__file__).resolve().parents[3] / 'evidence/util/model.py'
    spec = spec_from_file_location('gain_bounds_ordered_model', source)
    need(spec is not None and spec.loader is not None, 'local ordered model')
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def record_controls():
    m = model()
    word = [1]*3+[2]*7
    need(records(word) == [0,8,9], 'nonunique records')
    need(min(cycle(word)) == Q(155129,72023), 'nonunique-record domain')
    all_record_exposures(word)
    controls = [(3,1,1),(3,5,19),(3,5,23),(3,5,187),(3,5,347),
                (3,59,217),(3,3949,461),(3,7,5),
                (3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]
    for multiplier, offset, seed in controls:
        values, word = actual_cycle(seed, multiplier, offset)
        denominator = (1 << sum(word))-multiplier**len(word)
        need(values[0]*denominator == offset*numerator(word,multiplier),
             'literal control fixed point')
        if multiplier != 3 or offset < 0:
            if offset < 0:
                need(denominator < 0, 'negative forcing contraction boundary')
            continue
        q = denominator//gcd(denominator,numerator(word))
        need(q == offset, 'primitive offset correspondence')
        rows = all_record_exposures(word, offset)
        need(all(max(v) <= 1 for _,v in rows.values()), 'native offset control flatness')
        if offset in (5,59):
            need(min(values) > offset, 'eligible unit normalization')
            data = m.prepare(word)
            t = data['budget']-1
            need(not m.scan(data,t,t)['feasible'], 'unit normalization rejected')
            data = m.prepare(word,offset=offset)
            t = data['budget']-1
            need(m.scan(data,t,t)['feasible'], 'literal integer offset accepted')
    _, original = actual_cycle(461,3,3949)
    need(len(original) == 109 and original[-1] == 7, 'mixed-zone recipe')
    repaired = original[:-1]+[3]
    vals = cycle(repaired)
    need(sum(repaired) == 178 and min(vals) == Q(
        531865566030536578903929198398240281470218948414904671,
        372979709475904035560796092370400572394089198190354861), 'repaired exact minimum')
    rows = all_record_exposures(repaired)
    counts = [(r,sum(v > 1 for v in ratios[:-1])) for r,(_,ratios) in rows.items()]
    need(counts == [(0,2),(1,4),(2,5),(18,7),(90,0),(91,0),(101,0),(102,0),(106,1)],
         'mixed record zones in eligible domain')
    short = [1]*31+[2]*44+[1]+[2]*2
    vals = sorted(cycle(short))
    need(10 < vals[0] < 11 and all(v >= 2*j+5 for j,v in enumerate(vals)),
         'short mixed-source rank bounds')
    need(Q(3**78,1 << 124)**6 > Q(3,159), 'short product bound')
    need(min(v-u for u,v in zip(vals,vals[1:])) < 2, 'short missing odd-gap hypothesis')
    rows = all_record_exposures(short)
    need(list(rows) == [0,75] and max(rows[0][1]) > 1 >= max(rows[75][1]),
         'short record optimization witness')
    word = [1]*127+[2]*179
    values = cycle(word)
    ordered = sorted(values)
    need(values[0] == ordered[0] and 1956 < ordered[0] < 1957, '306 minimum')
    gap = min(v-u for u,v in zip(ordered,ordered[1:]))
    need(213 < gap < 214, '306 sorted gaps')
    need(all(v >= 2*j+5 for j,v in enumerate(ordered)), '306 rank minorants')
    need(all(v.denominator > 1 for v in values), '306 nonintegrality')
    need(Q(3**306,1 << 485)**6 > Q(3,615), '306 defect bound')
    rows = all_record_exposures(word)
    need(list(rows) == [0] and rows[0][0] == 18, '306 unique record and depth')
    need(sum(v > 1 for v in rows[0][1][:-1]) == 141, '306 unforced count')
    need(2*10**10 < max(rows[0][1]) < 3*10**10, '306 large exposure')
    need(Q(3,2)**127 > 6*values[0]**3, 'rational one-run gain failure')
    data = m.prepare(word)
    need(not m.scan(data,18,18)['feasible'], '306 is not an ordered assignment')
    q = 6613603775
    values, word = actual_cycle(1,3,q)
    need(word == [1]*5+[37] and values ==
         [1,3306801889,8267004721,15707308969,26867765341,43608449899],
         'source-only offset counterexample')
    need(Q(3,2)**5 > 6, 'offset source bound fails')
    rho = Q(3**6,1 << 42)
    need(Q(q*6,3)/(1-rho) == Q(8796093022208,665), 'offset native height')
    need(all(max(v) <= 1 for _,v in all_record_exposures(word,q).values()),
         'own-height offset supplier survives')
    need(Q(9,16)**6 < Q(3,7), 'offset seven violates unit product bound')


def ordinary_sources():
    for start in STARTS:
        value, steps, runs = start, 0, 0
        gain = Q(1)
        in_ascent = False
        first_run = total_ascents = 0
        while value != 1:
            need(steps < 10000, 'ordinary trajectory must reach one within declared bound')
            raw = 3*value+1
            e = valuation(raw)
            if e == 1:
                total_ascents += 1
                if not in_ascent:
                    runs += 1
                if runs == 1:
                    first_run += 1
            in_ascent = e == 1
            value = raw >> e
            gain *= Q(3,1 << e)
            steps += 1
            need(gain <= 6*start*start, 'all-time source exclusion until one')
            if runs <= 2:
                need(gain <= start*start, 'two-run stronger rational consequence')
            if first_run and total_ascents <= 3*first_run:
                need(gain < start*start, 'first-run-dominant consequence')
        need(value == 1, 'exact terminal source')


def clock_resets():
    need(numerator(FB+EA) == P*S+C*QB and sum(FB+EA) == 33,
         'single-coordinate reset composition')
    need(numerator(FA+EA) == C*(P+QA) and sum(FA+EA) == 34,
         'single-coordinate repetition composition')
    constant = D*S+(QB-R)*C
    need(constant == 31976931744 and valuation(constant) == 5, 'reset identity constant')
    for t in (35,53,87,151):
        modulus = 1 << (t+1)
        z0 = ((1 << t)-C)*pow(D,-1,modulus) % modulus
        z3 = S*pow(QB,-1,R) % R
        z = z0+modulus*((z3-z0)*pow(modulus,-1,R) % R)
        while QB*z <= S:
            z += modulus*R
        y, rem = divmod(QB*z-S,R)
        need(rem == 0, 'ordinary reset source')
        endpoint, rem = divmod(P*z+C,QA)
        need(rem == 0, 'ordinary reset endpoint')
        values, gain, peak = path(y,FB+EA)
        need(values[-1] == endpoint and gain == Q(3**22,1 << 33) > 1,
             'literal expanding reset')
        need(valuation(D*y+C) == 5 and valuation(D*z+C) == t and
             valuation(D*endpoint+C) == t-17, 'same clock reset')
        need(peak <= 6*y*y, 'reset does not refute source bound')
    for k in range(1,5):
        modulus = 1 << (34*k+1)
        y = -C*pow(D,-1,modulus) % modulus
        values, gain, peak = path(y,(FA+EA)*k)
        need((D*y+C) % (2*(QA**2)**k) == 0, 'repeated-block divisibility')
        need(gain == Q(P,QA)**(2*k) and valuation(D*y+C)-valuation(D*values[-1]+C) == 34*k,
             'repeated-block gain and clock')
        need(peak <= 6*y*y, 'repetition source bound first test')
    def budget(n):
        return (n+1)*Q(3,2)**(2*(valuation(n+1)-1))
    need((3*41+1)//4 == 31 and valuation(3*41+1) == 2, 'literal pointwise failure')
    need(budget(41) == 42 and Q(3,4)*budget(31)/budget(41) == Q(6561,448) > 1,
         'pointwise budget refutation')
