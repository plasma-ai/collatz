"""Exact multi-cut inventory tests on complete finite integer words.

Run from the repository root. Each test retains its one initial integer;
different test seeds are finite controls, never a fixed-source H1 witness.
"""
import itertools
import json
import math

from checks import require
from chain import lg, out
from fractional_carry import toll
from positive_compression import actual, fixture


def profile(ch, end):
    ms = ch["banks"]
    B = out(ms[end])
    caps = [out(toll(ch, j, end)) for j in range(end)]
    gs = [math.gcd(out(ms[j]), B) for j in range(end)]
    require(gs == [math.gcd(B, F) for F in caps], "all cuts use the same endpoint content")
    count = 0
    for cuts in itertools.combinations(range(end), min(end, 4)):
        prod = math.prod(gs[j] for j in cuts)
        pair = math.prod(math.gcd(out(ms[j]), out(ms[l])) for j, l in itertools.combinations(cuts, 2))
        require(B * pair % prod == 0, "multi-cut inventory divisibility")
        for j, l in itertools.combinations(cuts, 2):
            E = out(toll(ch, j, l))
            require(E % math.gcd(gs[j], gs[l]) == 0, "overlap pays its bridge")
        count += 1
    return caps, gs, count


def saturate(name, ds, sts):
    base = fixture(ds, sts)
    k = base["k"]
    caps, _, _ = profile(base, k)
    I = math.lcm(*caps)
    # M -> M+2^(K+1)t preserves every prescribed parity letter,
    # including the odd final bank, and sends m_k -> m_k+2*3^D t.
    step = 2 * 3 ** base["D"]
    t = (-base["banks"][-1] * pow(step, -1, I)) % I if I > 1 else 0
    M = base["banks"][0] + (t << (base["K"] + 1))
    ch = fixture(ds, sts, M)
    require(ch["banks"][-1] == base["banks"][-1] + step*t, "one-source endpoint transport")
    _, gs, count = profile(ch, k)
    require(gs == caps, "all earlier-cut capacities are simultaneously saturated")
    for end in range(1, k + 1):
        profile(ch, end)
    overlaps = [math.gcd(gs[j], gs[l]) for j,l in itertools.combinations(range(k), 2)]
    print(json.dumps(dict(test="simultaneous_saturation", name=name, resets=k,
                         clock=ch["K"], log_source=lg(M), log_endpoint=lg(ch["banks"][-1]),
                         log_inventory=lg(I), sum_log_gcd=sum(map(lg, gs)),
                         largest_overlap=max(overlaps, default=1),
                         capacities=gs if k <= 8 else None, inventory_checks=count)), flush=True)
    return ch


def gcd_patterns():
    ds, sts = [2]*5, [[0]]*4
    base = fixture(ds, sts)
    caps, _, _ = profile(base, base["k"])
    I = math.lcm(*caps)
    # It suffices to prescribe the common endpoint residue mod I;
    # all cut gcds then follow without independent cut congruences.
    residues = [0, 1, 5, 17, 25, 217, I-1]
    for r in residues:
        r %= I
        t = ((r-base["banks"][-1])*pow(2*3**base["D"], -1, I)) % I
        M = base["banks"][0] + (t << (base["K"]+1))
        ch = fixture(ds, sts, M)
        _, gs, _ = profile(ch, base["k"])
        require(gs == [math.gcd(r,F) for F in caps], "prescribed endpoint residue controls every cut")
    print(json.dumps(dict(test="joint_profiles", capacities=caps, modulus=I, residues=residues)), flush=True)


def repeated_bridge():
    for theta, r, q in [(2, 2, 8), (5, 3, 12), (9, 4, 16)]:
        ch = saturate("constant_depth", [theta]*(q+1), [[0]]*q)
        a, b = 3**theta, 1 << (theta+1)
        E = (a**r-b**r)//(a-b)
        cuts = list(range(0,q,r))
        gs = [math.gcd(out(ch["banks"][j]),out(ch["banks"][-1])) for j in cuts]
        require(all(g % E == 0 for g in gs), "many cuts share the long-bridge factor")
        require(all(math.gcd(x,y)==1 for x,y in zip(ch["banks"], ch["banks"][1:])), "all adjacent banks remain coprime")
        print(json.dumps(dict(test="shared_bridge", theta=theta, bridge_resets=r,
                             cuts=cuts, shared_factor=E, original_bank=ch["banks"][0] if theta==2 else None)), flush=True)


def compact_counter():
    ds, sts = [2]*5, [[0]]*4
    base = fixture(ds, sts)
    modulus = 17**2
    t = ((17-base["banks"][-1])*pow(2*3**base["D"], -1, modulus)) % modulus
    ch = fixture(ds, sts, base["banks"][0]+(t << (base["K"]+1)))
    B = out(ch["banks"][-1])
    g0 = math.gcd(out(ch["banks"][0]),B)
    g2 = math.gcd(out(ch["banks"][2]),B)
    require(g0 % 17 == g2 % 17 == 0 and B % 289 != 0, "shared content has multiplicity across cuts")
    require(B % (g0*g2) != 0, "product of cut gcds need not divide endpoint content")
    print(json.dumps(dict(test="compact_counter", depths=ds, banks=ch["banks"],
                         clock=ch["K"], endpoint_outside=B, cut_gcds=[g0,g2],
                         bridge=toll(ch,0,2))), flush=True)


def cross_endpoint():
    ch = actual((1 << 17)-1, 1, 14)
    M = ch["banks"][0]
    specs = []
    for k in range(1,ch["k"]+1):
        caps, gs, _ = profile(ch,k)
        H = math.lcm(*gs)
        if H == 1:
            continue
        E = toll(ch,0,k)
        D = sum(ch["Dl"][:k])
        R = (-E * pow(3**D,-1,H)) % H
        require((M-R) % H == 0, "original source satisfies every endpoint congruence")
        specs.append((k,H,R))
    for (j,Hj,Rj),(k,Hk,Rk) in itertools.combinations(specs,2):
        h = math.gcd(Hj,Hk)
        require((Rj-Rk) % h == 0, "common source CRT compatibility")
        require(toll(ch,j,k) % h == 0, "CRT compatibility is exactly the bridge condition")
    L = math.lcm(*(H for _,H,_ in specs))
    R = M % L
    require((R-M) % L == 0, "the combined congruence keeps the admissible root")
    # Every bounded affine form on this lattice has zero value once its
    # absolute value is below L. This is not a nonzero certificate.
    checked = nonzero = 0
    for U in range(-60,61):
        for V in range(-60,61):
            if (U*R+V) % L == 0:
                val = U*M+V
                require(val % L == 0, "combined lattice evaluation")
                if abs(U)*M+abs(V) < L:
                    require(val == 0, "small forms capture the positive source root")
                nonzero += val != 0
                checked += 1
    print(json.dumps(dict(test="cross_endpoint", source=M, rows=specs,
                         joint_modulus=L, joint_root=R, short_forms=checked,
                         nonzero_short_forms=nonzero)), flush=True)


if __name__ == "__main__":
    for k in [4,8,12]:
        saturate("regular_deep_ramp", list(range(5,6+k)), [[0]]*k)
        ds = [7+6*j for j in range(k+1)]
        sts = [[0]+[1,1,0]*((d+8)//3) for d in ds[:-1]]
        saturate("pd_shallow_burst", ds, sts)
    gcd_patterns()
    repeated_bridge()
    compact_counter()
    cross_endpoint()
