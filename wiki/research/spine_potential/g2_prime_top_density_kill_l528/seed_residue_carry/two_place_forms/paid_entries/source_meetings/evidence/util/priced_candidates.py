"""A source-dependent first-deviation test with the complete entry unchanged.

Derivation, before enumeration: after entry n -> x at price P, an infinite GE
continuation would put Lambda(n) in (x/P+251/(115P), x/P+287/(115P)).
If an odd competitor m merges with full ratio R and has 1<S(m)<=B, then
Lambda(n)/R-B <= m < Lambda(n)/R-1.  This finite interval supplies ordinary
candidate integers; it does NOT assert a uniform B or a uniform price bank.

Test B=16 and R=3^h/2^d>1, 1<=h<=16, 0<=d<=25, on each unchanged
inherited earlier original. Actual first meetings, prices, and words are
checked without an inverse exponent or intermediate-scale restriction.
Only meetings no later than the retained GE exit are counted.
"""

from exact_checks import require
from fractions import Fraction as F
from collections import defaultdict
import json
from time import monotonic
import argparse

CASES = (
    (1, 343, 7335, (1,1,2)),
    (12, 2920730981538732438103, 27692856713848722376095, (1,1,1,1,2)),
    (24, 20127668544328291988181674056598127396565591,
     89355408946542630272314463647019585568685167, (1,1,1,2,1,2,1,2,1,1,1,2)),
    (36, 174224152747756474283323988432649966342519024263431618650347791831,
     3716781925285471451377578419896532615307072517619874531207419559079, (1,1,2)),
)


def need(condition, message):
    require(condition, message)


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def ceil(x):
    return -(-x.numerator//x.denominator)


def word(x, L):
    tape = []
    for _ in range(L):
        tape.append(str(x % 2))
        x = T(x)
    return "".join(tape), x


parser = argparse.ArgumentParser()
parser.add_argument("--signed-prices", action="store_true")
args = parser.parse_args()
start = monotonic()
B, max_h, horizon = 16, 16, 1024
rows = []
for K, mhead, n, entry in CASES:
    x = 36*mhead+31
    entry_word = "".join("1"+"0"*(a-1) for a in entry)
    actual, endpoint = word(n, len(entry_word))
    need(actual == entry_word and endpoint == x, "literal complete unchanged entry")
    P = F(3**len(entry), 2**sum(entry))
    lower = (x+F(251,115))/P
    upper = (x+F(287,115))/P
    end_time = len(entry_word)+7*K
    positions = {}
    z, o = n, 0
    for t in range(end_time+1):
        need(z not in positions, "unchanged original is distinct through its GE prefix")
        positions[z] = (t, o)
        if t >= len(entry_word) and (t-len(entry_word)) % 7 == 0 and t < end_time:
            w, _ = word(z, 7)
            need(w in ("1110110", "1101110"), "retained binary future")
        o += z % 2
        z = T(z)

    candidates = defaultdict(list)
    price_count = 0
    h_range = range(-max_h, max_h+1) if args.signed_prices else range(1, max_h+1)
    d_range = range(-25, 26) if args.signed_prices else range(0, 26)
    for h in h_range:
        for d in d_range:
            R = F(3)**h / F(2)**d
            if R <= 1:
                continue
            price_count += 1
            lo, hi = max(1, ceil(lower/R-B)), ceil(upper/R-1)-1
            for m in range(lo, hi+1):
                if m % 2 and m != n:
                    candidates[m].append((h,d))
    meetings, paid, exited_at_one = [], [], 0
    observed_steps = 0
    for m, advertised in sorted(candidates.items()):
        z, odd = m, 0
        for u in range(horizon+1):
            if z in positions:
                t, orig_odd = positions[z]
                ratio = F(3**odd,2**u)/F(3**orig_odd,2**t)
                record = dict(m=m, original_time=t, competitor_time=u, target=z,
                              odd_excess=odd-orig_odd, time_excess=u-t,
                              full_ratio=str(ratio), advertised_prices=[list(pair) for pair in advertised],
                              advertised_matched=(odd-orig_odd,u-t) in advertised)
                # Independent literal replay computes every odd/even valuation.
                wv, endv = word(m,u)
                wu, endu = word(n,t)
                need(endv == endu == z, "ordinary common future")
                need(F(3**wv.count("1"),2**len(wv))/F(3**wu.count("1"),2**len(wu)) == ratio,
                     "full original-prefix price")
                meetings.append(record)
                if ratio > 1:
                    record["original_word"], record["competitor_word"] = wu,wv
                    paid.append(record)
                break
            if z == 1:
                exited_at_one += 1
                break
            if u == horizon:
                break
            odd += z % 2
            z = T(z)
            observed_steps += 1
    if n == 7335:
        need(any(r["m"] == 5151 and r["full_ratio"] == "729/512" and r["advertised_matched"]
                 for r in paid), "known whole-price mixed witness is in the candidate bank")
    rows.append(dict(K=K, original=n, head=x, entry_word=entry_word, entry_price=str(P),
                     hypothetical_lambda_interval=[str(lower),str(upper)],
                     candidate_count=len(candidates), price_count=price_count,
                     total_literal_steps=observed_steps, meetings=meetings, paid=paid,
                     reached_one_before_a_retained_meeting=exited_at_one,
                     unclassified_by_horizon=len(candidates)-len(meetings)-exited_at_one))
print(json.dumps(dict(forcing_cap=B, max_h=max_h, competitor_horizon=horizon,
                     signed_prices=args.signed_prices,
                     cases=rows, seconds=monotonic()-start,
                     scope="Finite first test only; forcing cap and price coverage are unproved."),indent=2))
