---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/finite_phase
desc: "Exact moment bounds and the equal-slope boundary exclude finite fixed-word covers at the first seven ladder phases."
created: 2026-10-29T15:57:23Z
updated: 2026-10-29T15:57:23Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/finite_phase

***

Write T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. E and O denote these letters with their actual parity guards. A word P has affine data (3^j,C_P,2^L), where j is its odd count and L its length. Every parameter below is an ordinary integer.

For (c,b0)=(35,40) or (19,278), take b=b0 modulo486, b>=b0, and set

    N=b+1,  theta=1024/729,
    n_b=(1024*2^b-1024-3c)/729=(512*2^N-1024-3c)/729,
    M_N=2^N-1,  S_N=3^N-1,
    T_I=2^(N-I)*3^I-1,  0<=I<=N.

The originals are positive integers. For c=35 and19, respectively, the native words F_a are OOOOEOOO and OOOOOEOO. Their data are (2187,9c+2048,256). Substitution gives

    n_b --F_a EE--> T_1 --O^(N-1)--> S_N,
    M_N ------------------O^N-----> S_N.

The first path takes N+9 steps. Integer start and integer formal endpoint force all intermediate native guards: a wrong parity introduces a denominator2 that subsequent odd-numerator affine steps cannot cancel. The displayed paths therefore prove convergence equivalence between n_b and M_N; they do not make M_N an affordable induction call.

A useful actual smaller original is p=M_(N-1). Its price is always measured against n_b:

    n_b-p=[295*(2^(N-1)-1)-3c]/729>0.

It need not equal the genuine top-bit head. A native co-orbit certificate with p closes n_b by ordinary strong induction. Later values of either trajectory may exceed n_b and are never repriced.

## Exact failure of the proposed measure bound

Consider, for a residue-2 node of asymptotic ratio rho, the candidate bound `g(rho)<=theta/rho`, and for a fresh ternary coordinate the bound `theta/(2rho)`. Neither bound is valid.

First take `rho=3/2`, with current residue 2 modulo 3. The inverse odd step is always integral and has new ratio 1, strictly below theta. Thus the covered probability is 1, whereas the proposed bound is

    theta/rho = 2048/2187 < 1.

Assigning zero to a residue-0 child is invalid when that child is already paid. The rule “residue 0 gives zero” applies only before payment.

There is also a direct counterexample to the fresh-coordinate bound, independent of any recurrence. Take `rho=2` and a uniform coordinate x in Z_3. Incoming word O is paid on `x=2 mod3`; its ratio is 4/3. Incoming word OOOE is paid on `x=13 mod27`; its ratio is 32/27. The classes are disjoint. Their measure is

    1/3 + 1/27 = 10/27 = 270/729 > 256/729 = theta/(2rho).

These candidate estimates do not certify the desired upper bound. The following argument uses a different supersolution and exact rational arithmetic.

## A valid exact moment repair

Let f(rho) be the Haar probability that some finite incoming word gives a strict leading-ratio payment from a fresh ternary coordinate. At finite word depth, splitting by the first inverse letter and using the union bound gives

    f(rho) <= f(2rho) + (1/3) f(2rho/3)

while rho>=theta. Both coordinate maps preserve the relevant uniform measure: doubling preserves Haar, and conditional on x=2 mod3, `(2x-1)/3` is uniform. No independence of the two branches is claimed.

For s=1 and s=2, `(theta/rho)^s` is a supersolution, since

    2^(-s) + 3^(s-1)*2^(-s) = 1.

At a paid node rho<theta the supersolution is at least 1. Induction on finite word depth, followed by increasing union, proves

    f(rho) <= min(1, theta/rho, (theta/rho)^2).

For a node with p known ternary digits, bounds uniform over the specified residue are

    B_p(rho) = min(1, 2^p*theta/rho,
                     (12/5)^p*(theta/rho)^2).

Proof: if the known first digit is 0, no odd inverse can occur before payment; if it is 1, first double; if it is 2, the first odd inverse can follow 0,2,4,... even inverses. Sum the resulting geometric series and use the bound with p-1 known digits. The respective multiplicative constants are

    (3/2)/(1-1/4) = 2,
    (3/2)^2/(1-1/16) = 12/5.

