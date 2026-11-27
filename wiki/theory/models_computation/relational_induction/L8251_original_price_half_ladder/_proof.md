---
name: theory/models_computation/relational_induction/L8251_original_price_half_ladder/_proof
desc: "Full source reconstruction and an original-price merger on a binary half of the long departure family."
created: 2026-10-28T03:25:00Z
updated: 2026-10-28T03:34:59Z
---

# theory/models_computation/relational_induction/L8251_original_price_half_ladder/_proof

***

Use shortcut T, and read words from left to right. Set

    V=OOOOEOOOEEE, B=EO V^5, A=3^36, D=2^57,
    C5=19*3^34*(A^5-D^5)/(A-D).

For 15<=r<=22 put

    g_r=7r+182, w3=47/2^(11r+3) modulo 9,
    Ystar_r=(A^5*3^(7r)*w3+C5)/D^5 modulo 3^g_r,
    kappa_r=2^(11r+3)*D^5/(3*A^5*3^(7r)),
    beta_r=-2^(11r+3)*C5/(3*A^5*3^(7r))-47/3.

Every modular division in these definitions inverts a unit. Let s>=84,
let U be a positive odd integer, and require

    Y=5+4^s U=Ystar_r modulo 3^g_r.

Define n=kappa_r Y+beta_r. Then n is a positive odd integer, and
the native word OOE V^r B^5 takes n to 3Y-17. To see all the
integrality and parity assertions, reconstruct

    w=(D^5Y-C5)/(A^5*3^(7r)).

The displayed ternary guard says exactly that w is an integer with
w=w3 modulo 9. Its numerator is positive for Y>=5+4^84, and
odd, so w is positive odd. Then n=(2^(11r+3)w-47)/3 is a
positive odd integer. The affine identities

    OOE(n)=3*2^(11r)w-17,
    V(x)=3^7*(x+17)/2^11-17,
    B(3y-17)=3*(Ay+19*3^34)/D-17

give the final value 3Y-17 exactly. For an E/O word, integrality
of its final affine image at an integer input forces every intermediate
division and its specified parity: reduce the final numerator modulo 2
to check the first letter, divide, and induct on the remaining word.
This proves the native guard, rather than extrapolating from samples.
The binary and ternary moduli are coprime, so ordinary CRT supplies
arbitrarily large positive U in each additional binary class. Also
Ystar_r=0 modulo 3, hence U=1 modulo 3.

Write R=2s. The source next follows E O^(R-1) to X=3^R U-1.
If U=1 modulo 4, set

    h=2^(R-1)U-1=(Y-7)/2.

The source word EE from X is native. The head follows O^(R-1),
then E and O, to the same value X/4. Indeed the intermediate value
3^(R-1)U-1 is 2 modulo 4, which gives the last two parities.

The price is the original n, not X. The sequence kappa_r decreases
by a factor 2^11/3^7 for each increment of r. Exact comparisons give
kappa_22>1/2>kappa_23, and for each r=15,...,22,

    (kappa_r-1/2)*(5+4^84)+beta_r+7/2 > 0.

The left side is a lower bound for n-h. Its coefficient of Y is
positive, so increasing s or U preserves the strict inequality.
Thus 0<h<n throughout the stated family. At fixed r>=23 this
particular half-head eventually fails its original price; that range is
not asserted.

## The earlier donor and the correct residual

At the first V^r exit, Y0=3^(7r)w gives an elementary donor

    h0=Y0-6 --O--> (3Y0-17)/2 <--E-- 3Y0-17.

Its complete price condition is

    h0<n iff [2^(11r+3)-3^(7r+1)]w>29.

The bracket exceeds 29 for 1<=r<=14, is negative at r=15, and
stays negative thereafter because 2^11<3^7. In particular the
[[theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_index|fixed r=13 bank-separation family]]
already has a smaller joining head before any B block. That theorem
still excludes a fixed synchronous bank envelope; it supplies no
uncovered convergence instance. The half-ladder above treats r>=15,
where this earlier elementary donor does not pay.
