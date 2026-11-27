"""Equal-slope block palettes, full boundary classes, and a closing defect.

Author checks only. All generated output is disposable. The symbolic high-minimum test
uses rational inequalities, not a materialized astronomically long word.
"""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import first_tests as ft


def block(word, mu=3, forcing=1):
    return (mu ** len(word), 2 ** sum(word),
            ft.sum_word(word, mu=mu, c=forcing))


def composition(blocks):
    u = v = 1
    S = 0
    for a, b, c in blocks:
        S = a * S + c * v
        u *= a
        v *= b
    return u, v, S


def boundaries(blocks):
    u, v, S = composition(blocks)
    x = F(S, v-u)
    xs = [x]
    for a, b, c in blocks:
        x = (a*x+c)/b
        xs.append(x)
    require((xs[-1] == xs[0]), 'exact obligation at line 40')
    return xs[:-1]


def palette_data(words, mu=3, forcing=1):
    triples = [block(w, mu, forcing) for w in words]
    u, v, S0 = triples[0]
    require((all((a, b) == (u, v) for a, b, _ in triples)), 'exact obligation at line 47')
    require((u != v), 'exact obligation at line 48')
    S = [c for _, _, c in triples]
    g = math.gcd(*(c-S0 for c in S))
    require((g), 'exact obligation at line 51')
    m2, mmu = math.gcd(g, v), math.gcd(g, u)
    M = m2*mmu
    require((math.gcd(m2, mmu) == 1), 'exact obligation at line 54')
    r2 = (-S0*pow(u, -1, m2)) % m2 if m2 > 1 else 0
    rm = (S0*pow(v, -1, mmu)) % mmu if mmu > 1 else 0
    r = (r2 + m2 * (((rm-r2)*pow(m2, -1, mmu)) % mmu)) % M if mmu > 1 else r2
    require((all((u*r+c-v*r) % M == 0 for c in S)), 'exact obligation at line 58')
    fps = [F(c, v-u) for c in S]
    return {"triples": triples, "u": u, "v": v, "S": S, "g": g,
            "M": M, "r": r, "fixed_low": min(fps), "fixed_high": max(fps),
            "normalized_width": (max(fps)-min(fps))/M}


