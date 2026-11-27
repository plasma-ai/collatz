"""Reproduce the source-conditioned first tests and their exact finite scope.
Checks seven known B calibrations and every one of their 366 ternary conditions,
all 21 five-of-seven output words, five pure/full source residue comparisons,
the later J=7 addition, a unit-pivot census through length 17, a no-00 boundary
probe through length 14, two literal high-slope counterexamples, complete first-join probes through
4000 in the native map and 100 in the minus map, and four native
mixed inverse controls at their stated odd ceilings. Integer/Fraction arithmetic.
Run from the repository root with uv run --no-sync python and this file's path.
Default and --quick have the same full coverage, normally under one minute and
2 GiB. Dependencies: tools.Checker, local inverse_bank.py, the retained parent
odd_state_alphabet.py, and local assets. No large below-floor CSP search is rerun.
Finite tests do not imply acquisition or arbitrary-H2 coverage. The four linked
claim evidence entry points separately check the retained mathematical claims.
"""
from fractions import Fraction
from importlib.util import spec_from_file_location, module_from_spec
from itertools import product
import json
from pathlib import Path
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def load(name,path):
    spec = spec_from_file_location(name,path)
    if spec is None or spec.loader is None:
        raise RuntimeError("retained module unavailable")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


bank = load("source_inverse_bank",HERE/"util/inverse_bank.py")
osa = load("parent_odd_state_alphabet",HERE.parents[1]/"evidence/util/odd_state_alphabet.py")


def require(condition,message):
    if not condition:
        raise RuntimeError(message)


def model_checks():
    expected = json.loads((HERE/"assets/models.json").read_text())
    require(sorted(osa.OUT.values()) == expected["output_words"] and len(osa.OUT) == 21,
            "complete five-of-seven output alphabet")
    require([row["M"] for row in expected["models"]] == [1,3,5,9,23,27,115], "seven-model domain")
    for record in expected["models"]:
        modulus = record["M"]
        solution = osa.solve(modulus,68*modulus)
        require(solution is not None, "known B calibration")
        denominator = 128*modulus
        states = []
        for residue in range(modulus):
            for e in (0,1):
                beta = Fraction(solution[2*residue+e],denominator)
                require(beta == Fraction(-(75 if e==0 else 55),32), "B offset")
                x0 = osa.RES[e]+128*(((residue-osa.RES[e])*pow(128,-1,modulus))%modulus)
                b0 = Fraction(17*x0,32)+beta
                require(b0.denominator == 1, "integral paired output")
                b0 = int(b0)
                if modulus%3 == 0:
                    condition = {"kind":"all" if b0%3 == 2 else "none"}
                else:
                    k = ((2-b0)*pow(68*modulus,-1,3))%3
                    condition = {"kind":"source","residue":x0+denominator*k,
                                 "modulus":3*denominator}
                    require((b0+68*modulus*k)%3 == 2, "extra odd source refinement")
                states.append({"r":residue,"e":e,"x_residue":x0,"x_modulus":denominator,
                    "B_offset":str(beta),"extra_condition":condition,
                    "inverse_slope_at_block":"17/48","inverse_offset_at_block":str((2*beta-1)/3),
                    "positive_iff":"17*x > "+str(91 if e==0 else 71)})
        require(states == record["states"], "every retained state condition")
    prices = [str(Fraction(17,48)*Fraction(243,128)**j) for j in range(4)]
    require(prices == expected["original_slopes"], "pullback to original source price")


def residue_checks():
    word = list(map(int,"1101110"))
    for j, npure, nfull in [(2,4,4),(4,37,38),(6,335,349),(7,1008,1077),(9,9075,9803)]:
        pure,_,_ = bank.pure_classes(word,j)
        full,_ = bank.full_classes(word,j)
        require(pure <= full and len(pure)==npure and len(full)==nfull,
                ("complete bounded-digit comparison",j))
    first,_ = bank.full_classes(word,7)
    later,_ = bank.full_classes(word*3,7)
    require(first <= later and len(later-first)==2 and 819 in later-first,
            "later source adds ternary classes")


