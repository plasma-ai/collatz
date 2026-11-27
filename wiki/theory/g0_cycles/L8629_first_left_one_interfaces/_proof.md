---
name: theory/g0_cycles/L8629_first_left_one_interfaces/_proof
desc: "Only two valuation interfaces can survive the first critical boundary of the initial C=2 right-T reset family."
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:15:00Z
---

# theory/g0_cycles/L8629_first_left_one_interfaces/_proof

***

Use the initial state formula from [[theory/g0_cycles/L8626_initial_paired_high_resets/_index|L8626]]; the
proof retains the same positive ordinary left residue throughout.

The strong subcone M<2^d is invariant whenever the left row is two:

    M'=(3M+2^d-1)/2^b < 2^(d+2-b)=2^d'.

It therefore handles the entire ordinary X=1 shadow family without
requiring a right grammar exit. To go beyond it, retain the first left
one explicitly. This retains the actual first-one cut; its two remaining domains
are not filled by a phase-only or constant-reset bound.

For C=2,T with e=3 mod8, if e=1 or 5 mod6, the initial pure right
word already ends at a forbidden one in T or O2. The only remaining
parameter class is e=24m+3, m>=1. In the excluded residue classes
the accepted right tail has at most (2e-1)/3 rows. The minimum left
prefix sums keep debt at least e-1; including the seed row there are
at most e rows. The positive-seed suffix estimate therefore also keeps
these shorter paths inside the cone for e>=11. Put

    g=3^(16m+1),
    A0=(90/17)*(3^(16m)-1),
    s=v2(A0)=7+v2(m).

Let a positive ordinary left input first take a one after j initial
twos. Then

    X=1+2^(2j+1)*v, v positive odd,
    X_after_one=2+3^(j+1)*v.

The phase requires j even for initial B and j odd for initial T.
If the initial native (2,2) crossing row is also demanded, impose
v=0 mod3; this is retained in the executable ordinary checks.

After the right's 16m+1 pure rows, its boundary value satisfies

    Y_crit=2gX-(4g+73)/17,
    Y_crit-1=A0+2^(2j+2)*g*v.                   (14.1)

The pure right prefix and (14.1) are literal for this ordinary pair.
An arbitrary tested left input need not survive the grammar that long;
later conclusions about a *paired* path are conditional on that survival.

If 2j+2!=s, then u=v2(Y_crit-1)=min(s,2j+2). From phase B,
an ordinary positive value with even u eventually has an exponent >=3
after twos. If u=3 mod4, its next one occurs in phase T and is
forbidden. Only u=1 mod4 can continue. Therefore the exact remaining
interfaces are

    (I)  s=1 mod4 and 2j+2>s;
    (II) 2j+2=s, with the full odd residue v retained.

In (I), v2(m)=2 mod4. In (II), v2(m) is odd; j=(5+v2(m))/2,
with its required phase parity. These are necessary conditions for
surviving past this seam, not claims that each such pair survives.
For example, v2(m)=0 mod4 excludes every finite first-left-one
case. The all-twos case remains safe by the strong subcone.

The other cases cannot exit the cone before their forced termination.
Their extra right-twos tail has at most s/2 rows; the initial pure
portion has debt at least e-2, so throughout it and that tail debt is
at least e-2-s/2. Before a first left one, the stronger subcone holds
directly. Since v2(m)<=m-1, the total T from the positive seed is
at most 16m+2+s/2 and e=24m+3. These give positive debt and

    2T <= 3*(e-2-s/2).

Together with (3/2)^3<4 and the positive-seed suffix identity, this
implies M<4^d at every earlier row. This proves the exclusion of
the nonexceptional domains, uniformly in m,j,v.

`first_one.py` checks (14.1), the phase-free ordinary right cut,
the exact valuation alternative and the forbidden right row on 936
ordinary initial-seed cases. Of those, 831 have a forced exit, 81 lie
at (I), and 24 at (II). This is a first test of the interface, not an
exhaustion of either remaining domain.

The missing input is now concrete: control (I) and (II) while enforcing
the left paired grammar through the same long right cut, and do so
uniformly as m and the positive odd residue v vary. Its status is open.
The other unresolved initial table entries and arbitrary later internal
resets must also be covered before any universal first-exit conclusion.
