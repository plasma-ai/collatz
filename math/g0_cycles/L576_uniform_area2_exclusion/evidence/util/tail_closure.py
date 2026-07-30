# Level-closure leg for L576: Cond2/Cond2'' at j = 14, 15, 16 by branch
# analysis, and the corrected four-application EIM tail at j >= 17 --
# pure integer arithmetic, consuming only q_13, q_14 exact, a certified
# rational upper bound on log3 q_14, and L328's measure
# (log3 q_{i+1} <= 13.3 log3 q_i + 5.37) iterated with the honest count.
# All rational constants are carried as (numerator, denominator) pairs
# and every comparison is an exact integer comparison.
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from uniform_check import cf_and_convergents


def check(say=print):
    fails = 0

    cf, conv = cf_and_convergents(14)
    say(f"CF to depth 14: {cf}")
    (_, q13), (_, q14) = conv[13], conv[14]
    ok = (q13, q14) == (190537, 10590737) and cf[14] == 55
    say(f"q_13 = {q13}, q_14 = {q14}, a_14 = {cf[14]} : {ok}")
    fails += not ok

    # L14 := log3 q_14 <= 14724/1000, certified: q_14^1000 <= 3^14724.
    ok = q14 ** 1000 <= 3 ** 14724
    say(f"log3 q_14 <= 14.724 (q_14^1000 <= 3^14724) : {ok}")
    fails += not ok
    L14n, L14d = 14724, 1000  # upper bound on log3 q_14, as n/d

    # L328 iterated k times from q_14: log3 q_{14+k} <= A_k * L14 + B_k,
    # A_k = 13.3^k, B_k = 5.37 * (13.3^{k-1} + ... + 1), exact in tenths:
    # 13.3 = 133/10, 5.37 = 537/100.
    def iterate(k):
        An, Ad, Bn, Bd = 1, 1, 0, 1  # A = 1, B = 0
        for _ in range(k):
            # A <- 13.3 A ; B <- 13.3 B + 5.37
            An, Ad = 133 * An, 10 * Ad
            Bn, Bd = 133 * Bn * 100 + 537 * Bd * 10, 10 * Bd * 100
        return An, Ad, Bn, Bd

    # Cond at level j needs LHS >= 3 * log3 q_{j+1} + c (c = 11 or 12);
    # certify via LHS >= 3 * (A_k L14 + B_k) + c with q_{j+1} = q_{14+k}.
    def rhs_leq(An, Ad, Bn, Bd, c, LHS):
        # LHS >= 3 (An/Ad * L14n/L14d + Bn/Bd) + c, exact integers:
        lhs_scaled = (LHS - c) * Ad * L14d * Bd
        rhs_scaled = 3 * (An * L14n * Bd + Bn * Ad * L14d)
        return lhs_scaled >= rhs_scaled

    # j = 14: a_14 = 55 >= 2, Cond2 LHS = q_14 - 2 q_13; q_15 = q_{14+1}.
    ok = rhs_leq(*iterate(1), 11, q14 - 2 * q13)
    say(f"j=14 Cond2: LHS={q14 - 2 * q13} >= 3 log3 q_15 + 11 : {ok}")
    fails += not ok

    # j = 15: both branches give LHS >= q_13 (a_15 >= 2: LHS =
    # (a_15-2) q_14 + q_13 >= q_13; a_15 = 1: LHS = q_14 - q_13 > q_13);
    # q_16 = q_{14+2}.
    ok = rhs_leq(*iterate(2), 12, q13)
    say(f"j=15 both branches: LHS>={q13} >= 3 log3 q_16 + 12 : {ok}")
    fails += not ok

    # j = 16: both branches give LHS >= q_13 (a_16 >= 2: LHS >= q_14;
    # a_16 = 1: LHS = q_15 - q_14 = (a_15-1) q_14 + q_13 >= q_13);
    # q_17 = q_{14+3}.
    ok = rhs_leq(*iterate(3), 12, q13)
    say(f"j=16 both branches: LHS>={q13} >= 3 log3 q_17 + 12 : {ok}")
    fails += not ok

    # j >= 17 (the corrected four-application tail): both conditions are
    # implied by q_{j-3} >= 3 log3 q_{j+1} + 12 with
    # log3 q_{j+1} <= 13.3^4 log3 q_{j-3} + 5.37(1 + ... + 13.3^3), i.e.
    # by x >= 93871 log3 x + 40994 for x = q_{j-3}
    # (93871 >= 3 * 13.3^4 = 93870.21, 40994 >= 3 * 13660.35 + 12).
    # Discrete closure for ALL x >= q_14 (q_{j-3} >= q_14 at j >= 17):
    # write x = q_14 * 3^t * s, t >= 0, s in [1, 3); then
    # log3 x <= L14 + t + 1 and x >= q_14 * 3^t >= q_14 (1 + 2t), so it
    # suffices that q_14 (1 + 2t) >= 93871 (L14 + 1 + t) + 40994 for all
    # t >= 0 -- the base t = 0 is one integer comparison through the
    # rational bound L14, and the step adds 2 q_14 per unit t against
    # 93871.
    base = q14 * L14d >= 93871 * (L14n + L14d) + 40994 * L14d
    step = 2 * q14 >= 93871
    say(f"j>=17 tail, base at q_14: q_14 >= 93871 (log3 q_14 + 1) + 40994"
        f" : {base}")
    say(f"j>=17 tail, step: 2 q_14 >= 93871 : {step}")
    fails += (not base) + (not step)

    return fails


if __name__ == "__main__":
    sys.exit(1 if check() else 0)