def unit_pivot_checks():
    for length in range(3,18):
        groups = {}
        for word in product((0,1),repeat=length):
            odds = sum(word)
            c = bank.carry(word,3)
            key = odds,c%3**odds
            if key not in groups:
                groups[key] = (c,c,word)
            else:
                lo,hi,u = groups[key]
                groups[key] = (min(lo,c),max(hi,c),word if c>hi else u)
        for (odds,_),(lo,hi,u) in groups.items():
            if hi==lo or u[:2]!=(1,1):
                continue
            if any(3**sum(u[:r]) < 2**r for r in range(1,length+1)):
                continue
            d = (hi-lo)//3**odds
            require(d%3 == 0, ("unit-pivot alternative class",length,u,d))


def boundary_probe():
    for length in range(1,15):
        values = [(word,bank.carry(list(map(int,word)),3),word.count("1"))
                  for bits in product("01",repeat=length) for word in ["".join(bits)]]
        maxima = {}
        for word,c,odds in values:
            key = odds,c%3**odds
            maxima[key] = max(maxima.get(key,0),c)
        for word,c,odds in values:
            if not word.startswith("1") or "00" in word or 3**odds <= 2**length:
                continue
            for output_odds in range(length+1):
                require(maxima.get((output_odds,c%3**output_odds),c) <= c,
                        ("negative integer-boundary constant",word,output_odds))


def control_checks():
    rows = json.loads((HERE/"assets/controls.json").read_text())
    require([(r["q"],r["c"],r["n"],r["t"]) for r in rows] ==
            [(3,-1,5,12),(3,-1,17,22),(5,1,5,15),(5,1,17,14)], "native control domain")
    for row in rows:
        actual = bank.search_actual(row["n"],row["t"],row["Amax"],row["q"],row["c"])
        require(actual.get("paid") is False and all(actual[k]==row[k] for k in actual),
                "complete native search at its specified ceiling")
        cycle = row["cycle"]
        require(all(bank.step(x,row["q"],row["c"])==cycle[(i+1)%len(cycle)]
                    for i,x in enumerate(cycle)), "literal native cycle")
        multiplier = Fraction(row["q"]**sum(x%2 for x in cycle),2**len(cycle))
        require(multiplier == Fraction(row["cycle_multiplier"]), "cycle multiplier")


def literal_offset_checks():
    for n,t,m,length,expected in [(8,3,7,11,Fraction(256,243)),(75,11,72,16,Fraction(32,27))]:
        u = bank.word_of(n,t,3,1)
        w = bank.word_of(m,length,3,1)
        x,y = n,m
        for _ in u:
            x = bank.step(x,3,1)
        for _ in w:
            y = bank.step(y,3,1)
        slope = Fraction(2)**(length-t)*Fraction(3)**(sum(u)-sum(w))
        require(0<m<n and x==y and slope==expected>1, "literal payment at slope above one")



def first_join_probe():
    for q,c,limit,expected_cases in [(3,1,4000,2046),(3,-1,100,47)]:
        seen_bank = {}
        cases = 0
        for n in range(1,limit+1):
            path,seen,odds,y = [],set(),0,n
            while y not in seen:
                require(len(path)<=100000, "no complete cycle certificate within runtime guard")
                seen.add(y)
                path.append((y,odds))
                odds += y%2
                y = bank.step(y,q,c)
            for t,(x,source_odds) in enumerate(path):
                if x not in seen_bank:
                    continue
                m,length,output_odds = seen_bank[x]
                if m<n and all(value>=n for value,_ in path[:t+1]):
                    cases += 1
                    slope = Fraction(2)**(length-t)*Fraction(q)**(source_odds-output_odds)
                    require(slope<1, "first pre-descent literal hit has large slope")
                break
            for length,(x,output_odds) in enumerate(path):
                seen_bank.setdefault(x,(n,length,output_odds))
        require(cases==expected_cases, "exact finite first-join domain")


def main():
    evidence_parser(__doc__ or "").parse_args()
    checker = Checker()
    for name,job in [("seven calibrations and all 366 odd conditions",model_checks),
                     ("pure and complete finite residue banks",residue_checks),
                     ("unit-pivot source-class repair through length 17",unit_pivot_checks),
                     ("no-adjacent-zero boundary probe through length 14",boundary_probe),
                     ("native mixed inverse controls",control_checks),
                     ("literal high-slope payment examples",literal_offset_checks),
                     ("finite first-join pre-descent probe",first_join_probe)]:
        try:
            job()
        except Exception as error:
            checker.check(name,False,str(error))
        else:
            checker.check(name,True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
