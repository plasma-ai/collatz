"""First tests of regularity, repetition, and excursion-normalization repairs.

The formal controls do not claim to be positive infinite integer orbits.
The excursion controls are literal positive finite pd-to-pd segments.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
import os

from crt_geometry import need, state, val

HERE = Path(os.environ["P5_ZERO_FIBRE_OUTPUT"])


def cantor_test(r):
    # Base-16 digits {0,15}. Reflection gives 2**r exactly selected pairs.
    aa = 16**r
    values = [0]
    for _ in range(r):
        values = [16*z + d for z in values for d in (0, 15)]
    qq = 1
    while qq < aa:
        qq *= 3
    pairs = []
    for z in values:
        # Round the reflected value UP to a triadic grid. The sum lies in
        # [0,1/qq) mod 1, an arc no longer than the binary grid spacing.
        y = -(-(aa-z)*qq // aa)
        numerator = (z*qq + y*aa) % (aa*qq)
        need(0 <= numerator < aa, "every reflected pair stays in the tiny arc")
        pairs.append((z, y % qq))
    need(len({x for x,y in pairs}) == len({y for x,y in pairs}) == 2**r,
         "reflection and triadic rounding preserve distinct points")
    return dict(r=r, binary_denominator=aa, ternary_denominator=qq,
                selected_pairs=len(pairs), dimension="1/4",
                uniform_bound_refuted="porosity and Ahlfors regularity imply a subpolynomial selected arc count")


def parity(word):
    return "".join("1"*d + "0" for d in word)


def parity_state(bits):
    n = m = s = 0
    for bit in bits:
        if bit == "1":
            s = 3*s + 2**n
            m += 1
        n += 1
    return n, m, s


def periodic_rational(u, v):
    ju, ku, su = parity_state(parity(u))
    jv, kv, sv = parity_state(parity(v))
    gap = 3**kv - 2**jv
    need(gap > 0, "growing P5 period")
    return 2**ju*sv + su*gap, 3**ku*gap


def repetitions():
    # Rigorous constants in the union bound, checked using integers only.
    need(9**6 > 2*8**6, "every block has logarithmic growth greater than 1/6 bit")
    need(2*63**24 > 64**24, "2^(-1/24) < 63/64")
    # For N=2^80, the union probability is < 2^(3/2)*2^-20*4096 < 1/64.
    need(8*4096**2*64**2 < 2**40, "exact squared union bound below 1/64")
    witness = json.loads((Path(__file__).resolve().parent.parent /
                          "assets/witnesses.json").read_text())
    word = tuple(int(d) for d in witness["formal_word"])
    need(len(word) == 512 and word[:10] == (2,)*10 and set(word) <= {2,3},
         "retained formal-word domain and ordinary prefix")
    cumulative = [0]
    for d in word:
        cumulative.append(cumulative[-1] + d + 1)
    maximum_extra = 0
    comparisons = 0
    height = 2**256-5
    # The formal fixture even shares a nonempty literal ordinary prefix with
    # this same positive integer. It is not claimed to share all parity bits.
    prefix_x=height
    prefix_bits=[]
    for _ in range(30):
        prefix_bits.append(str(prefix_x%2))
        prefix_x=(3*prefix_x+1)//2 if prefix_x%2 else prefix_x//2
    need("".join(prefix_bits)==parity(word[:10]), "one fixed ordinary thirty-bit prefix")
    need(height>=2**252, "conditional union estimate retains ample height")
    for r in range(65):
        for s in range(1,65):
            u, v = word[:r], word[r:r+s]
            matched = r+s
            while matched < len(word) and word[matched] == v[(matched-r) % s]:
                matched += 1
            need(matched < len(word), "nonvacuous mismatch within finite fixture")
            lcp = cumulative[matched] + 2
            a, d = periodic_rational(u,v)
            need(2**lcp <= height*d+a, "no exact periodic-height violation in fixture")
            maximum_extra = max(maximum_extra, matched-r-s)
            comparisons += 1
    a,d = periodic_rational((),(2,))
    need((a,d)==(5,1), "constant-two periodic point is minus five in x")
    need(2**15 > 3*d+a, "detector rejects a forbidden long agreement")
    length = 40
    source = 2**length-5
    x=source
    actual=[]
    for _ in range(length):
        actual.append(str(x%2))
        x=(3*x+1)//2 if x%2 else x//2
    need("".join(actual)==("110"*((length+2)//3))[:length], "sharp ordinary source fixture")
    need(source*d+a==2**length, "periodic-height inequality can attain equality")
    return dict(block_fixture="".join(map(str,word)), comparisons=comparisons,
                maximum_extra_matching_blocks=maximum_extra, height=height,
                union_probability_bound="<1/64 at N=2^80; <2^-39 after conditioning this 30-bit prefix",
                ordinary_prefix_bits=30, sharp_source=source,
                standing="Formal word avoidance, not a positive infinite integer realizer.")


def pd_check(z):
    depth = val(z)
    lhs, rhs, horizon = z**3, 2**(3*depth), 0
    while lhs >= rhs:
        lhs *= 27
        rhs *= 32
        horizon += 1
    x=z-1
    for s in range(horizon):
        need(3*val(x+1)-2*s<=3*depth, "complete finite pd guard")
        x=(3*x+1)//2 if x%2 else x//2
    return horizon


def balanced_word(length):
    product=Q(1)
    word=[]
    prefix=[product]
    while len(word)<length or product>=1:
        d=2 if product>=1 else 1
        word.append(d)
        product*=Q(2**(d+1),3**d)
        prefix.append(product)
        need(Q(8,9)<=product<Q(4,3), "bounded inverse prefix products")
    return tuple(word),prefix


def excursion_test(length):
    word,prefix=balanced_word(length)
    j,k,c=state(word)
    a=Q(2**j,3**k)
    need(a==prefix[-1] and Q(8,9)<=a<1, "slightly growing forward block")
    suffix=[a / v for v in prefix[:-1]]
    deposit=Q(c,3**k)
    need(deposit==sum(suffix,Q(0))/2, "exact suffix-sum deposit")
    need(min(suffix)>=Q(2,3) and max(suffix)<Q(3,2), "bounded complete suffix products")
    need(deposit>=Q(len(word),3), "deposit grows with duration despite bounded amplification")
    m=3*k+3
    end_mod=2**(m+1)
    end_phase=(2+2**m)*pow(3,-1,end_mod) % end_mod
    source_mod=2**j*end_mod
    y=(2**j*end_phase-c)*pow(3**k,-1,source_mod) % source_mod
    need(y>=4, "ordinary positive source")
    p=(3**k*y+c)//2**j
    z=y
    for d in reversed(word):
        need(val(z)==d, "every ordinary depth in the prescribed word")
        z=(3**d*z+2**d)//2**(d+1)
    need(z==p and p>y and val(p)==1, "growing shallow terminal")
    need(val(3*p-2)==m, "prescribed halving tail")
    t=(3*p-2)//2**m
    need(t>0 and t%2==1 and t+1<=8*3**k, "tail size estimate")
    need((t+1)**3 <= 2**(2*m+3), "tail pd certificate")
    hs,hp=pd_check(y),pd_check(p)
    return dict(length=len(word),word=word,J=j,K=k,C=c,
                inverse_multiplier=str(a),inverse_deposit=str(deposit),
                maximum_suffix_multiplier=str(max(suffix)),
                source=y,endpoint=p,pd_horizons=[hs,hp],
                source_depth=val(y),endpoint_depth=val(p))


def literal_completion(word):
    """The exact positive pd completion works for every depth-{1,2} word."""
    j,k,c=state(word)
    m=3*k+3
    modulus=2**(j+m+1)
    phase=(2+2**m)*pow(3,-1,2**(m+1)) % 2**(m+1)
    y=(2**j*phase-c)*pow(3**k,-1,modulus) % modulus
    need(y>=4, "ordinary source for the mixed word")
    p=(3**k*y+c)//2**j
    # Independently expand each inverse block into one inverse even step
    # followed by d inverse odd steps. This tests the arbitrary-shortcut
    # duration-dependent deposit representation on literal pd fixtures.
    step_a=Q(1)
    step_b=Q(0)
    terms=[]
    for d in word:
        for aa,bb in [(Q(2),Q(1))]+[(Q(2,3),Q(0))]*d:
            step_a*=aa
            step_b=aa*step_b+bb
            terms=[aa*t for t in terms]
            if bb:
                terms.append(bb)
    need(step_a==Q(2**j,3**k) and step_b==Q(c,3**k), "arbitrary-shortcut affine representation")
    need(step_b==sum(terms,Q(0)) and step_b<=j*max(terms), "duration-weighted shortcut deposit bound")
    need(Q(y)==step_a*p-step_b, "the same positive ordinary source is retained")
    z=y
    for d in reversed(word):
        need(val(z)==d, "actual full mixed word")
        z=(3**d*z+2**d)//2**(d+1)
    need(z==p and p>y and val(p)==1, "positive growing shallow return")
    need(val(3*p-2)==m, "long halving tail in common-count test")
    t=(3*p-2)//2**m
    need(t>0 and t%2==1 and t+1<=8*3**k and (t+1)**3<=2**(2*m+3),
         "complete global tail bound")
    return dict(source=y,endpoint=p,source_depth=val(y),endpoint_depth=val(p),
                pd_horizons=[pd_check(y),pd_check(p)])


def common_count_excursion(number):
    """Equal complete types, bounded suffix multipliers, unbounded spread."""
    up,down=Q(256,243),Q(2048,2187)
    a=Q(1)
    macro=[]
    while len(macro)<number or a>=1:
        r=2 if a<=1 else 3
        macro.append(r)
        a*=up if r==2 else down
        need(down<=a<=up, "bounded macro products")
    low=tuple(d for r in macro for d in (1,)+(2,)*r)
    high=tuple(d for r in macro for d in (2,)*r+(1,))
    j,k,c0=state(low)
    jj,kk,c1=state(high)
    need((j,k)==(jj,kk) and a==Q(2**j,3**k)<1, "same type and growing endpoints")
    suffix_max=[]
    for word in (low,high):
        p=Q(1)
        prefix=[p]
        for d in word:
            p*=Q(2**(d+1),3**d)
            prefix.append(p)
        suffix=[p/q for q in prefix[:-1]]
        suffix_max.append(max(suffix))
        need(max(suffix)<Q(2187,1024)<3, "uniform suffix-amplification ceiling")
    delta=Q(c1-c0,3**k)
    need(delta>=Q(272,729)*len(macro), "linear fixed-count spread")
    # Pairwise boundary width for a common oldest interval is at most n*M/2.
    need(delta<=Q(3*len(low),2), "duration-weighted strip remains valid")
    completions=[literal_completion(low),literal_completion(high)]
    core_tests=[]
    for completion,carry in zip(completions,(c0,c1)):
        y,p=completion['source'],completion['endpoint']
        x=2**(p.bit_length()-1)
        corelo=-(-(2**j*x-c0)//3**k)
        corehi=-(-(2**j*2*x-c1)//3**k)-1
        interior=17*x<=16*p<=31*x
        condition=2**j*x>8*len(low)*3*3**k
        if interior and condition:
            need(corelo<=y<=corehi, "adaptive common core preserves the actual interior point")
        core_tests.append(dict(interior=interior,margin_condition=condition,
                               oldest_in_core=corelo<=y<=corehi,band=x.bit_length()-1))
    return dict(macro_count=len(macro),macro=macro,length=len(low),J=j,K=k,
                low_word=low,high_word=high,low_carry=c0,high_carry=c1,
                inverse_multiplier=str(a),inverse_spread=str(delta),
                suffix_max=list(map(str,suffix_max)),
                low_completion=completions[0],high_completion=completions[1],core_tests=core_tests)


def main():
    out=dict(cantor=[cantor_test(r) for r in (2,4,8)],repetition=repetitions(),
             excursion=[excursion_test(n) for n in (8,32,128)],
             common_count_excursion=[common_count_excursion(n) for n in (2,8,32)])
    # Signed and quinary controls are intentionally kept separate from pd.
    need((9*4-4)//8==4, "signed positive cycle retained")
    need((25*28+4)//8==88 and (125*280+8)//16==2188,
         "quinary ordinary band-skipping controls retained")
    controls=[]
    for q,c,cycle in ((3,-1,(5,7,10)),(5,1,(13,33,83,208,104,52,26))):
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            need(((q*a+c)//2 if a%2 else a//2)==b, "literal positive control cycle survives")
        controls.append(dict(q=q,sign=c,cycle=cycle))
    out['positive_cycle_controls']=controls
    need(Q(4,5)<1 and Q(8,25)<1, "quinary depths one and two cannot supply the ternary hovering construction")
    out["standing"]="Author-derived scoped counterexamples and finite exact tests; P5 exclusion and L528 remain open."
    (HERE/"repair_tests_result.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(dict(cantor=out["cantor"],
                         repetition={k:v for k,v in out["repetition"].items() if k!="block_fixture"},
                         excursions=[{k:v for k,v in row.items() if k not in ("word","source","endpoint","C")}
                                     for row in out["excursion"]],
                         common_count=[dict(macros=row["macro_count"],length=row["length"],
                                            inverse_spread=row["inverse_spread"],suffix_max=row["suffix_max"])
                                       for row in out["common_count_excursion"]])))


if __name__=="__main__":
    main()
