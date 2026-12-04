"""Exact zero-fibre repair: normalize the predecessor lattice, then decode carries.

Only the five declared complete CRT bands are generated.  The alternative decoder
is checked against their literal pasts, and against short complete word sets.
No numerical observation below is a uniform zero-count estimate.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
import os

from crt_geometry import generate, kb, need, state, val

HERE = Path(os.environ["P5_ZERO_FIBRE_OUTPUT"])


def ceildiv(a, b):
    return -(-a // b)


def normalized_state(word, q=3, sign=1):
    j = k = carry = 0
    for d in word:
        carry = 2 ** (d + 1) * carry + (sign * (q - 2) * q**k if d == 3 else 0)
        j += d + 1
        k += d
    return j, k, carry


def extrema(a, b):
    j, k, low = normalized_state((3,) * b + (2,) * a)
    jj, kk, high = normalized_state((2,) * a + (3,) * b)
    need((j, k) == (jj, kk), "fixed complete type")
    return j, k, low, high


def decode(a, b, carry):
    """Peel from the oldest end: its last letter has a disjoint binary guard."""
    backwards = []
    original = carry
    aa, bb = a, b
    while a + b:
        k = 2 * a + 3 * b
        if carry % 8 == 0 and a:
            backwards.append(2)
            carry //= 8
            a -= 1
        elif b and (carry - 3 ** (k - 3)) % 16 == 0:
            backwards.append(3)
            carry = (carry - 3 ** (k - 3)) // 16
            b -= 1
        else:
            return None, dict(peeled=len(backwards), residual=carry,
                              remaining=[a, b], reason="binary letter guard")
        if carry < 0:
            return None, dict(peeled=len(backwards), residual=carry,
                              remaining=[a, b], reason="negative residual")
        _, _, low, high = extrema(a, b)
        if not low <= carry <= high:
            return None, dict(peeled=len(backwards), residual=carry,
                              remaining=[a, b], reason="residual type interval")
    if carry:
        return None, dict(peeled=len(backwards), residual=carry,
                          remaining=[a, b], reason="nonzero empty carry")
    word = tuple(reversed(backwards))
    need(normalized_state(word)[2] == original, "literal decoded carry")
    need((word.count(2), word.count(3)) == (aa, bb), "literal decoded type")
    return word, dict(peeled=len(backwards), residual=0, remaining=[0, 0], reason="accepted")


def small_words():
    checked = 0
    holes = 0
    first_hole = None
    for n in range(1, 10):
        by_type = {}
        for word in product((2, 3), repeat=n):
            a, b = word.count(2), word.count(3)
            j, k, c = state(word)
            jj, kk, d = normalized_state(word)
            need((j, k) == (jj, kk) and 36*d == 4*3**k-4*2**j-c,
                 "normalization of every complete affine carry")
            decoded, result = decode(a, b, d)
            need(decoded == word, "injective complete-type binary carry decoding")
            by_type.setdefault((a, b), {})[d] = word
            checked += 1
        # Exhaust all carry positions only on the small types, not large bands.
        if n <= 5:
            for (a, b), carries in by_type.items():
                _, _, low, high = extrema(a, b)
                for d in range(low, high + 1):
                    word, result = decode(a, b, d)
                    need((word is not None) == (d in carries), "exact carry membership, including holes")
                    if word is None:
                        holes += 1
                        if first_hole is None:
                            first_hole = dict(type=[a,b], carry=d, interval=[low,high], failure=result)
    return dict(words=checked, holes=holes, first_hole=first_hole)


def types_for(band):
    cut = kb(band)
    for k in range(cut, cut+3):
        for b in range(k//3+1):
            if (k-3*b) % 2:
                continue
            a = (k-3*b)//2
            # A first-crossing word must be able to end in an available letter.
            if not ((a and k-2 < cut) or (b and k-3 < cut)):
                continue
            j, kk, low, high = extrema(a,b)
            yield a,b,j,k,low,high


def candidate(z, a, b, j, k, low, high):
    if z % 36 != 32:
        return None
    u = (z+4)//36
    # The oldest normalized coordinate is on (1/9)Z, not necessarily Z.
    # Its full carry interval has width < 1/11 < 1/9, so there is at most one.
    v = ceildiv(2**j*u, 3**(k-2))
    d = 3**(k-2)*v - 2**j*u
    if not low <= d <= high:
        return None
    oldest = 4*(v-1)
    if oldest < 4 or val(oldest) not in (2,3):
        return None
    return dict(z=z,u=u,type=[a,b],J=j,K=k,oldest_grid_numerator=v,
                oldest=oldest,carry=d,carry_interval=[low,high])


def accepted_past(band, z, typ, retain_failure=False):
    a,b,j,k,low,high = typ
    cand = candidate(z,a,b,j,k,low,high)
    if cand is None:
        return None, None
    word, failure = decode(a,b,cand["carry"])
    cand["decoder"] = failure
    if word is None:
        return None, cand
    cand["word"] = word
    if not k-word[-1] < kb(band) <= k:
        return None, cand
    oldest = cand["oldest"]
    if word[-1] == 2 and oldest % 3 == 0:
        return None, cand
    # Original common oldest interval, with no change to its endpoints.
    cmin = state((2,)*a+(3,)*b)[2]
    cmax = state((3,)*b+(2,)*a)[2]
    x = 2**band
    corelo=ceildiv(2**j*x-cmin,3**k)
    corehi=ceildiv(2**j*2*x-cmax,3**k)-1
    if not corelo <= oldest <= corehi:
        return None,cand
    current=z
    for letter in word:
        need((2*current-1)%3**letter == 0,"decoded ordinary inverse divisibility")
        current=2**letter*((2*current-1)//3**letter)
        need(current >= 4 and val(current)==letter,"decoded ordinary depth and positivity")
    need(current==oldest,"decoded oldest is the unique grid candidate")
    return (word,oldest),cand


def profile(f,p,ell):
    modulus=16*3**ell
    fc=Counter(z%modulus for z in f)
    pc=Counter(z%modulus for z in p)
    return sum(c*pc.get(r,0) for r,c in fc.items())


def frozen_interval_guard(band, cand):
    """A stronger relaxation: actual last depth, canonical ownership and core."""
    a,b=cand["type"]
    j,k=cand["J"],cand["K"]
    oldest,carry=cand["oldest"],cand["carry"]
    last=val(oldest)
    if not k-last<kb(band)<=k or (last==2 and oldest%3==0):
        return False
    if last==2:
        if not a or carry%8:
            return False
        aa,bb,cc=a-1,b,carry//8
    else:
        if not b or (carry-3**(k-3))%16:
            return False
        aa,bb,cc=a,b-1,(carry-3**(k-3))//16
    _,_,low,high=extrema(aa,bb)
    if not low<=cc<=high:
        return False
    x=2**band
    cmin=state((2,)*a+(3,)*b)[2]
    cmax=state((3,)*b+(2,)*a)[2]
    lo=ceildiv(2**j*x-cmin,3**k)
    hi=ceildiv(2**j*2*x-cmax,3**k)-1
    return lo<=oldest<=hi


def band_test(band):
    f,p,meta=generate(band)
    types=list(types_for(band))
    narrow={z:h for z,h in f.items() if z%36==32}
    rest=set(f)-set(narrow)
    need(all(z%36==32 for z in p),"the entire actual past lies on the predecessor lattice")
    found={}
    relaxed=Counter()
    failures=Counter()
    first_false=None
    last_failure=None
    frozen_count=0
    first_frozen_false=None
    latest_frozen_failure=None
    # Recheck every ordinary past, and the actual full future, without a new census.
    for z in sorted(set(p)|set(narrow)):
        for typ in types:
            answer,cand=accepted_past(band,z,typ)
            if answer is not None:
                need(z not in found,"one exact original past ownership after decoding")
                found[z]=answer
            if z in narrow and cand is not None:
                relaxed[z]+=1
                if answer is None:
                    failures[cand["decoder"]["reason"]]+=1
                    if first_false is None and cand["decoder"]["reason"] != "accepted":
                        cand["future_word"]=f[z][0]
                        cand["future_terminal"]=f[z][1]
                        first_false=cand
                    if cand["decoder"]["reason"] != "accepted":
                        if last_failure is None or cand["decoder"]["peeled"]>last_failure["decoder"]["peeled"]:
                            last_failure=cand
                    if frozen_interval_guard(band,cand):
                        frozen_count+=1
                        cand["future_word"]=f[z][0]
                        cand["future_terminal"]=f[z][1]
                        if first_frozen_false is None:
                            first_frozen_false=cand
                        if latest_frozen_failure is None or cand["decoder"]["peeled"]>latest_frozen_failure["decoder"]["peeled"]:
                            latest_frozen_failure=cand
    need(found==p,"carry decoder reconstructs all original starred pasts on the tested union")
    need(set(narrow)&set(p)==set(f)&set(p),"same exact zero fibre")
    profiles=[]
    for ell in range(0,13):
        e,ee,rr=profile(f,p,ell),profile(narrow,p,ell),profile(rest,p,ell)
        need(e==ee+rr,"excluded predecessor-lattice rows are exact nonzero terms")
        if ell>=2:
            need(rr==0,"the first q9 or q27 refinement already enforces the predecessor lattice")
        profiles.append([ell,e,ee,rr])
    return dict(band=band,F=len(f),P=len(p),lattice_F=len(narrow),zero_count=len(set(f)&set(p)),
                full_types=len(types),relaxed_future_points=len(relaxed),relaxed_typed_pairs=sum(relaxed.values()),
                frozen_interval_false_pairs=frozen_count,first_frozen_false=first_frozen_false,
                latest_frozen_failure=latest_frozen_failure,
                failure_counts=dict(failures),first_relaxed_false_positive=first_false,
                latest_decoder_failure=last_failure,profiles=profiles)


def control_tests():
    rows=[]
    # Each quadruple is an actual legal block in the ordinary lattice.
    for q,sign,z,d in ((3,1,60,2),(3,-1,4,2),(5,1,28,2),(5,1,280,3)):
        end=(q**d*z+sign*2**d)//2**(d+1)
        need((q**d*z+sign*2**d)%2**(d+1)==0,"literal control block")
        need(val(z)==d and val(end) in (2,3),"control endpoint guards")
        if q==5:
            need(z%3==end%3==1,"quinary ordinary lattice")
        u=Q((q*q-8)*z+4*sign,4*q*q)
        ue=Q((q*q-8)*end+4*sign,4*q*q)
        expected=q*q*u/8 if d==2 else (q**3*u-sign*(q-2))/16
        need(ue==expected and ue.denominator==1,"exact normalized ordinary predecessor lattice")
        vv,ve=u/(q-2),ue/(q-2)
        need(ve.denominator==1,"the universal ordinary normalized coordinate is integer after a legal block")
        universal=q*q*vv/8 if d==2 else (q**3*vv-sign)/16
        need(ve==universal,"universal normal form keeps the sign and multiplier")
        rows.append(dict(q=q,sign=sign,z=z,end=end,d=d,u=str(u),next_u=str(ue),
                         universal_v=str(vv),universal_next_v=str(ve)))
    # The positive signed fixed anchor becomes u=0; it is never thrown away.
    need(rows[1]["u"]==rows[1]["next_u"]=="0","signed fixed anchor retained")
    # The retained nonzero selected edge still lies on this lattice.
    a,p=1496361244528650920,2286524905468081880
    need(a%36==p%36==32 and (a-p)%(16*3**9)==0,"native nonzero selected edge retained")
    ua,up=(a+4)//36,(p+4)//36
    need((ua-up)%(4*3**7)==0 and a-p==36*(ua-up),"selected translation is scaled, never reset")
    # For q=3 the real inverse attractor is a whole interval, not a porous Cantor set.
    h=Q(1,11)
    intervals=[[Q(0),Q(8,9)*h],[Q(1,27),(16*h+1)/27]]
    need(intervals[0][0]==0 and intervals[1][1]==h and intervals[1][0]<intervals[0][1],
         "ternary inverse images cover [0,1/11] with overlap")
    h5=Q(3,109)
    need(Q(8,25)*h5<Q(3,125),"quinary real inverse intervals have a gap")
    # A literal shallow-pd excursion used in the H2 first tests need not
    # lie on this P5 lattice.  Its normalized depth-one inverse is expanding.
    h2_source,h2_end=4090,4370
    us,ut=Q(h2_source+4,36),Q(h2_end+4,36)
    need(us.denominator!=1 and ut.denominator!=1,"H2 endpoints need not be normalized integers")
    for z in (h2_source,h2_end):
        uu=Q(z+4,36)
        inverse=Q(2*(2*z-1),3)
        need((inverse+4)/36==Q(4,3)*uu-Q(1,18),"the depth-one normalized inverse expands and has negative deposit")
    return dict(blocks=rows,native_u=[ua,up],ternary_interval_images=[[str(x) for x in i] for i in intervals],
                quinary_interval_images=[["0",str(Q(8,25)*h5)],[str(Q(3,125)),str(h5)]],
                h2_coordinates=[str(us),str(ut)])


def main():
    small=small_words()
    controls=control_tests()
    rows=[]
    for band in (12,18,27,40,60):
        row=band_test(band)
        rows.append(row)
        print(json.dumps({k:row[k] for k in ("band","F","P","lattice_F","relaxed_future_points","relaxed_typed_pairs","zero_count")}),flush=True)
    # Pair all bands at each modulus and retain both cross terms exactly.
    cross=[]
    for ell in range(13):
        original=sum(x["profiles"][ell][1]*y["profiles"][ell][1] for i,x in enumerate(rows) for j,y in enumerate(rows) if i!=j)
        reduced=sum(x["profiles"][ell][2]*y["profiles"][ell][2] for i,x in enumerate(rows) for j,y in enumerate(rows) if i!=j)
        mixed=2*sum(x["profiles"][ell][2]*y["profiles"][ell][3] for i,x in enumerate(rows) for j,y in enumerate(rows) if i!=j)
        remainder=sum(x["profiles"][ell][3]*y["profiles"][ell][3] for i,x in enumerate(rows) for j,y in enumerate(rows) if i!=j)
        need(original==reduced+mixed+remainder,"full signed pair split after the lattice restriction")
        cross.append([ell,original,reduced,mixed,remainder])
    error_checks=[]
    def selected_error(path, column):
        total=Q(0)
        for left,right in zip(path,path[1:]):
            q=3**(right-left)
            defect=Q(cross[right][column])-Q(cross[left][column],q)
            total+=max(Q(0),defect)/3**(path[-1]-right)
        return total
    for path in ((0,2,4,6,8,10,12),(0,3,6,9,12),(0,2,5,7,10,12)):
        full=selected_error(path,1)
        restricted=selected_error(path,2)
        ceiling=Q(cross[0][1]-cross[0][2],3**path[-1])
        need(0<=restricted-full<=ceiling,"exact first-step error comparison, with all initial cross terms")
        error_checks.append(dict(path=path,full=str(full),restricted=str(restricted),difference=str(restricted-full),ceiling=str(ceiling)))
    result=dict(small=small,controls=controls,bands=rows,pair_splits=cross,
                selected_error_comparisons=error_checks,
                standing="Exact normalization and complete carry membership. The selected arithmetic zero count is open.")
    (HERE/"normalized_carry_result.json").write_text(json.dumps(result,indent=2)+"\n")


if __name__=="__main__":
    main()