The boundary value 1 is also bounded. These are bounds on the same event, so their minimum is valid.

`evidence/util/measure.py` refines known residues with exact Fractions. It retains every allowed first-odd branch, uses B_0 at fresh digits, and stops a tail only with B_p at that tail's exact coordinate and ratio. The cutoff 1/100000 controls work, not precision: discarded work is replaced by a proved rational upper bound. No probability is set to zero on a truncation. The recursion terminates because each odd step reduces the known precision and the even tail makes rho grow geometrically.

The exponent class b=b0 mod486 parametrizes uniformly the units `2^(b+1)` in its class modulo 3^6. This uses the exact order of 2 modulo powers of 3. Refining to J=9 and averaging the 27 conditional classes gives these exact upper bounds for all strict-leading-ratio ancestors of T_6:

| b0 | Exact rational upper bound | Safe decimal bound |
| --- | --- | --- |
| 40 | 10739666506339574626201 / 18139852800000000000000 | < 0.593 |
| 278 | 161486014570092334376189 / 272097792000000000000000 | < 0.594 |

Every earlier ladder phase T_0,...,T_6 reaches T_6 by a native O run. The actual source prefix reaches T_1 and hence T_6. Therefore the single T_6 calculation covers all these earlier phases and source-prefix targets; it is not an unjustified sum over phases. No uniform bound for all I is proved.

`evidence/util/calibration.py` separately enumerates finite incoming words on 605 conditional instances and confirms that every fully covered tested cylinder receives upper bound 1. It also checks the counterexamples above. These are author checks, not independent scrutiny.

## Equality of leading coefficients cannot be omitted

An incoming word with L letters and j odd letters at T_I has predecessor

    p_b = rho*2^b - (2^L+C_P)/3^j,
    rho = 2^(1-I+L)*3^(I-j).

The condition `rho<theta` is sufficient for eventual payment. It is not an iff unless rho=theta has been checked: at equality the constant decides.

Here equality forces

    L=I+9, j=I+6,

so the word has exactly three E letters. Its price difference is

    n_b-p_b = [2^L+C_P - 3^I*(1024+3c)] / 3^(I+6).

At I=0, exhaustive testing of the 84 words with L=9,j=6 gives no integral predecessor for either residual family. At I=1, exhaustive testing of the 120 words with L=10,j=7 gives exactly the original word F_a EE, whose predecessor is n_b itself and is unpaid.

This finite check extends to every I>=1. In inverse order T_I is -1 modulo 3^I. Until the first even inverse, an O inverse keeps -1 while consuming one digit. Suppose that first even occurs after ell<=I-2 odd inverses. With only three even inverses available in the entire word, the next odd inverse must follow exactly two evens: one or three gives residue 1 and is not allowed. After two evens and one odd the shadow is -3 modulo 3, so no further odd inverse is possible. But at least seven odd inverses are still required. This is impossible. Thus every valid word ends in the native suffix O^(I-1), leaving the I=1 test. It gives only n_b.

So there is no equality-slope paid word at any ladder phase. `evidence/util/equality.py` additionally reproduces the reduction numerically for I=0,...,10 and all three original exponent families.

Combining this equality analysis with the rational measure bound proves the following restricted obstruction: every finite set of fixed incoming words from the phases T_0,...,T_6 and the preceding source prefix misses infinitely many ordinary members of either residual family. Words with rho>theta can pay only finitely many b each. The strict-leading-ratio word cylinders have total Haar measure below 0.594; a finite union cannot cover the exponent space. Its nonempty clopen complement contains arbitrarily large ordinary b in the original class.

This does not assert an ordinary integer outside every possible finite certificate. An infinite collection of clauses with unbounded complexity can cover all ordinary members while omitting profinite points. Nor does absence of a finite cover imply a Theta(b) digit lower bound. No such digit lower bound is proved. The [moving-target junctions](mersenne_junctions.md) show why post-ladder shadow restoration must be considered separately.
