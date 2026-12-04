"""Solver-independent replay of carry-rounding witnesses and finite edits.

The finite marginal witnesses are not closed Collatz sources.  Their exact
failure to retain source pairing is checked, not hidden.  All target edits
are solved cyclically and checked for full divisibility and both ranks.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

EV = Path(__file__).resolve().parents[1]
from util.arithmetic import (compositions, low, primitive_period, profile,
                             require, rho, target, valuation)
from util.finite_correction import finite_columns


def edge(R, alpha, d=1):
    G=3*R+d*low(R)
    require(G % (1 << alpha) == 0, "ordinary literal edge")
    finite_columns(R,G,valuation(R),d)
    return G >> alpha


def signature(pair, width, block):
    return tuple(tuple(sorted((x >> k) & ((1 << min(block,width-k))-1)
                              for x in pair)) for k in range(width))


def components(A,B,block):
    positions=[k for k in range((A^B).bit_length()) if ((A^B)>>k)&1]
    groups=[]
    for k in positions:
        if not groups or k-groups[-1][-1] >= block:
            groups.append([])
        groups[-1].append(k)
    return groups


def anchor_signature(A,B,width):
    differing=A^B
    if not differing:
        return (None,A)
    anchor=valuation(differing)
    return (anchor,tuple(tuple(sorted((((x>>anchor)&1),((x>>j)&1)) for x in (A,B)))
                         for j in range(width)))


def block_lemma_tests():
    checked=0
    for width in range(1,8):
        pairs=list(combinations(range(1 << width),2))
        anchors={}
        for A,B in pairs:
            sig=anchor_signature(A,B,width)
            require(sig not in anchors, "one anchor with all pair correlations is injective")
            anchors[sig]=(A,B)
        for block in range(1,width+1):
            classes=defaultdict(list)
            for pair in pairs:
                classes[signature(pair,width,block)].append(pair)
            for ps in classes.values():
                A,B=ps[0]
                groups=components(A,B,block)
                require(len(ps)==1 << (len(groups)-1), "exact block-marginal class size")
                expected=set()
                # Fix the first component's orientation: exchanging all labels is immaterial.
                for flags in range(1 << (len(groups)-1)):
                    mask=sum(1 << k for j,g in enumerate(groups[1:])
                             if (flags>>j)&1 for k in g)
                    expected.add(tuple(sorted((A^mask,B^mask))))
                require(expected==set(ps), "all and only independent component exchanges")
                checked+=len(ps)
    return dict(max_width=7,unordered_pairs_with_repeated_block_tests=checked)


def exact_marginal_census(alpha,block):
    """Enumerate the complete finite class used by the discovery solver."""
    t,a=len(alpha),sum(alpha); K=a-t; D=(1 << a)-3**t
    bounds=[((1+(1 << K))*rho(alpha[i:]+alpha[:i]))//D for i in range(t)]
    width=max(bounds).bit_length()+1
    vertices=[]; out_pairs=[]
    for i,al in enumerate(alpha):
        single=[]
        for R in range(1,bounds[i]):
            q=valuation(R)
            G=3*R+low(R)
            if R % 3 == 0 or R==low(R) or q>K or G % (1 << al):
                continue
            Z=G >> al
            if Z>=bounds[(i+1)%t] or Z==low(Z) or valuation(Z)>K:
                continue
            single.append((R,Z))
        vv=[]; oo=[]
        for (P,PP),(Q,QQ) in combinations(single,2):
            if P+Q>bounds[i] or PP+QQ>bounds[(i+1)%t]: continue
            if not ((P|Q)&1) or not ((PP|QQ)&1): continue
            vv.append((P,Q)); oo.append((PP,QQ))
        vertices.append(vv); out_pairs.append(oo)
    def key(pair):
        return signature(pair,width,block),tuple(sorted(low(x) for x in pair))
    keys=[]
    for vv in vertices:
        dd=defaultdict(list)
        for j,pair in enumerate(vv): dd[key(pair)].append(j)
        keys.append(dd)
    edges=[]
    for i,oo in enumerate(out_pairs):
        edges.append([keys[(i+1)%t].get(key(pair),[]) for pair in oo])
    closed=0
    for start in range(len(vertices[0])):
        frontier={start:1}
        for i in range(t):
            nxt=defaultdict(int)
            for vertex,count in frontier.items():
                for j in edges[i][vertex]: nxt[j]+=count
            frontier=nxt
        closed+=frontier.get(start,0)
    return dict(alpha=alpha,block=block,S_bounds=bounds,
                vertices=[len(v) for v in vertices],
                edges=[sum(map(len,v)) for v in edges],
                closed_t_step_pair_walks=closed)


def normalized_flow_tests():
    # Incidence conservation on a simple 2t-cycle fixes every edge weight.
    # Adding one unit of phase-0 flow puts w_0+w_t=1 and forces w=1/2.
    def determinant(mat):
        a=[[Fraction(x) for x in row] for row in mat]; result=Fraction(1)
        for i in range(len(a)):
            pivot=next((j for j in range(i,len(a)) if a[j][i]),None)
            if pivot is None: return Fraction(0)
            if pivot != i:
                a[i],a[pivot]=a[pivot],a[i]; result=-result
            p=a[i][i]; result*=p
            for j in range(i+1,len(a)):
                q=a[j][i]/p
                for k in range(i,len(a)): a[j][k]-=q*a[i][k]
        return result
    examples=[]
    for t in (1,3,5,9):
        n=2*t; mat=[]
        for j in range(n-1):
            row=[0]*n; row[j]=1; row[j+1]=-1; mat.append(row)
        row=[0]*n; row[0]=row[t]=1; mat.append(row)
        require(abs(determinant(mat))==2, "normalization creates a determinant-two minor")
        half=[Fraction(1,2)]*n
        require([sum(x*y for x,y in zip(row,half)) for row in mat]==[0]*(n-1)+[1],
                "unique source-supported fractional flow")
        examples.append(t)
    return dict(t_examples=examples,determinant_absolute_value=2,unique_edge_weight="1/2")


def marginal_witness(alpha, rows, block, closed_filters):
    t,a=len(alpha),sum(alpha)
    D,M=(1<<a)-3**t,(1<<a)+3**t
    outputs=[]
    H=[]
    S=[]
    for i,rr in enumerate(rows):
        require(min(rr)>0 and rr[0]!=rr[1], "positive distinct ordinary rows")
        require(min(valuation(x) for x in rr)==0, "normalization")
        require(all(x != low(x) for x in rr), "input odd cores exceed one")
        zz=[edge(x,alpha[i]) for x in rr]
        if closed_filters:
            require(all(x % 3 and x!=low(x) for x in rr+zz), "closed-source endpoint filters")
            require(sorted(low(x) for x in zz)==sorted(low(x) for x in rows[(i+1)%t]),
                    "lowest-bit marginal matches")
        width=max(rr+zz+rows[(i+1)%t]).bit_length()+2
        require(signature(zz,width,block)==signature(rows[(i+1)%t],width,block),
                "all stated overlapping binary windows")
        require(sum(zz)==sum(rows[(i+1)%t]), "returned ordinary S at every phase")
        H.append(max(valuation(x) for x in rr))
        S.append(sum(rr)); outputs.append(zz)
    c=[3**(t-1-i)*(1 << sum(alpha[:i])) for i in range(t)]
    require(D*S[0]==sum(cj*(1+(1 << h)) for cj,h in zip(c,H)), "full ordinary D sum trace")
    require(max(H)<=a-t, "source-compatible finite height bound")
    require(any(sorted(outputs[i])!=sorted(rows[(i+1)%t]) for i in range(t)),
            "witness lacks ordinary global source adjacency")
    words=list(compositions(t,a))
    require(all(rho(w)%D for w in words), "whole unit half cell is empty")
    return dict(alpha=alpha,rows=rows,outputs=outputs,H=H,S=S,D=D,M=M,
                block=block,half_words=len(words),unit_targets=0)


def interval_witness():
    P,Q=[124],[65]
    alpha=[]
    for _ in range(5):
        al=min(valuation(3*P[-1]+low(P[-1])),valuation(3*Q[-1]+low(Q[-1])))
        alpha.append(al)
        P.append(edge(P[-1],al)); Q.append(edge(Q[-1],al))
    require((P[-1],Q[-1])==(121,68), "inward seam endpoints")
    lower=[min(p,q) for p,q in zip(P[:-1],Q[:-1])]
    upper=[max(p,q) for p,q in zip(P[:-1],Q[:-1])]
    for i in range(5):
        require(edge(lower[i],alpha[i])>=lower[(i+1)%5], "periodic lower inequality")
        require(edge(upper[i],alpha[i])<=upper[(i+1)%5], "periodic upper inequality")
    require(all(x!=low(x) and x % 3 for x in P+Q), "all odd cores avoid one and three")
    require(P[0]+Q[0]==P[-1]+Q[-1], "returned S")
    require(valuation(Q[0])-valuation(P[0])==-(valuation(Q[-1])-valuation(P[-1])),
            "exchanged valuation seam")
    require(sum(alpha)==8 and all(rho(w)%13 for w in compositions(5,8)), "empty (5,8) cell")
    return dict(P=P,Q=Q,alpha=alpha,lower=lower,upper=upper)


def whole_trace_repair():
    # Keep the coherent labels of the three-bit witness through its five ordinary edges.
    P=[65,49,37,28,44,68]
    Q=[164,124,94,71,107,161]
    alpha=[2,2,2,1,1]
    h=[valuation(q)-valuation(p) for p,q in zip(P,Q)]
    require(h[-1]==-h[0], "exchanged valuations, not exchanged values")
    ell=[max(-x,0) for x in h]; r=[max(x,0) for x in h]
    first=[alpha[i]-ell[i]+ell[i+1] for i in range(5)]
    second=[alpha[i]-r[i]+r[i+1] for i in range(5)]
    require(min(first+second)>0, "legal reconstruction of both source words")
    w=first+second
    p=profile(w)
    require(p["S"][:5]==[Fraction(P[i]+Q[i]) for i in range(5)], "same ordinary S")
    require(p["U"][0]==Fraction(-249,499), "missing exact M closure")
    require((p["D"],p["M"],p["g"])==(13,499,-249), "full conductor data")
    require(p["P"][0]==Fraction(57011,499) and p["Q"][0]==Fraction(57260,499),
            "rational source reconstructed without false ordinary pairing")
    scaled=profile(w,499)
    require(all(x.denominator==1 for x in scaled["x"]), "reconstruction has denominator 499")
    require(primitive_period(w)==10 and len(set(p["H"]))>1, "primitive changing-height control")
    require(all((499*rho(v))%13 for v in compositions(5,8)), "even same-forcing half cell empty")
    U0,Ut=P[0]-Q[0],P[-1]-Q[-1]
    require(3**5*U0-(1<<8)*Ut==-249, "actual finite path has both boundary values")
    require((1<<8)*(U0+Ut)==p["M"]*U0-p["g"], "unremoved boundary term")
    return dict(P=P,Q=Q,alpha=alpha,h=h,word=w,D=13,M=499,g=-249,
                U0=U0,Ut=Ut,unit_reconstruction_P0="57011/499",
                unit_reconstruction_Q0="57260/499",missing_M_boundary=-49152)


def column_records(R,d,width):
    q=valuation(R)
    G=3*R+d*low(R)
    carry=0; out=[]; seen=0
    for k in range(width):
        b=(R>>k)&1; previous=(R>>(k-1))&1 if k else 0
        injection=(d>>(k-q))&1 if k>=q else 0
        total=b+previous+injection+carry
        output,next_carry=total%2,total//2
        require(output==((G>>k)&1), "every edited full-adder column")
        out.append((b,previous,seen,int(k==q),injection,carry,output,next_carry))
        seen=max(seen,b); carry=next_carry
    require(carry==0 and (R>>width)==(G>>width)==0, "edited terminal zero carry and bit")
    require(seen==1, "a positive finite row")
    if d==1:
        require(all(z[-1] in (0,1) for z in out), "unit carry alphabet")
    return out


def edit_score(P,Q,R,d):
    rows=[]; total_agreement=total_novel=0
    for p,q,r in zip(P,Q,R):
        width=((d+3)*max(p,q,r)).bit_length()+2
        ps,qs,rs=(column_records(n,d,width) for n in (p,q,r))
        agree=[k for k in range(width) if ((p>>k)&1)==((q>>k)&1)!=((r>>k)&1)]
        novel=[k for k in range(width) if rs[k] not in (ps[k],qs[k])]
        total_agreement+=len(agree); total_novel+=len(novel)
        rows.append(dict(agreement_edits=agree,new_columns=novel,width=width))
    return (total_agreement,total_novel),rows


def edit_census(word,d):
    p=profile(word,d); t,a,D=p["t"],p["a"],p["D"]
    P=[int(d*z) for z in p["P"][:t]]
    Q=[int(d*z) for z in p["Q"][:t]]
    require(all(x.denominator==1 for x in p["x"]), "one actual changed-forcing source")
    require(primitive_period(word)==2*t and t%2 and len(set(p["H"]))>1, "brief source shape")
    for i in range(2*t):
        for field in ("P","Q"):
            rr=int(d*p[field][i]); zz=int(d*p[field][(i+1)%(2*t)])
            require(edge(rr,p["alpha"][i],d)==zz, "every complete source edge")
    out=[]
    for forcing in (1,d):
        count=ordinary=box=0; denoms=Counter(); best=None; best_box=None
        for v in compositions(t,a):
            q=[0]
            for i in range(t-1): q.append(q[-1]+v[i]-p["alpha"][i])
            lo=min(q); q=[x-lo for x in q]
            vv,N,RR=target(p,q,forcing)
            require(min(q) == 0 and max(q) <= a-t, "complete canonical height range")
            for i in range(t):
                rotated = p["alpha"][i:t] + p["alpha"][:i]
                require(RR[i] <= Fraction(forcing*(1 << (a-t))*rho(rotated), D),
                        "finite fixed-alpha bound outside the source box")
            count+=1; denoms[RR[0].denominator]+=1
            if N%D: continue
            ordinary+=1
            R=[int(x) for x in RR[:-1]]
            in_box=all(r<P[i]+Q[i] for i,r in enumerate(R)); box+=in_box
            require(all(edge(R[i],p["alpha"][i],forcing)==R[(i+1)%t] for i in range(t)),
                    "complete ordinary literal target")
            E=[R[i]-P[i] for i in range(t)]+[R[0]-Q[0]]
            require(E[-1]-E[0]==P[0]-Q[0], "signed correction exchanges at the original seam")
            require(forcing==d, "no unit target occurs in these tested cells")
            require(D*E[0]==d*sum(p["c"][i]*((1 << q[i])-(1 << p["ell"][i]))
                                 for i in range(t))-(1 << a)*(P[0]-Q[0]),
                    "all cyclic correction equations include U and both conductors")
            for i in range(t):
                require((1 << p["alpha"][i])*E[i+1]==3*E[i]+d*((1 << q[i])-(1 << p["ell"][i])),
                        "every signed correction edge")
            k=Q[0]-R[0]
            require(k and D*k==D*Q[0]-N, "nonzero full D charge")
            per=primitive_period(v)
            require(per<=t<2*t and sum(v[:per])<=a<2*a, "original primitive ranks decrease")
            require(not {R[i]>>q[i] for i in range(t)} & set(p["x"]), "no shared source odd value")
            boundary=all(q[i] in (0,p["H"][i]) for i in range(t))
            phi=None
            if boundary:
                uu=[d*p["U"][i] for i in range(t+1)]
                uh=[Fraction((1 << p["A"][i])*uu[i],3**i) for i in range(t+1)]
                flags=[(-1 if q[i] else 1)*(1 if p["h"][i]>=0 else -1)==-1 for i in range(t)]
                phi=uu[0]; i=0
                while i<t:
                    if not flags[i]: i+=1; continue
                    start=i
                    while i<t and flags[i]: i+=1
                    phi+=uh[i]-uh[start]
                require(3**t*phi==D*k and phi, "both endpoints of every internal switch")
            if forcing==d:
                score,cols=edit_score(P,Q,R,d)
                rec=dict(score=score,R=R,q=q,word=v,E=E,k=k,I=D*k,
                         columns=cols,in_box=in_box,boundary=boundary,
                         Phi=str(phi) if phi is not None else None,
                         novel_forcing_phases=[i for i in range(t) if q[i] not in (0,p["H"][i])])
                key=(*score,R[0])
                if best is None or key<best[0]: best=(key,rec)
                if in_box and (best_box is None or key<best_box[0]): best_box=(key,rec)
        out.append(dict(target_forcing=forcing,words=count,ordinary=ordinary,in_box=box,
                        denominators=dict(sorted(denoms.items())),
                        least_edits=best[1] if best else None,
                        least_box_edits=best_box[1] if best_box else None))
    return dict(forcing=d,t=t,a=a,source_P=P,source_Q=Q,targets=out)


def controls():
    fx=json.loads((EV/"assets/fixtures.json").read_text())
    js=json.loads((EV/"assets/joint_sources.json").read_text())
    inp=[(z["word"],z["forcing"]) for z in js["controls"] if z["forcing"] in (59,2741)]
    inp += [(fx["interior"]["word"],5063),(js["switch_word"],2617)]
    repairs=[edit_census(w,d) for w,d in inp]
    mirror=[]
    for z in js["mirror_controls"]:
        p=profile(z["word"],z["forcing"])
        require(all(x.denominator==1 for x in p["U"]) and
                any(x.denominator!=1 for x in p["S"]), "ordinary U alone cannot form two unit rows")
        require(all(x.denominator!=1 for x in p["P"]+p["Q"]), "unit source rows are nonordinary")
        for i in range(2*p["t"]):
            for field in ("P","Q"):
                R=int(z["forcing"]*p[field][i]); Z=int(z["forcing"]*p[field][(i+1)%(2*p["t"])])
                require(edge(R,p["alpha"][i],z["forcing"])==Z, "actual mirror source full carry diagrams")
        mirror.append(dict(forcing=z["forcing"],unit_S_ordinary=False,unit_U_ordinary=True,
                           unit_PQ_ordinary=False))
    return repairs,mirror


def signed_multiplier_controls():
    out=[]
    for m,d,x0 in ((3,1,-1),(3,1,-5),(3,1,-17),(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        x=x0; values=[]; word=[]
        for _ in range(100):
            require(x not in values, "control closes first at its initial value")
            values.append(x); G=m*x+d; e=valuation(G); word.append(e); x=G//(1 << e)
            if x==x0: break
        require(x==x0 and min(word)>0, "exact primitive literal control cycle")
        require(len(word)%2 or sum(word)%2, "control lacks the even-even primitive antecedent")
        out.append(dict(multiplier=m,forcing=d,start=x0,values=values,word=word,
                        primitive_odd_period=len(word),shortcut_period=sum(word)))
    return out


def check_carry_rounding():
    data = json.loads((EV / "assets/rectification_repairs.json").read_text())
    out = {"interval": interval_witness(), "blocks": block_lemma_tests(),
           "normalized_flow": normalized_flow_tests()}
    require(out["blocks"]["unordered_pairs_with_repeated_block_tests"] == 72049,
            "complete finite block calibration domain")
    for item in data["marginal_witnesses"]:
        out[item["name"]] = marginal_witness(item["alpha"], item["rows"],
                                            item["block"], item["closed_filters"])
    require(signature((65,164),10,4) != signature((68,161),10,4), "fourth bit repairs this seam")
    require(components(65,164,3) == [[0,2],[5,6,7]], "two independent seam components")
    require(components(65,164,4) == [[0,2,5,6,7]], "four bits connect all disagreements")
    out["trace_repair"] = whole_trace_repair()
    census = data["marginal_census"]
    out["complete_marginal_census"] = []
    for expected in census["rows"]:
        rec = exact_marginal_census(census["alpha"], expected["block"])
        require(all(rec[k] == v for k,v in expected.items()), "complete marginal edge and walk counts")
        require(rec["S_bounds"] == census["S_bounds"] and rec["vertices"] == census["vertices"],
                "complete finite marginal vertices and bounds")
        out["complete_marginal_census"].append(rec)
    out["edits"], out["mirrors"] = controls()
    for rec in out["edits"]:
        expected = next(x for x in data["target_counts"] if x["forcing"] == rec["forcing"])
        for result, ordinary, box in zip(rec["targets"],
                (expected["unit_ordinary"], expected["source_ordinary"]), (0, expected["in_box"])):
            require((result["words"], result["ordinary"], result["in_box"])
                    == (expected["words"], ordinary, box), "complete ordinary target edit census")
        best = rec["targets"][1]["least_edits"]
        if expected["least_score"] is None:
            require(best is None, "empty target cell has no least-edit choice")
            continue
        require(list(best["score"]) == expected["least_score"] and
                (best["R"][0], best["k"], best["I"])
                == (expected["R0"], expected["k"], expected["charge"]), "least-edit witness and charge")
        require(best == rec["targets"][1]["least_box_edits"], "global canonical minimum lies in source box")
        if rec["forcing"] == 2617:
            require(all(list(best[k]) == v for k,v in data["least_edit_2617"].items()),
                    "every signed row of the 2617 least-edit target")
    out["signed_multiplier_controls"] = signed_multiplier_controls()
    return out
