"""Exact affine, context and boundary certificates; no discovery logs required."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from tools.core.harness import Checker

CHECK = Checker(quiet=True)


def require(ok, message):
    if not CHECK.check(message, bool(ok)):
        raise RuntimeError(message)


def parity(x):
    require(x.denominator % 2 == 1, "non-2-adic-integral coefficient")
    return x.numerator % 2


def emit(state, word):
    lam, beta = state
    output = []
    for e in word:
        f = parity(lam * e + beta)
        new_lam = lam * F(3) ** (f - e)
        beta = (3**f * beta + f - new_lam * e) / 2
        lam = new_lam
        output.append(f)
    return (lam, beta), tuple(output)


def affine(word):
    lam, beta = F(1), F(0)
    for e in word:
        lam, beta = 3**e * lam / 2, (3**e * beta + e) / 2
    return lam, beta


def compose(a, b):
    return a[0] * b[0], a[0] * b[1] + a[1]


def check_universal():
    checked = 0
    for mu in (1, 5, 7, 11, 211, 739, 1159):
        for d in range(-4, 13):
            lam = F(mu) / F(3)**d
            state = (lam, lam - 1)
            require(emit(state, (1,)) == (state, (1,)), "O-fixed identity")
            target, out = emit(state, (1, 0))
            require(out == (1, 0), "O-fixed emits Z")
            require(target == (lam, (lam - 1) / 2), "ZO probe identity")
            require(-target[0] + target[1] == -(lam + 1) / 2, "probe at -1")
            checked += 1
    # The extra states in a finite closed set
    # need not disappear from the set, even though Z^2 synchronizes it to id.
    identity = (F(1), F(0))
    states = {identity, (F(3), F(1)), (F(3), F(2))}
    for s in states:
        for word in ((1,), (1, 0)):
            t, out = emit(s, word)
            require(t in states, "mu1 closed-set witness")
            require(compose(t, affine(word)) == compose(affine(out), s), "incident equations")
        require(emit(s, (1, 0, 1, 0))[0] == identity, "Z^2 reset")
        checked += 1
    # Every q=3 branch maps (-1,infinity) strictly into itself.
    for x in (F(-999, 1000), F(-2, 3), F(-1, 3), F(0), F(1), F(10)):
        require(x / 2 > -1 and (3*x + 1) / 2 > -1, "real half-line")
        checked += 1
    for e in range(1, 100):
        require(F(2 + 2**e, 2 * 3**e) <= F(2, 3), "transit slope bound")
        if e>=2:
            require(3**e>2**(e+1)-1,"sharp ZO transit bound")
        checked += 1
    for lam in (F(1,217),F(23,11),F(7,5),F(5,7),F(3),F(1)):
        s=(lam,lam-1)
        require(emit(s,(1,))==(s,(1,)),"rational O fixed")
        require(emit(s,(1,0))==((lam,(lam-1)/2),(1,0)),"rational Z identity")
        checked+=1
    # Dyadic slopes lie outside the theorem: a literal one-phase shift.
    shift = (F(3, 2), F(1, 2))
    require(compose(shift, affine((1,))) == compose(affine((1,)), shift), "dyadic O")
    require(compose(shift, affine((1, 0))) == compose(affine((0, 1)), shift), "dyadic Z")
    for n in range(1, 8):
        for blocks in product(((1,), (1, 0)), repeat=n):
            src = sum(blocks, ())
            tgt = sum(((1,) if len(b) == 1 else (0, 1) for b in blocks), ())
            require(tgt == src[1:] + src[:1], "dyadic dictionary is rotation")
            checked += 1
    even=(F(2),F(0)); inverse=(F(2,3),F(-1,3))
    require(emit(even,(1,))==(inverse,(0,)),"even phase O")
    require(emit(even,(1,0))==(even,(0,1)),"even phase Z")
    require(emit(inverse,(1,))==(inverse,(1,)),"inverse phase O")
    require(emit(inverse,(1,0))==(even,(1,1)),"inverse phase Z")
    print("full-binary identities and scoped counterexamples:", checked, "checks")
    print("The singleton strengthening is false: {x, 3x+1, 3x+2} is closed.")




def state(mu, dc):
    d, c = dc
    return F(mu, 3**d), F(c, 3**d)


def internal(word):
    return sum(a == 1 and b == 0 for a, b in zip(word, word[1:]))


def exits(word):
    return internal(word) + (word[-1] == 1 and word[0] == 0)


def check_mu7():
    a, b = state(7, (1, 5)), state(7, (2, 2))
    for s in (a, b):
        require(emit(b, (1, 0)) == (b, (1, 0)), "all-k tail loop")
        for defect in (False, True):
            for k in range(3 if defect else 1, 40):
                src = (1,) * (1 + defect) + (1, 0) * k
                end, out = emit(s, src)
                if not defect:
                    pre = "011" if s == a else "111"
                    expected = pre if k == 1 else pre + "00" + "10" * (k-2)
                    next_s = a if k == 1 else b
                    inside = 0 if k == 1 else k-1
                else:
                    pre = "010" if s == a else "110"
                    expected = pre + ("11110" if k == 3 else "1111000" + "10" * (k-4))
                    next_s = a if k == 3 else b
                    inside = 2 if k == 3 else k-2
                require(out == tuple(map(int, expected)) and end == next_s, "mu7 pattern")
                require(compose(end, affine(src)) == compose(affine(out), s), "mu7 affine equation")
                require(internal(out) == inside, "mu7 internal exits")
    # For every legal macro pair, the boundary contributes precisely one
    # when the left macro is B1. Thus the formula is an additive identity,
    # not an extrapolation from random cyclic words.
    alphabet = [(False, 1), (False, 2), (False, 3), (False, 8), (True, 3), (True, 4), (True, 9)]
    def source(v):
        defect, k = v
        return (1,) * (1 + defect) + (1, 0) * k
    def end_for(v):
        return a if v in ((False, 1), (True, 3)) else b
    for prev, left, right in product(alphabet, repeat=3):
        _, u = emit(end_for(prev), source(left))
        _, v = emit(end_for(left), source(right))
        require((u[-1] == 1 and v[0] == 0) == (left == (False, 1)), "mu7 boundary exits")
    print("mu7: complete boundary identity and all-k loops checked")


def check_mu211():
    coords = [(4,-565),(4,-436),(4,-430),(4,-355),(5,-646),(5,-598),(5,-592),(5,-436)]
    states = [state(211, c) for c in coords]
    ids = dict(zip(states, range(8)))
    blocks = {"P": (1,1,0), "Q": (1,1,0,1,0), "R": (1,1,0,1,0,1,1,1,0,1,1,0,1,1,0,1,0)}
    # R=Q O P P Q, written out independently from the recorded table.
    require(blocks['R'] == blocks['Q']+(1,)+2*blocks['P']+blocks['Q'], "R literal word")
    tags = ["P", "Q", "P", "Q", "P", "R", "P", "Q"]
    rows = {}
    for i, s in enumerate(states):
        for name, src in blocks.items():
            if name == 'R' and tags[i] != 'P':
                continue
            end, out = emit(s, src)
            require(end in ids, "mu211 closure")
            j = ids[end]
            require(tags[j] == name, "mu211 state remembers predecessor")
            require(compose(end, affine(src)) == compose(affine(out), s), "mu211 equation")
            rows[i, name] = (j, out)
    context_counts = {}
    for L in (3, 4):
        total, ambiguous = 0, 0
        for w in product('PQR', repeat=L):
            ends = set()
            for i in range(8):
                j = i
                for name in w:
                    if (j,name) not in rows:
                        break
                    j = rows[j,name][0]
                else:
                    ends.add(j)
            if ends:
                total += 1
                ambiguous += len(ends) > 1
        context_counts[L] = (total,ambiguous)
    require(context_counts[4][1] == 0, "four-block cyclic state law")
    # Line graph includes the last target bit and hence every boundary exit.
    nodes = sorted(rows)
    edges = []
    for u in nodes:
        dest, out_u = rows[u]
        for v in nodes:
            if v[0] != dest:
                continue
            _, out_v = rows[v]
            saving = exits(blocks[v[1]]) - internal(out_v) - (out_u[-1] == 1 and out_v[0] == 0)
            edges.append((u,v,saving-(v[1] == 'R')))
    potential = dict.fromkeys(nodes,0)
    for _ in range(len(nodes)):
        changed=False
        for u,v,cost in edges:
            if potential[v] > potential[u]+cost:
                potential[v] = potential[u]+cost
                changed=True
        if not changed:
            break
    require(all(cost+potential[u]-potential[v] >= 0 for u,v,cost in edges), "exit potential")
    report={
        'coords':coords, 'tags':tags, 'contexts':context_counts,
        'rows':[{'state':i,'macro':b,'next':j,'out':''.join(map(str,o)),'potential':potential[i,b]}
                for (i,b),(j,o) in sorted(rows.items())],
        'edges':len(edges),
    }
    root = Path(__file__).resolve().parents[6]
    stored = json.loads((root / 'wiki/theory/g0_cycles/L2457_preceded_double_return_descent/evidence/assets/rows.json').read_text())
    require(json.loads(json.dumps(report)) == stored, 'complete retained row certificate')
    require(len(rows) == 20 and len(edges) == 48, 'row and edge counts')
    require(all(v == 0 for v in potential.values()), 'zero-potential certificate')
    # Nonempty endpoints for every legal context are a coverage obligation.
    def legal(word):
        return all(b != 'R' or a == 'P' for a,b in zip(word,word[1:]))
    def endpoints(word):
        result=set()
        for i in range(8):
            for letter in word:
                if (i,letter) not in rows:
                    break
                i=rows[i,letter][0]
            else:
                result.add(i)
        return result
    context={}
    for word in product('PQR', repeat=4):
        ends=endpoints(word)
        require(bool(ends) == legal(word), 'exact legal context domain')
        if legal(word):
            require(len(ends)==1, 'unique state for every legal context')
            context[word]=next(iter(ends))
    require(len(context)==41, 'complete four-context count')
    for word in product('PQR', repeat=5):
        if legal(word):
            start=context[word[:4]]
            require((start,word[-1]) in rows, 'every legal continuation admitted')
            require(rows[start,word[-1]][0]==context[word[1:]], 'cyclic shifted-context law')
    print("mu211:",len(states),"recurrent context nodes,",len(rows),"rows,",len(edges),"potential inequalities")
    print("context counts",context_counts,"; saving >= #R")



def native_controls():
    expected = {
        (3,-1,5): [5,7,10],
        (3,-1,17): [17,25,37,55,82,41,61,91,136,68,34],
        (5,1,13): [13,33,83,208,104,52,26],
        (5,1,17): [17,43,108,54,27,68,34],
    }
    for (q,c,start), orbit in expected.items():
        x=start
        for y in orbit:
            require(x==y and x>0, 'native comparison orbit')
            x=(q*x+c)//2 if x%2 else x//2
        require(x==start and len(set(orbit))==len(orbit), 'primitive comparison closure')
    require(F(5+5,4).denominator==2, 'minus control lacks plus U integrality')
    def q_affine(q,word):
        a,b=F(1),F(0)
        for e in word:
            a,b=q**e*a/2,(q**e*b+e)/2
        return a,b
    a=(F(7,3),F(5,3))
    require(compose(a,q_affine(5,(1,1,0)))!=compose(q_affine(5,(0,1,1)),a),
            'multiplier five changes the literal fold')
    # Two complete return identities in exponent notation, with the same
    # boundary map. They assert no parsing of an arbitrary source.
    p=(1,2); q=(1,2,2); h=(F(1,3),F(2,3))
    def expanded(exponents):
        return tuple(e for a in exponents for e in (1,)+(0,)*(a-1))
    for source,target in ((p+q+q+p,(1,)*6+(2,1,2,5)),
                          (p+p+q+q+p,(1,)*9+(3,2,5))):
        src,tgt=expanded(source),expanded(target)
        require((sum(src),len(src))==(sum(tgt),len(tgt)), 'complete H-return totals')
        require(compose(h,affine(src))==compose(affine(tgt),h), 'complete H-return equation')


def ordinary_open_control():
    j=8; D=2048; h=139; c=704
    modulus=D**j
    u=(-c*pow(h,-1,modulus))%modulus+modulus
    x=4*u-5
    word=(1,1,0,1,1,0,1,1,1,0,0)*j
    require((h*u+c)%modulus==0, 'exact open landing residue')
    boundary=[u]
    for i,e in enumerate(word):
        require(x%2==e and x>0, 'ordinary literal repeated prefix')
        x=(3*x+1)//2 if e else x//2
        if (i+1)%11==0:
            require((x+5)%4==0, 'open U coordinate is integral')
            boundary.append((x+5)//4)
    require(all(b>a for a,b in zip(boundary,boundary[1:])), 'open repetitions all increase')


def verify(kind):
    functions={'long':check_mu7,'double':check_mu211,'universal':check_universal}
    functions[kind]()
    native_controls()
    return CHECK.finish()
