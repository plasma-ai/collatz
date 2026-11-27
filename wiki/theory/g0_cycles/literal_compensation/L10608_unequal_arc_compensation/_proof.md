---
name: theory/g0_cycles/literal_compensation/L10608_unequal_arc_compensation/_proof
desc: "Unequal common-height arcs preserve the whole primitive factor 193 and give a strict native literal descent despite unequal lap shifts."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10608_unequal_arc_compensation/_proof

***

The three arcs have lap lengths 6,5,1 along the primitive ray(1,2).
They start at height zero; exchanging the last two preserves every
height with multiplicity. Holding U first, the shifts of U,V,W are
(0,1,-5). They are not congruent modulo 12.

Nevertheless exact composition gives

    D=2^24-3^12=16245775=193*84175,
    Phi_12(4,3)=4^4-4^2*3^2+3^4=193,
    C(s)=9532849=193*49393,
    C(t)=7951793=193*41201,
    C(t)-C(s)=-193*8192.

The quotients49393 and 41201 are coprime to84175. Hence both normalized
unit-forcing cycles have exact conductor 84175. Their native integer
phases are

    x=(49393,116177,216353,366617,592013,930107,
       22457,75773,155747,68927,72739,37799),
    y=(41201,103889,197921,338969,550541,867899,
       20999,36793,97277,188003,81023,81811).

Every phase is positive and odd. Direct substitution in all twelve
rows, including the last, gives exactly the source and target words.
The phases in each list are distinct, so both periods are primitive 12;
their displayed maxima give the strict rank drop.

Congruent lap shifts are a sufficient scalar-invariance condition for
an arc sum. They are not necessary for the source-dependent residual
sum to vanish. This witness disproves an impossibility argument that
replaces that sufficient condition by necessity. It does not assert
unit-source admission: the native forcing is 84175.

The separate scalar replay reads the exact words and roots from
evidence/assets/witnesses.json under the linked research owner. A finite
marked-level census at(12,24), restricted to levels with 3 through 6 arcs,
has 578 primitive source classes admitted at 193,10913 nonrotation
permutation events and 48 events preserving193. Those are marked events,
not48 distinct target classes; the explicit witness alone proves the
existence statement.
