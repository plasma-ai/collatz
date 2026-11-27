"""Exact finite evidence for L3607 reset indices and L3608 toll records.

Checks integer/Fraction identities and independently evaluates endpoint bits.
No exponent tail or infinite H1 claim is inferred from the finite sample.
"""

from fractions import Fraction as F
from pathlib import Path
import importlib.util
import random

from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parents[5]


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def v2(n):
    require(n > 0, "positive valuation")
    return (n & -n).bit_length() - 1


def load_control():
    path = ROOT / "wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/main.py"
    spec = importlib.util.spec_from_file_location("control", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.control()


def complete_orbit(seed, limit=300000):
    out = [seed]
    while out[-1] != 1 and len(out) < limit:
        x = out[-1]
        out.append((3*x+1)//2 if x % 2 else x//2)
    require(out[-1] == 1, "finite termination certificate")
    return out + [2, 1, 2, 1]


def pd_anchors(orbit):
    best = -10**20
    anchors = []
    for t in range(len(orbit)-1, -1, -1):
        d = v2(orbit[t]+1)
        score = 3*d-2*t
        if score >= best and d and (not t or orbit[t-1] % 2 == 0):
            anchors.append(t)
        best = max(best, score)
    return sorted(anchors)


def row(orbit, start, target):
    require(orbit[start] % 2 == 0 and target > start, "even start, later target")
    B = orbit[start]+1
    a, eps, D = 0, F(0), 0
    for t in range(target-start):
        if orbit[start+t] % 2:
            a += 1
            D *= 3
        else:
            eps += F(1 << t, 3**a)
            D += 1 << t
    y = orbit[target]+1
    d = v2(y)
    m = y >> d
    K = target-start+d
    n = 3**a * B
    require((m << K) == n+D and D == eps*3**a, "exact positive affine/toll identity")
    require(F(D, 1 << K) == eps*m/(B+eps), "real normalized toll identity")
    rem = D % (1 << K)
    exact = D % (1 << (K+1))
    require(exact == ((1 << K)-n) % (1 << (K+1)), "exact offset")
    segment = K-rem.bit_length()
    actual_segment = 0
    z = n-1
    while actual_segment < K and ((z >> (K-1-actual_segment)) & 1):
        actual_segment += 1
    require(segment == actual_segment, "top segment below the specified bit")
    record = max(0, K-exact.bit_length())
    require(record == (segment if ((z >> K) & 1) == 0 else 0), "endpoint parity")
    if record:
        bottom = K-record
        require(((z >> bottom) & ((1 << record)-1)) == (1 << record)-1, "all-one record")
        require(((z >> (bottom-1)) & 1) == 0 and ((z >> K) & 1) == 0, "maximal record endpoints")
    structural = D < (1 << K)
    if structural:
        require(exact == D and m <= B and (1 << record) < B+1, "structural source-height bound")
    return {"a":a, "K":K, "D_bits":D.bit_length(), "structural":structural,
            "segment":segment, "record":record, "quotient_parity":(D >> K) % 2,
            "score100":100*(record-12)-a}


def crt_orbit():
    h, L, d, d0, G, D = 256, 1024, 128, 32, 160, 128
    q3, q2 = 3**d0, 1 << (D+2)
    r3 = ((pow(2,G,q3)-1)*pow(pow(2,G+d,q3),-1,q3)) % q3
    r2 = (((1 << (D+1))-1)*pow(3**d,-1,q2)) % q2
    residue = r2+q2*((r3-r2)*pow(q2,-1,q3) % q3)
    modulus = q2*q3
    cap = (1 << L)//3**h
    m = residue+modulus*((cap-residue)//modulus)
    B = (m << (G+d))-((1 << G)-1)
    require(B % q3 == 0, "integral incoming run")
    seed = ((B//q3) << d0)-1
    orbit = complete_orbit(seed)
    anchors = [0,d0+G,d0+G+d+1]
    require(set(anchors) <= set(pd_anchors(orbit)), "three global pd CRT anchors")
    return orbit, anchors


def main():
    evidence_parser(__doc__ or "", quick=False).parse_args()
    checker = Checker()
    results = {}
    orbit, anchors, depths = load_control()
    start = anchors[0]+depths[0]
    deep = [row(orbit,start,t) for t in anchors[1:]]
    require(sum(r["quotient_parity"] for r in deep) == 8, "eight canonical mismatches")
    results["deep_visibility"] = deep
    s, p = 12,F(1,100)
    gains = [F(depths[i+1]-s)-1 for i in range(len(depths)-1)]
    j = len(gains)-1
    drift = sum(gains[i]-p*depths[i+1] for i in range(j))
    shifted = sum(gains[i+1]-p*depths[i+1] for i in range(j))
    results["reset_check"] = {"j":j, "N":anchors[j]+depths[j]-start,
                              "drift":str(drift), "shifted_lower_before_H0":str(shifted)}
    require(shifted-drift == gains[j]-gains[0], "reset index shift")

    # A positive scalar potential can descend while the same identity holds.
    X = [F(7-i) for i in range(7)]
    H = [x-1 for x in X]
    g = [F(1)]*7
    R = [X[i+1]-H[i] for i in range(6)]
    T = X[0]+sum(-g[i]+R[i] for i in range(6))
    require(all(r == 0 for r in R) and T == X[6] == 1, "identity permits genuine negative drift")
    results["scalar_descent"] = {"initial":7,"final":1,"all_remainders":0}

    # Both positive original-bank records in L3601 are unreduced structural tolls.
    pole = []
    for a,K,D in [(0,129,1),(128,258,3**128+(1 << 129))]:
        require(D < (1 << K), "L3601 structural, without canonical wrap")
        length = K-D.bit_length()
        pole.append({"a":a,"K":K,"D_bits":D.bit_length(),"record":length,
                     "q_minus_one_lower":str(F(length-1)-F(a,100))})
    require([r["q_minus_one_lower"] for r in pole] == ["127","1318/25"], "retained pole record enclosures")
    results["L3601"] = pole

    crt, ac = crt_orbit()
    results["CRT"] = [row(crt,32,t) for t in ac[1:]]
    results["CRT"][0]["gap_odd_count"] = sum(x % 2 for x in crt[32:192])
    require(results["CRT"][0]["gap_odd_count"] == 0, "G=160 control is a pure-even stretch")

    mixed = []
    for seed in [27,97,871,6171,837799,63728127]:
        orb = complete_orbit(seed)
        anc = pd_anchors(orb)
        for c,c1 in zip(anc,anc[1:]):
            e = c+v2(orb[c]+1)
            o = sum(x % 2 for x in orb[e:c1])
            if o and c1>e:
                r = row(orb,e,c1)
                r.update(seed=seed,c=c,c_next=c1,G=c1-e,o=o)
                mixed.append(r)
    require(mixed, "actual pd stretches with shallow odd letters tested")
    results["mixed_pd_count"] = len(mixed)
    results["mixed_pd_sample"] = mixed[:5]

    rng = random.Random(3608)
    checks, mismatch = 0, None
    for _ in range(120):
        seed = rng.randrange(2,1 << rng.randrange(5,81))
        orb = [seed]
        for _ in range(180):
            x = orb[-1]
            orb.append((3*x+1)//2 if x % 2 else x//2)
        start = next(i for i,x in enumerate(orb[:80]) if x % 2 == 0)
        for target in range(start+1,min(start+81,len(orb))):
            r = row(orb,start,target)
            checks += 1
            if r["segment"] and not r["record"] and mismatch is None:
                mismatch = dict(seed=seed,start=start,target=target,**r)
    results["random_exact_checks"] = checks
    results["segment_not_record_example"] = mismatch

    small = row(complete_orbit(36),0,8)
    require(small["a"] == 4 and small["K"] == 9
            and small["segment"] == 2 and small["record"] == 0,
            "actual anchor has a segment but no endpoint record")
    checker.check("all nineteen deep-chain records and eight endpoint mismatches",
                  len(deep) == 19 and sum(r["quotient_parity"] for r in deep) == 8)
    checker.check("structural records stop after the first two on this control",
                  [r["structural"] for r in deep] == [True,True]+[False]*17)
    checker.check("shifted-reset drift and mandatory lower term retain every index",
                  drift == F(891063,100) and shifted == F(891363,100))
    checker.check("reset identity permits finite genuine descent",T == 1)
    checker.check("both L3601 positive records are structural",
                  [r["record"] for r in pole] == [128,55])
    checker.check("CRT dictionary includes the grouped 128-odd prefix",
                  results["CRT"][0]["a"] == 0 and results["CRT"][0]["record"] == 128
                  and results["CRT"][1]["a"] == 128 and results["CRT"][1]["record"] == 54)
    checker.check("complete mixed pd gaps retain their shallow odd steps",len(mixed) == 45)
    checker.check("deterministic exact identity sample",checks == 9600 and mismatch is not None)
    checker.check("small actual anchor distinguishes the two moduli",small["record"] == 0)
    repeated = complete_orbit(83)
    repeated_pd = set(pd_anchors(repeated))
    checker.check("one actual orbit repeats its pd odd part at a larger depth",
                  {0,26} <= repeated_pd and repeated[0] == 83 and repeated[26] == 167
                  and (repeated[0]+1)//4 == (repeated[26]+1)//8 == 21)

    # First finite stages of the explicit formal-word control in reset_storage.
    # No integer realizer is claimed or constructed for this word.
    word_depths = [d for d in (100,300,900) for _ in range(100)]
    word_gaps = [2*d if i % 100 == 99 else 1 for i,d in enumerate(word_depths)]
    time = odd_count = even_count = 0
    previous_score = None
    tail_failures = 0
    for i,(d,gap) in enumerate(zip(word_depths,word_gaps,strict=True)):
        score = 3*d-2*time
        require(previous_score is None or score <= previous_score, "nonincreasing formal anchor scores")
        previous_score = score
        next_d = word_depths[i+1] if i+1 < len(word_depths) else 2700
        clearance = 3*next_d-2*gap
        require(0 < clearance <= 5*d, "formal pd clearance with every gap paid")
        require((clearance+4)//5 >= (3*d+2)//5, "formal minimum pd depth")
        odd_count += d
        even_count += gap
        require(10*even_count <= odd_count, "real convergence density at the worst block cut")
        if gap == 2*d:
            require((1 << gap)-1 > 3**d, "moving real tail exceeds the proposed zero-block scale")
            tail_failures += 1
        time += d+gap
    checker.check("formal H1 real-series control retains all three bad moving tails",
                  tail_failures == 3 and 3**10 > 2**11)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
