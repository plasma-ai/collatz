"""First tests of early, fixed ordinary-source companion ensembles.

For R=3**h/2**d > 1, a synchronized odd-clock pair with bounded carry
would have Lambda(m)=Lambda(n)/R.  Align the competitor h odd clocks
ahead if h>=0, or the original -h clocks ahead if h<0.  Initial even
steps of m are priced explicitly.  Candidates are actual positive
integers within radius of n/R.  They never change while the tape grows.

The exact recurrence is checked on every tested transition.  A bounded
finite prefix is neither an infinite companion nor a merger.  Rejection
only rejects the declared (R,m,C,S) state, not every possible supplier.
"""

from exact_checks import require
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
import argparse
import json


CASES = (
    ("mixed_calibration", 7335, 1, (1, 1, 2)),
    ("K12", 27692856713848722376095, 12, (1, 1, 1, 1, 2)),
    ("K24", 89355408946542630272314463647019585568685167,
     24, (1, 1, 1, 2, 1, 2, 1, 2, 1, 1, 1, 2)),
    ("K36", 3716781925285471451377578419896532615307072517619874531207419559079,
     36, (1, 1, 2)),
    ("unit_late_packet",1567,0,(1,1,1,1,2,2)),
    ("second_sibling_packet",2247,0,(1,)),
    ("one_sibling_packet",283,0,(1,)),
)


def v2(x):
    require(x > 0, str('x > 0'))
    return (x & -x).bit_length() - 1


def step(x, multiplier=3, offset=1):
    require(x > 0 and x % 2 == 1, str('x > 0 and x % 2 == 1'))
    z = multiplier*x + offset
    a = v2(z)
    return z // 2**a, a


def power2(k):
    return F(2)**k


def track(n, m, h, d, C, S, clocks, multiplier=3, offset=1):
    R = F(multiplier)**h / power2(d)
    require(R > 1, str('R > 1'))
    if max(-h,0)>clocks:
        return dict(status='alignment_outside_original_horizon',clock=0,transitions=0)
    x, A, original_odd = n, 0, 0
    even = v2(m)
    y, B, competitor_odd = m // 2**even, even, 0
    if h >= 0:
        for _ in range(h):
            y, b = step(y, multiplier, offset)
            B += b
            competitor_odd += 1
    else:
        for _ in range(-h):
            x, a = step(x, multiplier, offset)
            A += a
            original_odd += 1
    s = d+A-B
    q = y / power2(s) - x
    first = dict(original_odd=original_odd, competitor_odd=competitor_odd,
                 original_halvings=A, competitor_halvings=B, s=s, q=str(q))
    q_peak, scale_peak = abs(q), abs(s)
    transitions = 0
    remaining=clocks-original_odd
    for j in range(remaining+1):
        q_peak = max(q_peak, abs(q))
        scale_peak = max(scale_peak, abs(s))
        # Synchronization pays the full original, not an aligned tail.
        if s == 0 and q == 0:
            require(x == y, str('x == y'))
            original_price = F(multiplier)**original_odd / power2(A)
            competitor_price = F(multiplier)**competitor_odd / power2(B)
            require(competitor_price / original_price == R, str('competitor_price / original_price == R'))
            return dict(status="paid_merger", clock=j, target=x,
                        original_odd=original_odd, competitor_odd=competitor_odd,
                        original_halvings=A, competitor_halvings=B,
                        ratio=str(R), initial=first, q_peak=str(q_peak),
                        scale_peak=scale_peak, transitions=transitions)
        if abs(q) > C or abs(s) > S:
            return dict(status="exits_box", clock=j, s=s, q=str(q), initial=first,
                        q_peak=str(q_peak), scale_peak=scale_peak,
                        carry_exit=abs(q)>C, scale_exit=abs(s)>S,
                        transitions=transitions)
        if j == remaining:
            return dict(status="finite_survivor", clock=j, s=s, q=str(q), initial=first,
                        q_peak=str(q_peak), scale_peak=scale_peak,
                        transitions=transitions)
        xn, a = step(x, multiplier, offset)
        yn, b = step(y, multiplier, offset)
        sn = s+a-b
        qn = yn / power2(sn) - xn
        require(qn == (multiplier * q - offset + offset / power2(s)) / 2 ** a, str('qn == (multiplier * q - offset + offset / power2(s)) / 2 ** a'))
        require(competitor_odd - original_odd == h, str('competitor_odd - original_odd == h'))
        require(s == d + A - B, str('s == d + A - B'))
        x, y, s, q = xn, yn, sn, qn
        A += a
        B += b
        original_odd += 1
        competitor_odd += 1
        transitions += 1


def replay(n, exponents):
    x = n
    for expected in exponents:
        x, a = step(x)
        require(a == expected, str('a == expected'))
    return x


parser = argparse.ArgumentParser()
parser.add_argument("--radius", type=int, default=32)
parser.add_argument("--carry", type=int, default=64)
parser.add_argument("--scale", type=int, default=16)
parser.add_argument("--wide-bank", action="store_true")
parser.add_argument("--normalized-bank",type=int,default=0,
                    help='All 1<R<=3/2 with |odd excess| bounded by this value')
args = parser.parse_args()
start = monotonic()
bank = [(-1,-2), (1,1), (2,3), (3,4), (6,9)]
if args.wide_bank:
    bank = [(h,d) for h in range(-12,13) for d in range(-20,21)
            if F(3)**h/power2(d)>1]
