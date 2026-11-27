"""Exact author evidence for the integral conductor systems research.

Checks H37, rational half-cell and ordinary block transfer guards;
the 60 specified minimum-transfer samples and named integer controls;
383 complete small prime-cell norm tests; the five complete three-fold cells;
and all 122 single and 7320 double signed monomial norm corrections on the
retained L1056 word. The written L2220 proof supplies the universal theorem.

Uses integer and Fraction arithmetic, SymPy only for small primality checks,
tools.Checker, and the maintained L1056 determinant/normalization helpers.
The default run is full, typically two to five minutes. --part runs only the
named section and reports partial coverage. No cached result is an input.
Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/integral_conductor_systems/evidence/main.py
"""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
import importlib.util
import json
import random

from tools import Checker, evidence_parser
from util.affine import cycle, delta, rho, rot, transfer, segment_change

EVIDENCE = Path(__file__).resolve().parent
HERE = EVIDENCE / "output"
checker = Checker(quiet=True)


def need(ok, label):
    if not checker.check(label, bool(ok)):
        raise ValueError(label)


def orbit(e, q=3, c=1):
    d = delta(e, q)
    r = rho(e, q)
    out = []
    for a in e:
        out.append(Q(c*r, d))
        need((q*r+d) % (1 << a) == 0, "rotation integer numerator")
        r = (q*r+d) >> a
    need(r == rho(e, q), "closure")
    return out


