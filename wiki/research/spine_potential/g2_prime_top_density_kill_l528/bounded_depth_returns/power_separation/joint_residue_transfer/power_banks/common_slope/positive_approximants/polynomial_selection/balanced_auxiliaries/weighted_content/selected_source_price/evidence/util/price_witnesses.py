"""Directly substitute the vectors printed in the price-minimum proofs."""

import json
from fractions import Fraction as F
from math import gcd

from arithmetic import Case, dot, orbit
from checks import require
from quotient_correction import Q, fixtures


def main():
    y = 2608289966896035103518189240573311
    ys, e = orbit(y, 243, 128, 115, 18)
    require("complete eighteen-step original guard", len(e) == 18)
    C = Case("GE", e, ys, 243, 128, 115, F(y + 1))
    unit = [
        -272336101178013, 625807683458963, -186190792312583,
        311185977646578, 42285604634313, 86145308865430,
        -314621705812385, -5974990011102197, -311185977646637,
        5577658724590130, 59, 583522078824650,
    ]
    witness = [
        -8068772046344, 19323507093938, -5114362036128, 95,
        6594976304447, 2954410010216, -19323507093843,
        -107365991684584, -4659758743147, 99751822931221,
        4659758743052, 12728530789491,
    ]
    for v in (unit, witness):
        require("printed vector contacts", all(dot(v, row) == 0 for row in C.contact(11, 6)))
        require("printed primitive content", gcd(*v) == 1)
    require("real image generator witness", C.q(unit, 11) == 1)
    require("counterexample real image", C.q(witness, 11) == 168)
    require("counterexample source charge", dot(witness, C.src(11)) == 128**6)
    require("counterexample Q", Q(witness) == 146013005872460)
    require("all unit real images cost at least thirteen",
            243*y*pow(128, -18, 115) % 115 == 102)
    price = C.price(witness, 11, 6)[0]
    expected = F(33539913441762698084813005130211021607160631801773,
                 17104766054003603635623716575324051034448397860864)
    require("printed complete coarse price", price == expected)
    require("strict comparison of complete prices", price < 2 < 13)
    print(json.dumps(dict(test="printed_GE_price_witness", q=168, u=1,
                          Q=Q(witness), coarse_price=str(price))), flush=True)

    _, y, a, b, M, guard, _ = next(s for s in fixtures() if s[0] == "nested_trace")
    ys, e = orbit(y, a, b, M, guard)
    C = Case("trace", e, ys, a, b, M, F(y + 1))
    v0, v1 = [14720, -59049, 59049], [-871, 3494, -3494]
    require("same trace initial word", e[:4] == [0, 1, 1, 0])
    require("complete rank-one contact row", C.contact(2, 1) == [[0, 1, 1]])
    for v in (v0, v1):
        require("trace primitive contact", gcd(*v) == 1 and dot(v, C.contact(2, 1)[0]) == 0)
    require("trace real images", C.q(v0, 2) == 0 and C.q(v1, 2) == 1)
    u0, u1 = F(dot(v0, C.src(2)), b), F(dot(v1, C.src(2)), b)
    require("trace source images", u0 == -115 and u1.denominator == 1 and int(u1) % 115 == 28)
    require("complete trace image", gcd(int(u0), int(u1)) == 1)
    require("complete trace basis", v1[0]*v0[1]-v1[1]*v0[0] == -1)
    require("trace coefficient minima", Q(v0) == 73769 and Q(v1) == 4365)
    require("dominance already at original source",
            F(y*243, 128**4) > F(73769, 243) > F(485, 27))
    require("trace zero minimum price", C.price(v0, 2, 1)[0] == F(73769, 243))
    require("trace real-nonzero minimum price",
            C.price(v1, 2, 1)[0] == F((y+1)*243, 128**4)+F(485, 27))
    print(json.dumps(dict(test="printed_trace_minima", first_minimum="73769/243",
                          real_nonzero_offset="485/27", source_image=1)), flush=True)


if __name__ == "__main__":
    main()
