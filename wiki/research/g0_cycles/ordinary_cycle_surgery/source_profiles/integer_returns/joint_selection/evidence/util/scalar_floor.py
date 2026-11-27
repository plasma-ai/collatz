"""Author replay: native rank floor, integer carry window, height cutoff and controls.

This program uses exact integers and explicit failures, including under python -O.
It reads declared words, not cached success output. The finite minimum/word
eliminations are the complete domains used in the accompanying proof.
"""
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
CORPUS = HERE.parent.parent/'evidence/assets'
COUNT = 0


def check(condition, reason):
    global COUNT
    COUNT += 1
    if not condition:
        raise RuntimeError(reason)


def rho(word, multiplier=3):
    b = 0
    result = 0
    for j, e in enumerate(word):
        result += multiplier ** (len(word)-j-1) * 2 ** b
        b += e
    return result


def valuation(value):
    check(value != 0, 'valuation input nonzero')
    value = abs(value)
    return (value & -value).bit_length()-1


def walk(start, word, c, multiplier=3):
    values = []
    x = start
    for e in word:
        check(x % 2 == 1, 'odd path state')
        values.append(x)
        n = multiplier*x+c
        check(valuation(n) == e, 'literal exact exponent')
        x = n//2**e
    check(x % 2 == 1, 'odd terminal state')
    return values, x