def primitive(e):
    return all(tuple(e) != tuple(e[:s])*(len(e)//s)
               for s in range(1, len(e)) if len(e) % s == 0)


def compositions(a, k):
    for cuts in combinations(range(1, a), k-1):
        yield tuple(b-a for a, b in zip((0,)+cuts, cuts+(a,)))


def transfer_test():
    rng = random.Random(222024)
    records = []
    for k, a in ((41,65), (306,485)):
        for trial in range(30):
            e = [(i+1)*a//k-i*a//k for i in range(k)]
            for _ in range(trial):
                j = rng.choice([j for j, t in enumerate(e) if t > 1])
                i = rng.randrange(k)
                e[i] += 1
                e[j] -= 1
            x = orbit(e)
            m = min(range(k), key=x.__getitem__)
            e = rot(e, m)
            x = orbit(e)
            need(x[0] == min(x), "minimum anchor")
            need(x[0] > 1, "all 60 declared samples have minimum above one")
            if x[0] > 1:
                need(e[0] == 1 and e[-1] >= 2, "minimum letters")
            # The minimum-adjacent transfer: take one exponent from the
            # incoming letter, place it on the outgoing letter.
            ep = transfer(e, 0, k-1)
            change = rho(ep)-rho(e)
            need(change == segment_change(e,0,k-1), "transfer numerator")
            # The anchor straddles the changed edge: the formula includes
            # rho itself. Only under source integrality does the new class
            # reduce to the unit -3^(k-1).
            need(change == rho(e)-3**(k-1), "anchored adjacent formula")
            xp = orbit(ep)
            if trial == 0:
                need(min(xp)==min(x) and max(xp)==max(x),
                     "mechanical transfer preserves both extrema")
            records.append({"K": k, "A": a, "trial":trial,
                            "min": str(x[0]), "new_min":str(min(xp)),
                            "minimum_decreases": min(xp) < x[0],
                            "maximum_decreases": max(xp) < max(x),
                            "new_denominator": xp[0].denominator})
        print("minimum transfer", k, a,
              {key: sum(r[key] for r in records if r["K"] == k)
               for key in ("minimum_decreases", "maximum_decreases")}, flush=True)
        need(sum(r["maximum_decreases"] for r in records if r["K"] == k) == 29,
             "declared maximum decrease count")
        need(sum(r["minimum_decreases"] for r in records if r["K"] == k)
             == (2 if k == 41 else 6), "declared minimum decrease count")
        need(not records[-30]["maximum_decreases"] and
             not records[-30]["minimum_decreases"], "mechanical extrema do not decrease")
    controls = [("trivial 3x+1",(2,),3,1),
                ("even forcing",(2,),3,2),
                ("negative 1",(1,),3,1),
                ("negative 5",(1,2),3,1),
                ("positive 3x-1 5",(1,2),3,-1),
                ("negative 17",(1,1,1,2,1,1,4),3,1),
                ("positive 3x-1 17",(1,1,1,2,1,1,4),3,-1),
                ("positive 5x+1 13",(1,1,5),5,1),
                ("positive 5x+1 17",(1,3,3),5,1),
                ("positive 3x+59",(1,1,1,1,1,5),3,59)]
    for name,e,q,c in controls:
        d=delta(e,q)
        x=orbit(e,q,c)
        need(all(t.denominator==1 for t in x), name)
        tested=0
        for j,t in enumerate(e):
            if t<2 or len(e) == 1: continue
            for i in range(len(e)):
                if i == j: continue
                ep=transfer(e,i,j)
                need(rho(ep,q)-rho(e,q) == segment_change(e,i,j,q),
                     "general multiplier exact segment change")
                if (i-j) % len(e) not in (1,len(e)-1): continue
                d=delta(e,q)
                changed=orbit(ep,q,c)
                need(all(t.denominator==abs(d)//gcd(abs(d),c) for t in changed),
                     "exact adjacent denominator")
                tested+=1
        print(name,"adjacent transfers",tested,"denominator",abs(d)//gcd(abs(d),c))
    for word, expected in (((1,2,1,1,1,4),185),((1,1,1,2,1,4),149)):
        need(orbit(word,c=59)[0] == expected, "forcing-59 nonadjacent target")
        need(all(x.denominator == 1 for x in orbit(word,c=59)),
             "forcing-59 whole target integral")
    need(rho((1,3,3),5)-rho((1,1,5),5) == 12, "5x+1 two-unit control")
    cell = list(compositions(8,5))
    need(len(cell) == 35 and all(rho(e) % 13 for e in cell),
         "complete (5,8) cell has no integer numerator")
    e = (4,1,1,1,1)
    need(gcd(rho(transfer(e,1,0))-rho(e),13) == 1,
         "legal generator is a unit despite cell nonclosure")
    need({max(orbit(e)) for e in compositions(5,3)} == {Q(37,5),Q(49,5)},
         "complete (3,5) rational maxima")
    (HERE/"transfer_results.json").write_text(json.dumps(records,indent=2)+"\n")


def norm_module():
    p = EVIDENCE.parents[3] / "theory/g0_cycles/L1056_small_raw_cycle_norm/evidence/main.py"
    spec=importlib.util.spec_from_file_location("norm_evidence",p)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def norm_test():
    m=norm_module()
    e = tuple(json.loads((EVIDENCE / "assets/l1056_word.json").read_text()))
    need((len(e), sum(e)) == (61, 97) and min(e) >= 1 and primitive(e),
         "retained primitive L1056 word domain")
    f,v=m.normalize(m.shell(e))
    n=abs(m.norm(f)); d=delta(e)
    need(n==8410066209171275866270308341683, "L1056 norm recomputed")
    need(d==31282850202880064644204601069 and
         rho(e)==2652452537590595843768498026207, "L1056 conductor and numerator")
    need(n%d==26262354799418541623475255191 and gcd(n,d)==1 and
         rho(e)%d==24693120548670413655311536411, "L1056 exact norm divisibility data")
    print("L1056",{"norm":n,"Delta":d,"norm_mod_Delta":n%d,
                   "gcd_norm_Delta":gcd(n,d),"rho_mod_Delta":rho(e)%d},flush=True)
    # First test for accidental norm divisibility at a different conjugate.
    # Small coprime cells, exact resultant by the original determinant code.
    from sympy import isprime
    wrong=[]; rows=[]
    for k in range(2,9):
        for a in range(k+1,2*k+1):
            d=(1<<a)-3**k
            if d<2 or gcd(k,a)!=1 or not isprime(d): continue
            count=passing=wrong_count=0
            for e in compositions(a,k):
                f,v=m.normalize(m.shell(e))
                n=abs(m.norm(f))
                count+=1
                if n%d==0:
                    passing+=1
                    if rho(e)%d:
                        wrong_count+=1
                        if len(wrong)<5: wrong.append({"word":e,"Delta":d,"norm":n,
                                                      "rho_mod_Delta":rho(e)%d})
            rows.append((k,a,count,passing,wrong_count))
            print("prime-cell norm test",rows[-1],flush=True)
    print("wrong-conjugate witnesses",wrong,flush=True)
    need(rows == [(3,5,6,0,0),(4,7,20,0,0),(5,8,35,0,0),
                  (5,9,70,0,0),(6,11,252,0,0)], "complete five prime-cell norm census")
    (HERE/"norm_results.json").write_text(json.dumps({"rows":rows,"wrong":wrong},indent=2)+"\n")


def fold_data(e,g):
    k=len(e); a=sum(e)//g; n=k//g
    pref=[0]
    for t in e: pref.append(pref[-1]+t)
    odd=[]; v=[]; shapes=[]
    for i in range(n+1):
        powers=[pref[i+j*n]-j*a for j in range(g)]
        low=min(powers)
        z=sum(1<<(s-low) for s in powers)
        v2=(z&-z).bit_length()-1
        odd.append(z>>v2); v.append(low+v2)
        shapes.append(sorted(s-low for s in powers))
    if len(set(odd))!=1: return None
    f=tuple(v[i+1]-v[i] for i in range(n))
    need(min(f)>=1 and sum(f)==a,"literal exponents")
    return {"target":f,"odd_weight":odd[0],"shapes":shapes,
            "changing_shape":len(set(map(tuple,shapes)))>1,
            "coprime":gcd(odd[0],(1<<a)-3**n)==1}


def verify_fold(e,g,data):
    n=len(e)//g; a=sum(e)//g
    x=orbit(e)
    f=data["target"]; z=orbit(f)
    pref=[0]
    for t in e: pref.append(pref[-1]+t)
    for i in range(n):
        weights=[Q(2)**(pref[i+j*n]-pref[i]-j*a) for j in range(g)]
        average=sum(weights[j]*x[i+j*n] for j in range(g))/sum(weights)
        need(average==z[i],"literal folded orbit")


def folds_test():
    rows=[]; examples=[]; obstruction=None
    expected = [(10,10,9,0),(462,96,84,6),(3003,204,198,18),
                (167960,1676,1656,216),(817190,3155,3120,420)]
    for n,a in ((1,2),(2,4),(3,5),(4,7),(5,8)):
        counts={"all":0,"fold":0,"primitive_fold":0,"changing":0,"coprime_changing":0}
        for e in compositions(3*a,3*n):
            counts["all"]+=1
            d=fold_data(e,3)
            if d is None: continue
            counts["fold"]+=1
            if not primitive(e): continue
            counts["primitive_fold"]+=1
            if not d["changing_shape"]: continue
            counts["changing"]+=1
            if d["coprime"]: counts["coprime_changing"]+=1
            if len(examples)<12 or (d["coprime"] and not any(x["coprime"] for x in examples)):
                verify_fold(e,3,d)
                examples.append({"word":e,**d})
            if not d["coprime"] and obstruction is None:
                verify_fold(e,3,d)
                obstruction={"word":e,**d}
        rows.append({"n":n,"a":a,**counts})
        need(tuple(counts[key] for key in ("all","fold","primitive_fold","changing"))
             == expected[len(rows)-1], "complete trace-cell census counts")
        need(counts["coprime_changing"] == counts["changing"],
             "every changing-shape fold in the stated census passes mass gcd")
        print("three-fold first test",rows[-1],flush=True)
    print("changing-shape examples",examples,flush=True)
    print("noncoprime fold",obstruction,flush=True)
    (HERE/"fold_results.json").write_text(json.dumps({"rows":rows,"examples":examples,
        "obstruction":obstruction},indent=2)+"\n")


def corrections_test(pairs=False):
    """Test a new direct-norm descent, not the already refuted energy descent.

    This is a complete set of 122 radius-one signed monomial corrections to
    the fixed L1056 representative; it is not a uniform selector.
    """
    m=norm_module()
    e = tuple(json.loads((EVIDENCE / "assets/l1056_word.json").read_text()))
    need((len(e), sum(e)) == (61, 97) and min(e) >= 1 and primitive(e),
         "retained primitive L1056 word domain")
    k=len(e); d=delta(e)
    f,_=m.normalize(m.shell(e))
    p=[x-y for x,y in zip(m.alpha_shift(f,1),f)]
    p,_=m.normalize(p)
    base=abs(m.norm(p));best=base;winning=[];decreases=[];columns=[]
    need(base==8410066209171275866270308341683 > d,
         "specified initial norm exceeds conductor")
    need(sum(bool(x) for x in p)==21 and all(abs(x)<=1 for x in p),
         "21-term ternary starting representative")
    singles=0
    for j in range(k):
        unit=[int(i==j) for i in range(k)]
        column=[2*x-3*y for x,y in zip(m.alpha_shift(unit,sum(e)-k),unit)]
        columns.append(column)
        for t in (-1,1):
            candidate=[a+t*b for a,b in zip(p,column)]
            normalized,v=m.normalize(candidate)
            norm=abs(m.norm(normalized))
            singles+=1
            need(norm>0 and norm%2==1, "normalized field norm positive odd")
            need(norm>=base, "no signed single-monomial correction lowers norm")
            if norm<base: decreases.append((j,t,norm,v))
            if norm<d: winning.append((j,t,norm,v))
            best=min(best,norm)
        if j%10==0: print("correction search",j,"best",best,flush=True)
    need(singles==122 and not decreases and not winning,
         "complete signed single correction coverage")
    out={"base":base,"Delta":d,"best":best,"decreases":decreases,"winning":winning}
    print("direct norm correction first test",out,flush=True)
    (HERE/"correction_results.json").write_text(json.dumps(out,indent=2)+"\n")
    if pairs:
        tested=0;best_pair=None
        for j in range(k):
            for l in range(j+1,k):
                for t in (-1,1):
                    for s in (-1,1):
                        candidate=[a+t*b+s*c for a,b,c in zip(p,columns[j],columns[l])]
                        normalized,v=m.normalize(candidate)
                        norm=abs(m.norm(normalized));tested+=1
                        need(norm>0 and norm%2==1,"pair correction norm positive odd")
                        need(norm>=base,"no signed two-position correction lowers norm")
                        if norm<best:
                            best=norm;best_pair=(j,t,l,s,norm,v)
                            print("improved pair",best_pair,flush=True)
            if j%10==0: print("pair progress",j,tested,"best",best,flush=True)
        need(tested==7320 and best_pair is None and best==base,
             "complete signed two-position correction coverage")
        out={"base":base,"Delta":d,"best":best,"best_pair":best_pair,"tested":tested}
        print("pair correction first test",out,flush=True)
        (HERE/"pair_correction_results.json").write_text(json.dumps(out,indent=2)+"\n")


def main():
    parser = evidence_parser(__doc__.splitlines()[0], quick=False)
    parser.add_argument("--part", choices=["all", "guards", "transfer", "norm", "folds", "corrections", "pairs"], default="all")
    args = parser.parse_args()
    HERE.mkdir(exist_ok=True)
    if args.part == "all":
        print("FULL declared finite coverage", flush=True)
        guards_test()
        transfer_test()
        norm_test()
        folds_test()
        corrections_test(pairs=True)
    else:
        print("PARTIAL coverage:", args.part, flush=True)
        {"guards": guards_test, "transfer": transfer_test, "norm": norm_test, "folds": folds_test,
         "corrections": corrections_test, "pairs": lambda: corrections_test(True)}[args.part]()
    return checker.finish()


def guards_test():
    from util import h37, macro_control, small_controls

    for module in (small_controls, macro_control, h37):
        need(module.main() == 0, "retained transfer guard: " + module.__name__)


if __name__ == "__main__":
    raise SystemExit(main())
