---
name: theory/spine_potential/L10510_ge_cheap_core_coherence/_refutation
title: "A proposed formal coherence inference from cheap equal source values \u2014 refutation"
desc: "Two cheap primitive coprime formal pairs on one positive finite source share their virtual source but have a nonzero Wronskian with a simple rational root."
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# A proposed formal coherence inference from cheap equal source values — refutation

***

Take $d=13,s=5$, word $111100000010110001$, and
$y_0=44845516219039159071969236150648831$. This is the affine
source appearing in the
[[research/spine_potential/ge_bin_source_forms/zero_lines|literal zero-line tests]].
Set

~~~text
P coefficients, low degree first:
[21884509439,-10934140236,-9009527356,-14779644943,
 -33506081052,38052193862,-18512769264,17575278895,
 48586875281,-16059020786,-23400767548,-36136476936,
 50254655875,-14015085231].
~~~

Let $H=(128X-243)X^4$ and $P'=P+H$. Both fitted forms have
$N=115,S=-y_0,Y_0=0$. Their larger signed masses are respectively
176353513352 and 176353513595. Their normalized full bills are

$$
\frac{72166933374157317734247938287691060243753}
     {268516478581740197007037450457977970491392}<1,
$$

$$
\frac{72166933451167091698112874428615779970345}
     {268516478581740197007037450457977970491392}<1.
$$

Nevertheless their $W$ is $(243z-128)D(z)$, where

~~~text
D coefficients, low degree first:
[-14015085231,50254655875,-50151562167,12838803096,
 -1940841847,-10950369203,-21884509439].
~~~

The exact evaluation $D(128/243)\ne0$ shows that this is a simple
rational root, not the zero polynomial. Both pairs $(A,B)$ are
coprime over $\mathbb Q[z]$. The two next formal coefficients at
index 18 are $7355666853/667385011$ and
$154469004041/14015085231$, respectively, both nonbinary. Equality
of the virtual source does not give a common formal or binary core.

Dividing their base difference by $128X-243$ returns $X^4$, now
fitting six residuals, with value
582511150864281650857254747159658496. Its normalized full bill is

$$
\frac{119933880309203825379982344277064177249061167593657}
     {905518775176123833957482496}>1.
$$

Thus automatic cheapness after division also fails. This does not
contradict the full-envelope descent in
[[theory/spine_potential/L10507_ge_short_nonroot_forms/_index|the short-form construction]]:
the base difference's coefficient envelope on this source is unpaid.
The integer source exits the binary alphabet after its 18 retained
digits; its next required digit residue is 71. No infinite positive
source or counterexample to GE_bin is claimed.