def reconstruct(word, c, multiplier=3):
    d = 2**sum(word)-multiplier**len(word)
    n = c*rho(word, multiplier)
    check(d != 0 and n % d == 0, 'whole determinant admission')
    values, end = walk(n//d, word, c, multiplier)
    check(end == values[0], 'complete cycle seam')
    return values


def rank(word):
    return sum(word)-len(word), sum(e > 1 for e in word)


def native_floor(witness):
    c = witness['c']
    check(c == 14303, 'declared forcing')
    check(2**28 < 3**18, 'all rank at most ten periods have K below eighteen')
    cells = []
    exceptional = []
    for k in range(1, 18):
        for a in range(k+1, min(k+10, 2*k-1)+1):
            d = 2**a-3**k
            if d <= 0:
                continue
            g = gcd(c, d)
            cells.append((k, a, g))
            if g == 1:
                check((3*32+1)**k < 2**a*32**k,
                      'ordinary scaled minimum is strictly below thirty-two')
            else:
                exceptional.append((k, a, d, g))
    check(len(cells) == 34 and exceptional == [(17,27,5077565,14303)],
          'complete determinant gcd split')
    for start in range(3, 32, 2):
        x = start
        for k in range(1, 18):
            n = 3*x+1
            x = n//2**valuation(n)
            check(x != start, 'ordinary minimum never returns through seventeen odd rows')
    # Independent recursive high-cut enumeration. Each high letter spends at
    # least one of the ten excess twos; position zero must be high. All other
    # positions and every permitted positive excess are chosen recursively.
    counts = [0, 0, 0]
    zero_counts = [0, 0, 0]
    for target_mu in range(1, 4):
        def visit(pos, excess_left, high_left, word):
            left = 17-pos
            if high_left < 0 or high_left > left or excess_left < high_left:
                return
            if pos == 17:
                if excess_left or high_left:
                    return
                counts[target_mu-1] += 1
                if rho(word) % 355 == 0:
                    zero_counts[target_mu-1] += 1
                return
            if pos != 0:
                visit(pos+1, excess_left, high_left, word+[1])
            if high_left:
                for extra in range(1, excess_left-high_left+2):
                    visit(pos+1, excess_left-extra, high_left-1, word+[1+extra])
        visit(0, 10, target_mu, [])
    check(counts == [1,144,4320] and zero_counts == [0,0,0],
          'every lower-mu high-cut numerator fails the full native divisor')
    w = witness['source_word']
    xs = reconstruct(w, c)
    check(xs == witness['source_states'], 'declared complete source states')
    check(rank(w) == (10,4) and len(w) == 17, 'native primitive rank')
    check(len(set(w)) > 1, 'prime presented period is primitive')
    check(min(xs) == 629281 and min(xs) > 33*c, 'high minimum guard')
    check(5*sum(w) < 8*len(w), 'density below eight fifths')
    return xs


def cylinder_test(witness, xs):
    c = witness['c']
    i,j = witness['target_seed_pair']
    z = abs(xs[i]-xs[j])+c
    f = witness['target_word']
    ys, end = walk(z, f, c)
    check(z == witness['target_seed'] and ys == witness['target_states']
          and end == witness['target_end'], 'literal changed-clock path')
    check(min(ys+[end]) > c, 'every open path state stays above forcing')
    check(rank(f) == (9,8) < rank(witness['source_word']), 'original rank comparison')
    k,a = len(f),sum(f)
    d = 2**a-3**k
    modulus = 2**(a+1)
    numerator = rho(f)
    r = ((2**a-numerator)*pow(3**k,-1,modulus)) % modulus
    s = (3**k*r+numerator)//2**a
    h = (s-r)//2
    check((r,s,h) == (2944265,2518127,-213069), 'exact ordinary cylinder data')
    check((z-c*r) % modulus == 0, 'actual source seed pays this complete prefix')
    q = (z-c*r)//modulus
    check((d,numerator,q,c*h-d*q) == (2428309,175926077,-1255,1888),
          'full changed determinant and signed margin')
    check(end-z == 2*(c*h-d*q) == 3776 and 0 < end-z < 2*c,
          'strict nonzero native near return')
    check(gcd(c,d) == 1, 'new determinant is not supplied by native forcing')
    # The same exact cylinder at forcing one has no integer q in its strict
    # window. Check the only two integers that can minimize |h-d*q|.
    q0 = h//d
    check(all(abs(h-d*q1) >= 1 for q1 in (q0,q0+1)),
          'this ordinary cylinder has no strict near-return margin')
    check(d*r+modulus*h == numerator, 'cylinder and affine numerator agree')
    return {'D':d,'rho':numerator,'r':r,'s':s,'h':h,'q':q,'margin':c*h-d*q}


def primitive(word):
    for k in range(1,len(word)+1):
        if len(word) % k == 0 and word == word[:k]*(len(word)//k):
            return word[:k]
    raise RuntimeError('nonempty word has a primitive root')


def literal_lower_returns(start, c, source_rank):
    b,mu = source_rank
    x = start
    a = 0
    word = []
    found = []
    # For an exact return, positivity implies 2^a>3^k and a<=k+b.
    # This exact inequality gives a complete period bound, independent of a
    # conjectural finite trajectory cutoff or source phase count.
    k = 0
    while True:
        k += 1
        if 2**(k+b) <= 3**k:
            break
        n = 3*x+c
        e = valuation(n)
        check(e >= 1, 'actual odd-map exponent positive')
        x = n//2**e
        a += e
        word.append(e)
        if x <= c or a-k > b:
            break
        if x == start:
            p = primitive(word)
            if rank(p) < source_rank:
                found.append(p)
            break
    return found


def complete_dilation_tests(guards):
    expected = {'native19':13,'native187':351,'pole17':450,'failed_diagonal':392}
    result = {}
    for key, count in expected.items():
        w,c = guards[key]['word'],guards[key]['c']
        xs = reconstruct(w,c)
        b = rank(w)[0]
        seeds = set()
        for x in xs:
            delta = x-c
            check(delta > 0, 'dilation source above forcing')
            v = valuation(delta)
            for h in range(1-v,2*b):
                z = c+(delta*2**h if h >= 0 else delta//2**(-h))
                check(z > c and z % 2 == 1, 'legal complete low-height seed')
                seeds.add(z)
            # First excluded height. The prose proof handles every larger h.
            z = c+2**(2*b)*delta
            cur = z
            for _ in range(b):
                check(valuation(3*cur+c) == 2, 'initial two-run spends all rank budget')
                cur = (3*cur+c)//4
        check(len(seeds) == count, 'complete low-height seed count')
        for z in seeds:
            check(not literal_lower_returns(z,c,rank(w)),
                  'no literal lower primitive-rank dilation return')
        result[key] = len(seeds)
    return result


def required_guards(witness, guards):
    pole = guards['pole17']
    xs = reconstruct(pole['word'],pole['c'])
    row = witness['pole_difference_return']
    z = abs(xs[0]-xs[11])+pole['c']
    values,end = walk(z,row['word'],pole['c'])
    check(z == end == row['seed'] == 15889681, 'signed difference repairs pole return')
    check(min(values) > pole['c'] and rank(primitive(row['word'])) < rank(pole['word']),
          'pole strict primitive rank, without minimum claim')
    old = json.loads((CORPUS/'escape_flux_inputs.json').read_text())
    row = old['mixed_target']
    source = old['failed_diagonal']
    xs = reconstruct(source['word'],source['c'])
    i,j = row['phases']
    z = xs[i]+xs[j]-source['c']
    values,end = walk(z,row['word'],source['c'])
    check(values == row['states'] and end == z, 'required moving scalar target survives')
    check(rank(primitive(row['word'])) < rank(source['word']), 'mixed target has original rank descent')
    for multiplier,c,word,start in [
        (3,1,[2],1), (3,-1,[1,2],5),
        (3,-1,[1,1,1,2,1,1,4],17),
        (3,1,[1,2],-5), (3,1,[1,1,1,2,1,1,4],-17),
        (5,1,[1,1,5],13), (5,1,[1,3,3],17),
    ]:
        xs = reconstruct(word,c,multiplier)
        check(xs[0] == start, 'literal signed and multiplier control')
        check(not (multiplier == 3 and c == 1 and min(xs) > 1),
              'no known control meets a nontrivial ordinary source premise')


def long_source_test(witness):
    row = witness['long_near_return']
    w = row['source_word']
    c = 2**sum(w)-3**len(w)
    check((len(w),sum(w),gcd(c,rho(w))) == (306,485,1),
          'complete long source and native divisor')
    check(gcd(len(w),sum(w)) == 1, 'coprime counts force primitive source')
    xs = reconstruct(w,c)
    check(min(xs) > c, 'long source above forcing')
    kind,i,j = row['seed_kind']
    check((kind,i,j) == ('extrapolate',31,19), 'source-selected signed seed')
    z = 2*xs[i]-xs[j]
    f = row['target_word']
    values,end = walk(z,f,c)
    check(min(values+[end]) > c, 'entire long-control prefix above forcing')
    check((len(f),sum(f),rank(f)) == (29,46,(17,10)), 'changed-clock lower rank')
    check(rank(f) < rank(w) == (179,179), 'original primitive rank retained')
    delta = end-z
    check(delta == row['expected_error'] and 0 < delta < 2*c,
          'nonzero strict normalized near return on strong control')
    # Reconstruct the full shortcut period and all pair separations. A pass
    # cannot be inferred from checking only the two reported phases.
    bits,ys = [],[]
    for x,e in zip(xs,w):
        bits.append(1);ys.append(x);y=(3*x+c)//2
        for _ in range(e-1):
            bits.append(0);ys.append(y);y//=2
    n = len(bits)
    code = sum(bit<<i for i,bit in enumerate(bits))
    mask = (1<<n)-1
    codes = [((code>>i)|(code<<(n-i))) & mask for i in range(n)]
    minimum = None
    minimum_pair = None
    for i,x in enumerate(ys):
        for j in range(i+1,n):
            xor = codes[i]^codes[j]
            check(xor != 0, 'distinct primitive parity rotations')
            ell = (xor & -xor).bit_length()-1
            difference = abs(x-ys[j])
            check(difference % 2**ell == 0, 'complete source common-prefix divisibility')
            reduced = difference//2**ell
            if minimum is None or reduced < minimum:
                minimum,minimum_pair = reduced,[i,j,ell]
    check(minimum > c and minimum_pair == row['phase_pair'],
          'all old phase-pair tests survive on the long control')
    return {'source_counts':[306,485], 'target_counts':[29,46],
            'target_rank':[17,10], 'seed_kind':row['seed_kind'],
            'normalized_error':str(Fraction(delta,c)),
            'minimum_phase_separation':str(Fraction(minimum,c))}


def main():
    witness = json.loads((HERE/'assets/scalar_rank_floor_witness.json').read_text())
    guards = json.loads((CORPUS/'escape_flux_inputs.json').read_text())
    xs = native_floor(witness)
    cylinder = cylinder_test(witness,xs)
    dilations = complete_dilation_tests(guards)
    required_guards(witness,guards)
    long_control = long_source_test(witness)
    print(json.dumps({'checks':COUNT,'rank_floor':[10,4],
                      'native_source_minimum':min(xs),'cylinder':cylinder,
                      'complete_dilation_seeds':dilations,'long_control':long_control},indent=2))


if __name__ == '__main__':
    main()
