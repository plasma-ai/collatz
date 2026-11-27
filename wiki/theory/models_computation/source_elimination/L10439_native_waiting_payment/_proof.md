---
name: theory/models_computation/source_elimination/L10439_native_waiting_payment/_proof
title: "Native waiting families with an actual original payment \u2014 proof"
desc: "Every guarded P(EOO)^sV word has ordinary positive lifts and a literal cheaper power-donor merger, including the unchanged contrary original."
tags: []
sources: []
created: 2026-10-28T14:30:00Z
updated: 2026-10-28T14:30:00Z
---

# Native waiting families with an actual original payment — proof

***

Author-recorded proof. Let E=0 and O=1 denote the shortcut branches.
Use the original parameterization stated on the claim card. The
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511 progression supplies
integrality, canonical rank R and the native entrance at head clock N+36]].
For clarity, 3^23<2^37 gives R>2^(N-2), whereas 2^36<3^23 and
17*2^30<4*3^23 give R<2^N. Thus 2^(A+d)<R for d=3,15,31.

The prescribed base integer is

```text
j_*=79263382284438508735224004088978672501558425580518032074380658378817084824458051594619645690753691454818572449389504832513240192017822780677955768243261165454130064646048349172147777201982732309602377648324070372374769330601034712
```

Define F=('11110000' repeated41 times) truncated to326 letters,
followed by '101' repeated100 times and '0000100000000'. Define
P=F followed by

```text
11101001101110101011101110111111110010111111010111100011001101110011011010111001010011010111101101101011001000000100101001000000
```

and define V by

```text
111010101001011001100100101111000101001111101010000000000000001010111001111000101110100011111101110111110001011000111000110001110011100
```

The same exact inputs are retained in the shared evidence's
`assets/native_inputs.json`. Its `prepare` leg reconstructs the native
word from j_* by modular powers; it does not assume the cached outcome.


## Actual payment

For d=3 or31 take z_d=3^(A+d)-1. Canonical head2^(A+d)-1
reaches z_d after A+d odd steps. Direct modular replay gives a native
902-letter donor word V_d. If the affine maps are

    T_W(x)=(a*x+b)/2^902,
    T_(V_d)(x)=(c*x+e)/2^902,

the independently reconstructed coefficients satisfy

    a=3^d*c,              b-10*a=e-c.

The odd counts are506,503,475 for W,V_3,V_31 respectively.
The evidence recomputes both full donor words and carries as exact integers.
These identities prove the literal merger; native residue checks fix
every letter, and all actual starts are positive integers. Full head
clocks are

    source N+938,
    donor d3: A+905,
    donor d31: A+933.

The profile starts at the **even endpoint**3^(A+d)-1, not the odd
label2*3^(A+d-1)-1. These two endpoints differ by one forward step;
the displayed clocks refer to the even endpoint.

A compact pair state(e,c) means z=3^e*x+c/3^max(0,-e).
For both d3 and d31 the state after P is(3,263). At total clock898,
after the actual next131 letters, it is(-1,-2), exactly x=3z+2.
The two companion values are identical there. This attaches the same
covered positive companion to q3 instead of q31, with q3=2^-28*q31.
Both are below R. The current companion value is huge and therefore
could not have previously entered the invariant1,2 cycle.

The final source letters are OOEE. For x=3z+2 a simultaneous native
O preserves the relation; the first E gives x=3z+1; a following
source E gives equality because z is then odd. Thus every native
O^r EE at this chart coalesces. This proves the final absorption and
separates covered re-entry from an unsupported clock reset.

The word remains native on j=j*+2^898*t, t>=0. Indeed
A=A0+DA*j with A0=121033243190, DA=125524238436, and
v2(3^DA-1)=4, so the order modulo2^902 is2^898. j* is the
least representative for this word. This extension was not used to
replace j* in the decisive test.

The meeting is later than the separately retained finite nonmerger windows; it does not contradict their stated scopes.

## Arbitrarily long native waiting and all first exits

At P the state(3,263), or z=27x+263, has the exact native return

    E: (3,263)->(4,395),
    O: (4,395)->(3,184),
    O: (3,184)->(3,263).

The source action is x->(9x+10)/8=-10+(9/8)*(x+10).
The block is native exactly when8 divides x+10. A positive integer
cannot wait forever: v2(x+10) is finite and falls by3 per block.
After s=floor(v2(x+10)/3) such blocks, the complete split is

| Remaining valuation | First exit | Compact state |
| --- | --- | --- |
| 0 | O | (2,127) |
| 1 | EE | (5,593) |
| 2 | EOE | (3,92) |

This is an exit theorem, not an absorption theorem.

For every s>=0 set W_s=P(EOO)^s V. The loop restores both d3
and d31 pair states, so V gives the same covered return and payment.
The source odd count is506+2s, the donor counts503+2s and475+2s,
and the source meeting clock902+3s. Both canonical prices stay<R.

These are ordinary positive originals. A finite word w of length L specifies a
unique starting residue r_w mod2^L by inverting its odd affine
coefficient. Here require3^A=r_w+10 mod2^L. All W_s share P's
first four letters, so the target is in the coset3^A0 mod16.
Successive binary lifting with v2(3^DA-1)=4 gives one class j_s
modulo2^(L-4). Its nonnegative representatives lie in the same
integral L5511 progression. This proves existence for every s, rather
than extrapolating a finite panel; s=0 gives exactly j*.

The reserve is exact. For P's map(a*x+b)/2^767, direct arithmetic
gives v3(b-10a+10*2^767)=75. The other numerator term has
valuation A+438>75. Hence after P the actual v3(x+10)=75, and
each EOO increases it by2. The departure reserve is75+2s. V begins
with O, so W_s has exactly s such waits. Tests at s=0,1,2,3,4,8,
16,32,128 independently reconstruct both donor identities. The loop
proof and lift, not those nine examples, establish the family.

Every W_s family member pays. An arbitrary actual exit need not continue by V.
Claiming that this family covers every prescribed original would repeat
the selectable-cylinder error.

## Verification and controls

The shared evidence's waiting group independently composes both native
word maps, checks the two donor prices and all nine stated family
calibrations, and reconstructs the unchanged j_* case. The infinite
conclusion uses the return identity and binary lifting argument above.
The control 3x-1 map permits the positive EOO cycle at10; the +1 map's
reference cycle is negative. The O^rEE absorption and original entrance
are checked only with their +1 affine constants. The shared calibration
group retains all four stipulated control cycles. Neither finite native
coding nor positive integer finite exit alone proves universal convergence.

No independent review or formalization is claimed.
