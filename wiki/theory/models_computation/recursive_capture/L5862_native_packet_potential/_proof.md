---
name: theory/models_computation/recursive_capture/L5862_native_packet_potential/_proof
desc: "Exact author argument and scope for L5862."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/models_computation/recursive_capture/L5862_native_packet_potential/_proof

***

## Native potential

For a negative companion x write y=-x-1. Its inverse letters are

    P_-(y)=4y+1,
    U_-(y)=(4y+1)/3 on y=2 mod 3,
    V_-(y)=2y/3 on y=0 mod 3.

Starting at y=2 these remain integers >=2. For inverse counts e,f set
d=2e-3f; its edge increments are 4,1,-1. Define

    y_j=(10*4^j-1)/3, j>=0,
    F(y_j)=7*sqrt(2)*4^j,
    F(y)=3y+1 otherwise.

The forward native map being reversed is deterministic: y maps to 3y/2
when even, to (3y-1)/4 when y=3 mod 4, and to (y-1)/4 when y=1 mod 4.
In particular its cycle through 2 is exactly 2,3,2. No convergence of an
arbitrary native input is assumed.

Then every allowed inverse edge obeys

    F(y_next) <= 2^(Delta d/2) F(y).

Here is the whole verification, including the infinite exceptional family.
For ordinary sources put G(y)=3y+1. The P inequality is G(P_-(y))=4G(y).
The ordinary U and V inequalities reduce respectively to

    (4y+2)^2 <= 2(3y+1)^2,
    2(2y+1)^2 <= (3y+1)^2.

Both hold for integer y>=3. The U source 2 instead has destination 3=y_0
and is equality with the modified value. The V source 3 is exceptional;
every other allowed ordinary V source is >=6. A modified destination only
helps. For an exceptional source y_j, P reaches y_(j+1), with equality.
For U and V the sufficient inequalities are

    (40*4^j+2)/3 <= 14*4^j,
    (20*4^j+1)/3 <= 7*4^j,

both following from 4^j>=1. This covers each allowed guard without assuming
that an arbitrary native trajectory converges.

Consequently every inverse word at -3 ending at -y-1 satisfies
F(y)<=7*2^(d/2). Since F(y)>=7, d>=0; equality d=0 forces y=2 and the word
is (UV)^j, by reversing the deterministic native 2,3 cycle.

When f is even write f=2u and e=3u+a. Then a>=0 and the stronger bound is

    3y+1 <= 7*2^a.                                      (P1)

For an ordinary y this is the displayed potential inequality. If y=y_j,
sqrt(2)*4^j<=2^a forces the integer a>=2j+1, so
3y+1=10*4^j<=5*2^a<=7*2^a. When f=2u+1 is odd, write e=3u+2+a,
a>=0. The global lower bound F(y)>=(7*sqrt(2)/10)(3y+1) gives

    3y+1 <= 10*2^a.                                     (P2)

`transfer_checks.py` checks these edge comparisons by integer squares on
100064 sources,166773 edges, including j=0,...,64; the all-source warrant
is the inequalities above. No negative-map convergence claim is inferred.

## Packet cut

Let n=q8^t-3 with q,t positive integers. Its actual prefix (ou)^t reaches
X=q9^t-3. Any inverse word with f<=2t ternary divisions is legal on -3
whenever it is legal on X, because X=-3 mod 3^(2t). P depth is unrestricted.
If its shadow endpoint is -y-1, its actual endpoint is

    m=q2^e3^(2t-f)-y-1.

For f=2u, (P1) gives

    m >= 2^a(q8^u9^(t-u)-7/3)-2/3 >= q8^t-3=n.

Equality requires u=t,a=0,y=2 and exactly the word (UV)^t. For f=2u+1,
u<=t-1 and (P2) gives

    m >= 2^a(12q8^u9^(t-u-1)-10/3)-2/3
      >= (3/2)q8^t-4 > n.

Thus no inverse word at a packet endpoint can capture with <=2t divisions,
and the only word at that budget that returns n is the literal reverse
packet. This is an all-q, all-t statement with arbitrary P depth, not a
bounded run census. The odd-position version was tested on the displayed
finite domain by `packet_budget.py`; the general theorem recorded here
uses the even packet positions only.

At f=2t the exact remaining state has the form

    B_y(n)=2^a(n+3)-y-1,
    B_y(n) >= 2^a(n+2/3)-2/3 >= n.                      (P3)

Let H_y be the inverse of the native trajectory from y up to its FIRST
visit to 2. Every inverse word from 2 to y is (UV)^j H_y. Thus f_y must be
even, a=e_y-3f_y/2, t>=f_y/2, and its literal packet production is

    n --(ou)^t--> X --(UV)^(t-f_y/2) H_y--> B_y(n).

The original stays n. A positive a is an expansion whose entire factor
2^a must be paid by the following tail. The a=0 state returns n and is
not an acceptance. This is an exact interface for every balanced inverse
prefix, not a prescription to replace the original by B_y(n).
