"""Check the complete h50 terminal-tail partition and its optimum witness.

Default: all 332 starts, all 96 supports, incompatible basis, and fault
controls. Expected runtime below two seconds. No producer or scout code is
imported. The shared certified constants are the sole imported premise.
This format is separate from symbolic_prefix_certificates/1 and /2.
"""

import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ADAPTER = Path('collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/util/certified.py')
Q = 1 << 100


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integer(value):
    require(type(value) is str and value.isascii() and value.isdecimal(), 'nondecimal integer')
    require(str(int(value)) == value, 'noncanonical integer')
    return int(value)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'duplicate JSON key')
        result[key] = value
    return result


def constants():
    root = next(p for p in HERE.parents if (p / ADAPTER).is_file())
    path = root / ADAPTER
    spec = importlib.util.spec_from_file_location('_tail_constants', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    raw = module.constants()
    c = {k: int(raw[v]) for k, v in [('K', 'K'), ('A', 'A'), ('F', 'floor_T_prime'), ('L400', 'T_lo_2e400'), ('T220', 'T_lo_2e220')]}
    c['derivation_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    require(c['K'] - 172 >= 3000 and 2**271 < 3**171, 'legal-depth guards fail')
    require(3**33 < 2**53 < 3**34 and 2**20 * 3**33 < c['F'], 'uniform DIP bound fails')
    require(cutoff(c,31) == 11235040752160831571958 > c['F']+(1 << 55), 'h55 initial-ones bound fails')
    require(3**34 < 2**54 < 3**35 and 3**34+27*2**51 == 77475776669168265 < c['F'], 'h55 refined DIP bound fails')
    return c


def v2(x):
    require(x > 0, 'valuation requires positive input')
    return (x & -x).bit_length() - 1


def cutoff(c, z):
    q = 1 << 90
    numerator = c['L400'] * (3**z * (q+1) + (1 << z)*q)
    denominator = (1 << 400) * 3**z * (q+1)
    return (numerator+denominator-1)//denominator


def occupancy(a, m, lower, upper):
    return max(0, (upper-a)//(1 << m) - (lower-a)//(1 << m))


def geometry(c):
    floor, top = c['F'], c['F']+(1 << 50)
    starts, pinch = [], []
    for z in range(1, top.bit_length()+1):
        a, m = (1 << z)-1, z+1
        if a > top:
            break
        edge = cutoff(c, z)
        pinch.append({'z': z, 'cutoff': str(edge), 'occupancy': str(occupancy(a,m,floor,min(top,edge-1)))})
        lower = max(floor, edge-1)
        first = a+((lower-a)//(1 << m)+1)*(1 << m)
        starts.extend(range(first,top+1,1 << m))
    require(len(starts) == 332 and len(set(starts)) == 332, 'h50 census differs')
    require(sum(integer(p['occupancy']) for p in pinch)+len(starts) == 1 << 49, 'whole odd-slice accounting fails')
    return sorted(starts), pinch


def parameters(prefix, e):
    cumulative, offset, debt = 0, 0, 0
    for n, letter in enumerate([*prefix,e],1):
        offset = 3*offset+(1 << cumulative)
        cumulative += letter
        debt = 3*debt+(1 << cumulative)-(1 << n)
    numerator = Q*debt+((1 << (cumulative-n))-1)*(Q-1)*(1 << (n+1))
    return cumulative, offset, numerator


def passes(c, x, prefix, e, kind):
    cumulative, offset, numerator = parameters(prefix,e)
    n = len(prefix)+1
    if kind == 'dip':
        return ((1 << cumulative)-3**n)*x > offset
    require(kind == 'budget', 'unsupported certificate kind')
    return numerator*c['T220'] > 3**(n+1)*Q*((x << 220)-c['T220'])


def first_threshold(c, x):
    """Literal first-firing walk using normalized budget increments.

    At the first firing, find the least terminal exponent using integer
    thresholds from the expanded terminal-tail inequalities. The support
    checks above use the unexpanded recurrence instead.
    """
    y, cumulative, offset, debt, scaled_budget, power3 = x, 0, 0, 0, 0, 1
    for n in range(1,3001):
        numerator = 3*y+1
        letter = v2(numerator)
        previous_c, previous_debt = cumulative, debt
        increment = (((3*Q-2) << letter)-6*(Q-1))*(1 << cumulative)-(1 << n)
        require(increment >= 0, 'budget monotonicity failed')
        scaled_budget = 3*scaled_budget+increment
        offset = 3*offset+(1 << cumulative)
        cumulative += letter
        debt = 3*debt+(1 << cumulative)-(1 << n)
        power3 *= 3
        y = numerator >> letter
        if y >= x and scaled_budget*c['T220'] <= 3*power3*Q*((x << 220)-c['T220']):
            continue
        dip_rhs, dip_factor = power3*x+offset, (1 << previous_c)*x
        budget_rhs = 3*power3*Q*((x << 220)-c['T220'])-(3*Q*previous_debt-(3*Q-2)*(1 << n))*c['T220']
        budget_factor = (3*Q-2)*(1 << previous_c)*c['T220']
        for e in range(1,letter+1):
            if (1 << e)*dip_factor > dip_rhs or (1 << e)*budget_factor > budget_rhs:
                return previous_c+e,n
        raise ValueError('first firing has no admissible terminal threshold')
    raise ValueError('pointwise first firing exceeds cap')


def check(c, manifest):
    require(type(manifest) is dict and set(manifest) == {'format','h','floor','top','constants','pinch','objects','basis_offsets'}, 'manifest schema differs')
    require(manifest['format'] == 'terminal_tail_partition/1' and type(manifest['h']) is int and manifest['h'] == 50, 'unsupported format or height')
    require(manifest['floor'] == str(c['F']) and manifest['top'] == str(c['F']+(1 << 50)), 'wrong finite domain')
    require(manifest['constants'] == {k:str(v) for k,v in c.items()}, 'constants differ')
    starts, pinch = geometry(c)
    require(manifest['pinch'] == pinch, 'PINCH geometry differs')
    require(type(manifest['objects']) is list and len(manifest['objects']) <= 332, 'object cap or type fails')
    seen, letters, thresholds, singleton_count = set(),0,0,0
    for obj in manifest['objects']:
        require(type(obj) is dict and set(obj) == {'a','m','prefix','terminal_min','kind','lower_exclusive','upper_inclusive','occupancy'}, 'object schema differs')
        a,m = integer(obj['a']),obj['m']
        lower,upper = integer(obj['lower_exclusive']),integer(obj['upper_inclusive'])
        prefix,e = obj['prefix'],obj['terminal_min']
        require(type(m) is int and 1 <= m <= 10000 and 0 < a < 1 << m and a%2 == 1, 'bad residue')
        require(c['F'] <= lower < upper <= c['F']+(1 << 50), 'bad interval')
        require(type(prefix) is list and len(prefix) < 3000, 'bad prefix length')
        require(all(type(v) is int and 1 <= v <= 10000 for v in prefix) and type(e) is int and 1 <= e <= 10000, 'bad valuation parameter')
        require(m >= sum(prefix)+e, 'underforced tail')
        residue_y = a
        for letter in prefix:
            numerator = 3*residue_y+1
            require(v2(numerator) == letter, 'earlier word not forced')
            residue_y = numerator >> letter
        require((3*residue_y+1) % (1 << e) == 0, 'terminal tail not forced')
        members = [x for x in starts if lower < x <= upper and x % (1 << m) == a]
        require(len(members) == occupancy(a,m,lower,upper) == integer(obj['occupancy']) > 0, 'false occupancy or support outside candidates')
        require(not seen.intersection(members), 'overlap')
        require(passes(c,members[0] if obj['kind'] == 'dip' else members[-1],prefix,e,obj['kind']), 'extremal certificate fails')
        for x in members:
            y=x
            for letter in prefix:
                numerator=3*y+1
                require(v2(numerator) == letter, 'actual earlier word differs')
                y=numerator >> letter
            require(v2(3*y+1) >= e, 'actual terminal letter too small')
            require(passes(c,x,prefix,e,obj['kind']), 'member certificate fails')
        seen.update(members)
        letters += len(prefix)
        thresholds += 1
        singleton_count += len(members) == 1
    require(seen == set(starts), 'finite candidate omission')
    offsets=manifest['basis_offsets']
    require(type(offsets) is list and offsets, 'empty basis')
    values=[integer(o) for o in offsets]
    require(values == sorted(set(values)), 'basis not sorted and unique')
    basis=[c['F']+o for o in values]
    require(set(basis) <= seen, 'basis outside candidate domain')
    profiles=[first_threshold(c,x) for x in basis]
    for i,x in enumerate(basis):
        for j,y in enumerate(basis[:i]):
            require((x-y) % (1 << max(profiles[i][0],profiles[j][0])) != 0, 'compatible basis pair')
    require(thresholds == len(basis), 'object floor not attained')
    require(letters == sum(n-1 for _,n in profiles), 'prefix-letter floor not attained')
    require(letters+thresholds == sum(n for _,n in profiles), 'parameter floor not attained')
    return {'candidates':len(starts),'objects':thresholds,'exact_prefix_letters':letters,'terminal_thresholds':thresholds,'singletons':singleton_count,'residual':len(starts)-len(seen)}


def construct(c):
    """Bounded quadratic discovery on the 332-start h50 domain only."""
    starts,pinch=geometry(c)
    profiles={x:first_threshold(c,x) for x in starts}
    remaining=set(starts)
    basis,objects=[],[]
    while remaining:
        x=max(remaining,key=lambda y:(profiles[y][0],y))
        m,n=profiles[x]
        y=x
        prefix=[]
        for _ in range(n-1):
            numerator=3*y+1
            letter=v2(numerator)
            prefix.append(letter)
            y=numerator >> letter
        e=m-sum(prefix)
        kind='dip' if passes(c,x,prefix,e,'dip') else 'budget'
        require(passes(c,x,prefix,e,kind), 'representative not certified')
        group={y for y in remaining if (x-y) % (1 << m) == 0}
        remaining.difference_update(group)
        basis.append(x)
        a=x % (1 << m)
        lower,upper=max(c['F'],cutoff(c,v2(x+1))-1),max(group)
        if m >= 50:
            require(group == {x}, 'deep representative is not isolated')
            lower,upper=x-1,x
        for old in objects:
            if old['m'] >= m and integer(old['a']) % (1 << m) == a:
                old['lower_exclusive']=str(max(integer(old['lower_exclusive']),upper))
                require(integer(old['lower_exclusive']) < old['_representative'] <= integer(old['upper_inclusive']), 'trim removed a representative')
        objects.append({'a':str(a),'m':m,'prefix':prefix,'terminal_min':e,'kind':kind,'lower_exclusive':str(lower),'upper_inclusive':str(upper),'_representative':x})
    for obj in objects:
        obj.pop('_representative')
        obj['occupancy']=str(occupancy(integer(obj['a']),obj['m'],integer(obj['lower_exclusive']),integer(obj['upper_inclusive'])))
    return {'format':'terminal_tail_partition/1','h':50,'floor':str(c['F']),'top':str(c['F']+(1 << 50)),
            'constants':{k:str(v) for k,v in c.items()},'pinch':pinch,'objects':objects,'basis_offsets':[str(x-c['F']) for x in sorted(basis)]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--construct',type=Path,help='regenerate the bounded h50 product at this explicit path')
    args=parser.parse_args()
    c=constants()
    path=args.construct or HERE/'assets/tail_2e50.json'
    if args.construct:
        generated=construct(c)
        check(c,generated)
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(generated,separators=(',',':'))+'\n')
    manifest=json.loads(path.read_text(),object_pairs_hook=unique)
    result=check(c,manifest)
    require(result == {'candidates':332,'objects':96,'exact_prefix_letters':4420,'terminal_thresholds':96,'singletons':67,'residual':0}, 'retained optimum differs')
    mutations=[]
    bad=copy.deepcopy(manifest);bad['objects'].pop();mutations.append(('omit support',bad))
    bad=copy.deepcopy(manifest);bad['objects'].append(copy.deepcopy(bad['objects'][0]));mutations.append(('duplicate support',bad))
    bad=copy.deepcopy(manifest);bad['objects'][0]['terminal_min'] += 100;mutations.append(('false terminal bound',bad))
    bad=copy.deepcopy(manifest);bad['objects'][0]['m'] -= 1;mutations.append(('underforced tail',bad))
    bad=copy.deepcopy(manifest);bad['basis_offsets'].append(bad['basis_offsets'][0]);mutations.append(('duplicate basis',bad))
    bad=copy.deepcopy(manifest);bad['basis_offsets'].pop();mutations.append(('incomplete optimum witness',bad))
    for label,bad in mutations:
        try:
            check(c,bad)
        except ValueError:
            print('PASS reject '+label)
        else:
            raise ValueError('mutation survived: '+label)
    print(json.dumps(result,sort_keys=True))
    print('PASS complete h50 terminal-tail partition and matching lower bounds')


if __name__ == '__main__':
    main()