def family_tests():
    # P and Q differ by raising exactly prefix p; positive letters retained.
    A, K = 485, 306
    P = [(A*(i+1))//K-(A*i)//K for i in range(K)]
    h = pow(A, -1, K)
    Q = P[h:]+P[:h]
    p = K-h
    require((1 < p < K-1 and P[0] == Q[0] == 1 and P[-1] == Q[-1] == 2), 'exact obligation at line 72')
    B = sum(P[:p])
    pal = palette_data([P, Q])
    M = 3**(K-1-p)*2**B
    require((pal["S"][1]-pal["S"][0] == pal["M"] == M), 'exact obligation at line 76')
    require((pal["normalized_width"] == F(1, 2**A-3**K) < 1), 'exact obligation at line 77')
    require((0 < pal["fixed_low"] < pal["fixed_high"] < M), 'exact obligation at line 78')
    require((all(w[i] != 1 or w[(i+1)%K] != 1 for w in (P,Q) for i in range(K))), 'exact obligation at line 79')
    literal = []
    for N in (3, 8, 32):
        choices = [i.bit_count() % 2 for i in range(N)]
        blocks = [pal["triples"][i] for i in choices]
        for closing in (False, True):
            full = blocks + ([(1,2,0)] if closing else [])
            xs = boundaries(full)
            require((all(0 < x <= pal["fixed_high"] for x in xs)), 'exact obligation at line 87')
            if not closing:
                require((all(pal["fixed_low"] < x < pal["fixed_high"] for x in xs)), 'exact obligation at line 89')
                selected = list(range(N))
            else:
                selected = list(range(1,N))
            # Modulo M makes sense for rational labels whose denominator is
            # prime to M. Reconstruct the exact congruence, not a float.
            for i in selected:
                x = xs[i]
                require((math.gcd(x.denominator, M) == 1), 'exact obligation at line 97')
                require(((x.numerator-pal["r"]*x.denominator) % M == 0), 'exact obligation at line 98')
            require((len(selected) >= 2), 'exact obligation at line 99')
            require((xs[selected[0]] != xs[selected[1]]), 'exact obligation at line 100')
            require((abs(xs[selected[0]]-xs[selected[1]]) < M), 'exact obligation at line 101')
            require((any(x.denominator > 1 for x in xs)), 'exact obligation at line 102')
            q=math.lcm(*(x.denominator for x in xs))
            require((math.gcd(q,6)==1), 'exact obligation at line 104')
            cleared=palette_data([P,Q],forcing=q)
            require((cleared["M"]==M and cleared["r"]==q*pal["r"]%M), 'exact obligation at line 106')
            require((all((q*x).denominator==1 for x in xs)), 'exact obligation at line 107')
            require((abs(q*(xs[selected[0]]-xs[selected[1]]))>=M), 'exact obligation at line 108')
            require((q*pal["fixed_high"]>M), 'exact obligation at line 109')
            # Replay every actual odd row on one materialized word.
            word = sum(([P,Q][i] for i in choices), [])
            if closing:
                word[-1] += 1
                require((word.count(3) == 1), 'exact obligation at line 114')  # proves this literal word primitive
            D = 2**sum(word)-3**len(word)
            S = ft.sum_word(word)
            require((F(S,D) == xs[0]), 'exact obligation at line 117')
            literal.append({"N": N, "symbols": choices, "extra_halving": closing,
                            "odd_length": len(word), "total": sum(word),
                            "root": str(xs[0]), "selected_boundary_count": len(selected),
                            "reduced_denominator_bits": xs[0].denominator.bit_length(),
                            "literal_clearing_native_spacing_unchanged":True,
                            "literal_clearing_height_bound_fails":True,
                            "ordinary_excluded_by_paid_spacing": True})
    # More than one defect, anywhere: all maps remain contractions and
    # their fixed points lie in [0,fmax]. Count actual good-good boundaries.
    defect_cases = []
    for pattern in ((0,1,2,0,1,2), (0,0,1,2,1,0,1,2), (0,2,1,2), (0,1,2)):
        full = [pal["triples"][i] if i < 2 else (1,2,0) for i in pattern]
        xs = boundaries(full)
        good = [j for j in range(len(full)) if pattern[j] < 2 and pattern[j-1] < 2]
        require((all(0 < x < pal["fixed_high"] for x in xs)), 'exact obligation at line 132')
        for j in good:
            x = xs[j]
            require(((x.numerator-pal["r"]*x.denominator) % M == 0), 'exact obligation at line 135')
        n, e = sum(i < 2 for i in pattern), pattern.count(2)
        require((len(good) >= n-e), 'exact obligation at line 137')
        literal_word=[]
        for i in pattern:
            if i < 2:
                literal_word.extend([P,Q][i])
            else:
                literal_word[-1]+=1
        primitive=not any(len(literal_word)%d==0 and
                          literal_word==literal_word[:d]*(len(literal_word)//d)
                          for d in range(1,len(literal_word)//2+1))
        if primitive and len(good) >= 2:
            require((len({xs[j] for j in good}) == len(good)), 'exact obligation at line 148')
            require((any(xs[j].denominator > 1 for j in good)), 'exact obligation at line 149')
        defect_cases.append({"pattern": pattern, "good_blocks": n, "defects": e,
                             "good_good_boundaries": len(good),
                             "primitive":primitive,
                             "distinct_good_good_labels":len({xs[j] for j in good}),
                             "spacing_certificate": primitive and len(good) >= 2})
    return {"A": A, "K": K, "rotation": h, "changed_prefix": p,
            "native_spacing_bits": M.bit_length(), "fixed_points": [str(pal[k]) for k in ("fixed_low", "fixed_high")],
            "normalized_width": str(pal["normalized_width"]),
            "literal_mixtures": literal, "multiple_defects": defect_cases}


def native_tests():
    # Both endpoints are genuine ordinary cycles; the conclusion excludes
    # only nonconstant mixtures, never the two constant sequences.
    specs = [([ [1,1,5], [1,3,3] ],5,1),
             ([ [1,2], [2,1] ],3,-1),
             ([ [1,2], [2,1] ],3,1),
             ([ [1,1,3], [1,3,1] ],3,5),
             ([ [1,3], [3,1] ],3,7)]
    rows = []
    for words, mu, c in specs:
        pal = palette_data(words,mu,c)
        count = 0
        for N in range(2,7):
            for code in product((0,1),repeat=N):
                xs = boundaries([pal["triples"][i] for i in code])
                if len(set(code)) == 1:
                    require((len(set(xs)) == 1), 'exact obligation at line 177')
                else:
                    require((all(pal["fixed_low"] < x < pal["fixed_high"] for x in xs)), 'exact obligation at line 179')
                if all(x.denominator == 1 for x in xs):
                    require((all((int(x)-pal["r"]) % pal["M"] == 0 for x in xs)), 'exact obligation at line 181')
                    if pal["normalized_width"] <= 1:
                        require((len(set(code)) == 1), 'exact obligation at line 183')
                    # Any distinct ordinary values obey the exact count bound.
                    if len(set(xs)) > 1:
                        require((len(set(xs))-1 < pal["normalized_width"]), 'exact obligation at line 186')
                count += 1
        rows.append({"words": words, "mu": mu, "forcing": c,
                     "D_block": pal["v"]-pal["u"], "M": pal["M"], "class": pal["r"],
                     "fixed_points": [str(pal[k]) for k in ("fixed_low","fixed_high")],
                     "normalized_width": str(pal["normalized_width"]),
                     "mixtures_checked": count})
    # All 31 native controls, including literal clearings: a homogeneous
    # one-block palette repeats the original fixed point and is not excluded.
    from interval_covers import native_controls
    from parity_basis import from_bits
    data = json.loads(ft.old.ASSET.read_text())
    all_native=[]
    for name,bits,mu,input_c in native_controls(data):
        labels,c = from_bits(bits,mu,input_c)
        S=0
        for i,b in enumerate(bits):
            if b:
                S=mu*S+c*2**i
        triple=(mu**sum(bits),2**len(bits),S)
        xs=boundaries([triple]*3)
        require((xs == [F(labels[0])]*3), 'exact obligation at line 207')
        require((all(x.denominator == 1 for x in xs)), 'exact obligation at line 208')
        all_native.append({"name":name,"mu":mu,"actual_forcing":c,"preserved":True})
    require((len(all_native)==31), 'exact obligation at line 210')
    return {"mixed_native_and_cleared":rows,"all_31_controls":all_native}


def symbolic_test():
    model=json.loads((OUT / "shadow_cover_barrier.json").read_text())["symbolic_word"]
    A,K=int(model["A_base"]),int(model["K_base"])
    h=pow(A,-1,K); p=K-h
    require((1<p<K-1), 'exact obligation at line 218')
    glo,ghi=F(model["gap_lower"]),F(model["gap_upper"])
    fmin=F(K,6)/ghi; fmax=2*K/glo
    # P,Q are neighboring mechanical rotations. All boundary labels are
    # <fmax and M=3^(K-1-p)2^floor(Ap/K)>=2^(K-1)>fmax.
    require((fmax < 2**1000 and K-1>1000), 'exact obligation at line 223')
    # General nonconstant P/Q mixtures with a final halving have the same
    # upper envelope. If lambda^N<=1/2, lower at every odd phase is fmin/12.
    lower,upper=fmin/12,3*fmax
    F0=F(43289,1909); Fbar=F0+1; X=2**71
    require((lower>X and 3*upper<2**18433), 'exact obligation at line 228')
    c=(lower-F0)/(upper-F0)
    # A segment spanning at least (T+2)K odd rows contains at least T
    # full mechanical blocks; two end fragments cost at most a factor 4.
    T=math.ceil(8/(c*glo))
    require((4/(1+T*glo/2)<c), 'exact obligation at line 233')
    B=(T+2)*K-1
    threshold=max(F(2,glo), F((1+40*B)*(X+1),Fbar*K),F(3))
    exponent=max(2,math.ceil(threshold).bit_length())
    N=2**exponent
    require((N>threshold and N*K*Fbar>(1+40*B)*(X+1)), 'exact obligation at line 238')
    # No three consecutive equal Thue--Morse symbols: each aligned pair
    # has complementary bits. This is only a constant-symbol repetition
    # assertion, not a theorem about all compound repetitions.
    for i in range(1024):
        require(((2*i).bit_count()%2 != (2*i+1).bit_count()%2), 'exact obligation at line 243')
    return {"A_base":str(A),"K_base":str(K),"adjacent_rotation":str(h),
            "changed_prefix":str(p),"N_power_of_two":exponent,
            "symbols":"popcount(i) mod 2, 0<=i<2^N_power_of_two",
            "primitive_closing_defect":"one extra halving after the final base block; one exponent 3",
            "all_labels_lower":str(lower),"all_labels_upper":str(upper),
            "eligible_core_length_upper":str(B),
            "all_core_parse_envelopes_above_verified_range":True,
            "M_lower":"2^(K_base-1)","M_exceeds_every_boundary_label":True,
            "ordinary_exclusion":"at least two distinct good-good boundary labels in one M-class within (0,M)",
            "scope":"exact symbolic rational family; no large word or determinant materialized"}


if __name__=="__main__":
    output={"finite_palette":family_tests(),"native_controls":native_tests(),
            "symbolic_nonconstant_mixture":symbolic_test()}
    (OUT / "palette.json").write_text(json.dumps(output,indent=2)+"\n")
    print("PASS: six literal mixed words, four defect arrangements, 620 native/cleared mixtures, all 31 native controls, and the symbolic high-minimum mixture")
