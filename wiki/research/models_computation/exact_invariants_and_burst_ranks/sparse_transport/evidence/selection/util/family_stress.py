"""Test digit-size control for expanding equal-multiplier mixed blocks.

Every block starts/ends at reserve 9; all returns A, sum of its k reserves
is 9k. Compare a large reserve early versus late after many reserve-2 phases.
All coordinates and guards are replayed on complete positive originals.
"""
from pathlib import Path
from math import gcd
from fractions import Fraction as F
import json
import sys

from equal_families import compose, mixed, require

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
sys.set_int_max_str_digits(0)


def main():
    rows = []
    for k in (3, 8, 16, 24, 32, 48, 64, 96):
        large = 7*k-5
        early = [9, large]+[2]*(k-2)+[9]
        late = [9]+[2]*(k-2)+[large, 9]
        letters = ["A"]*k
        g, de, f = compose(early, letters)
        gg, dl, ff = compose(late, letters)
        require(g == gg == 3**(19*k) and f == ff == 30*k, "equal expanding multipliers")
        ell, hh = F(3**5, 2**9), F(3**19, 2**30)
        predicted = F(3, 2**30)*(sum(ell**(-i) for i in range(1, k-1))/hh
                                  -sum(ell**i for i in range(1, k-1))/hh**k)
        require(F(dl-de, g) == predicted and predicted > 0, "unbounded digit-range formula")
        divisor = gcd(g, dl-de)
        digit = abs(dl-de)//divisor
        rs = early+late[1:]+early[1:]+late[1:]
        bs = ["A"]*(4*k)
        replay = mixed.replay(rs, bs)
        source = mixed.make_source(rs, bs)
        t = [source["ts"][j*k] for j in range(5)]
        require((t[2]-t[1]) % divisor == (t[3]-t[2]) % divisor == 0, "difference integral")
        w1, w2 = (t[2]-t[1])//divisor, (t[3]-t[2])//divisor
        require(2**f*w2-g*w1 == (de-dl)//divisor, "actual normalized difference")
        require(divisor == 3**6 and mixed.vp(abs(de-dl), 2) == 9,
                "exact common two-prime normalization")
        two_prime = 2**9*divisor
        require((t[2]-t[1]) % two_prime == (t[3]-t[2]) % two_prime == 0,
                "both-sided integral normalization on interior differences")
        require(2**f*((t[3]-t[2])//two_prime)-g*((t[2]-t[1])//two_prime)
                == (de-dl)//two_prime, "two-prime difference recurrence")
        buffered = None
        if k >= 48:
            buffer = 10*k+32
            buffered_rs = [9, buffer]+rs
            buffered_replay = mixed.replay(buffered_rs, ["A"]*(len(buffered_rs)-1))
            require(buffered_replay["min_rank_ratio"] == "1", "literal unpaid buffer against original R")
            buffered_src = mixed.make_source(buffered_rs, ["A"]*(len(buffered_rs)-1))
            prefix_state = buffered_src["n"]
            prefix_minimum = buffered_src["R"]
            for _ in range(86):
                prefix_state = mixed.step(prefix_state)
                prefix_minimum = min(prefix_minimum, mixed.canonical(prefix_state)+1)
            require(prefix_minimum == buffered_src["R"], "fixed source prefix also has no rank payment")
            start_rank = 9*8**9*buffered_src["ts"][2]-4
            buffered = dict(reserves=buffered_rs, R=buffered_replay["R"],
                            companion=buffered_replay["companion"],
                            min_rank_ratio=buffered_replay["min_rank_ratio"],
                            states=buffered_replay["states"],
                            prefix_min_rank_ratio=str(F(prefix_minimum, buffered_src["R"])),
                            R_bits=buffered_src["R"].bit_length(),
                            family_entry_rank=str(start_rank),
                            fresh_weight_ratio=str(F(start_rank, buffered_src["R"])**2))
        rows.append(dict(k=k, large=large, p=19*k, f=f,
                         v3_divisor=mixed.vp(divisor, 3),
                         digit_over_g_bits=digit.bit_length()-g.bit_length(),
                         digit_gt_g=digit > g,
                         two_prime_digit_over_g_bits=(digit//2**9).bit_length()-g.bit_length(),
                         digit=str(digit), g=str(g), early=early, late=late,
                         R=replay["R"], companion=replay["companion"],
                         R_bits=int(replay["R"]).bit_length(),
                         min_rank_ratio=replay["min_rank_ratio"],
                         Q_length=replay["states"], buffered=buffered))
    (OUTPUT / "family_stress.json").write_text(json.dumps(rows, indent=2)+"\n")
    for row in rows:
        print({key: row[key] for key in ("k", "large", "v3_divisor", "digit_over_g_bits", "digit_gt_g", "R_bits")})


if __name__ == "__main__":
    main()