if args.normalized_bank:
    H=args.normalized_bank
    bank=[(h,d) for h in range(-H,H+1) for d in range(-2*H,2*H+1)
          if 1<F(3)**h/power2(d)<=F(3,2)]
rows = []
for label,n,K,entry in CASES:
    head = replay(n,entry)
    end = head
    for _ in range(K):
        exps=[]
        for _ in range(5):
            end,a=step(end); exps.append(a)
        require(exps in ([1, 1, 2, 1, 2], [1, 2, 1, 1, 2]), str('exps in ([1, 1, 2, 1, 2], [1, 2, 1, 1, 2])'))
    clocks = len(entry)+5*K
    tallies = dict(paid_merger=0, exits_box=0, finite_survivor=0,
                   alignment_outside_original_horizon=0)
    paid, survivors, longest = [], [], []
    max_exit, transitions, trials = -1, 0, 0
    for h,d in bank:
        R=F(3)**h/power2(d)
        center=(F(n)/R).__floor__()
        for m in range(max(1,center-args.radius),center+args.radius+1):
            if m==n: continue
            # The entire original is immutable. Even competitors are allowed.
            outcome=track(n,m,h,d,args.carry,args.scale,clocks)
            trials+=1; transitions+=outcome['transitions']
            tallies[outcome['status']]+=1
            rec=dict(outcome,m=m,h=h,d=d,ratio=str(R))
            if outcome['status']=='paid_merger': paid.append(rec)
            elif outcome['status']=='finite_survivor': survivors.append(rec)
            elif outcome['status']=='alignment_outside_original_horizon':continue
            elif outcome['clock']>max_exit:
                max_exit=outcome['clock'];longest=[rec]
            elif outcome['clock']==max_exit and len(longest)<4:longest.append(rec)
    if label=='mixed_calibration':
        require(any((z['m'] == 5151 and z['ratio'] == '729/512' for z in paid)), str("any((z['m'] == 5151 and z['ratio'] == '729/512' for z in paid))"))
    if args.normalized_bank>=43 and label=='unit_late_packet':
        require(any((z['m'] == 1055 and z['ratio'] == str(F(3 ** 42, 2 ** 66)) for z in paid)), str("any((z['m'] == 1055 and z['ratio'] == str(F(3 ** 42, 2 ** 66)) for z in paid))"))
    if args.normalized_bank>=33 and label=='second_sibling_packet':
        require(any((z['m'] == 1819 and z['ratio'] == str(F(3 ** 33, 2 ** 52)) for z in paid)), str("any((z['m'] == 1819 and z['ratio'] == str(F(3 ** 33, 2 ** 52)) for z in paid))"))
    rows.append(dict(case=label,original=n,head=head,entry=list(entry),
                     entry_price=str(F(3**len(entry),2**sum(entry))),
                     horizon=clocks,trials=trials,transitions=transitions,
                     tallies=tallies,paid=paid,survivors=survivors,
                     last_exit_clock=max_exit,last_exit_examples=longest))

# Explicit arbitrary-language family: sibling once, then inverse ones.
packets=[]
for r in range(4,17):
    for u in range(1,32,2):
        if u%3==0:continue
        n=(3**r*u-1)//2
        if n%2==0:continue
        m=2**(r+1)*u-1
        z,a=step(n)
        y=m; cost=0
        for _ in range(r):
            y,b=step(y); cost+=b; require(b == 1, str('b == 1'))
        require(y == 4 * n + 1, str('y == 4 * n + 1'))
        y,b=step(y);cost+=b
        require(y == z and b == a + 2, str('y == z and b == a + 2'))
        ratio=F(3**(r+1),2**cost)/F(3,2**a)
        require(ratio == F(3 ** r, 2 ** (r + 2)) > 1, str('ratio == F(3 ** r, 2 ** (r + 2)) > 1'))
        # Same synchronization code verifies complete prices.
        out=track(n,m,r,r+2,10**7,200,2)
        require(out['status'] == 'paid_merger', str("out['status'] == 'paid_merger'"))
        packets.append(dict(n=n,m=m,r=r,u=u,ratio=str(ratio)))

# Native controls. Their literal paths and native ratios are computed, never
# a ternary formula pasted onto a quinary source.
signed=[]
for n in (1,5,17):
    x=n; A=0; k=0
    while True:
        x,a=step(x,3,-1);A+=a;k+=1
        if x==n: break
        require(k < 100, str('k < 100'))
    signed.append(dict(n=n,odd_steps=k,halvings=A,ratio=str(F(3**k,2**A)),
                       finite_cycle=True))
native5=[]
for n in range(1,100,2):
    for h,d in ((1,1),(2,3),(3,4)):
        m=max(1,int(F(n)/(F(5)**h/power2(d))))
        native5.append(track(n,m,h,d,64,16,16,5,1)['status'])
print(json.dumps(dict(radius=args.radius,carry_cap=args.carry,scale_cap=args.scale,
                     wide_bank=args.wide_bank,normalized_bank=args.normalized_bank,
                     price_count=len(bank),cases=rows,
                     arbitrary_language_sibling_packets=packets,
                     signed_controls=signed,native_five_pair_tests=len(native5),
                     seconds=monotonic()-start,
                     scope='Fixed finite ordinary ensemble; coverage is unproved. '
                           'The small packet families are fully paid literal mergers.'),indent=2))
