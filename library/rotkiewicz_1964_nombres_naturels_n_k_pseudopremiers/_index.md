---
name: rotkiewicz_1964_nombres_naturels_n_k_pseudopremiers
title: "Rotkiewicz (1964): Sur les nombres naturels n et k tels que les nombres n et nk sont à la fois pseudopremiers"
desc: |
  Shows that 23 is the least k above 1 for which some pseudoprime n has kn
  also pseudoprime, and builds pseudoprimes n and pn in prescribed residue
  classes from the cyclotomic values Phi_n(2) and Zsigmondy primitive
  divisors of 2^m - 1. Context for the primitive-divisor input of the ray
  Zsigmondy lemma L75 in the cycle area.
tags: []
sources: []
license: reserved
created: 2026-09-17T10:45:00Z
updated: 2026-10-08T14:54:07Z
---

# Rotkiewicz (1964): Sur les nombres naturels n et k tels que les nombres n et nk sont à la fois pseudopremiers

[[_index|..]]

[[rotkiewicz_1964_nombres_naturels_n_k_pseudopremiers/theorem_1|theorem_1]]: Rotkiewicz's theorem that the least integer k above 1 for which some
pseudoprime n has kn also a pseudoprime is k = 23, attained by n = 89 * 683
= 60787 and kn = 1398101.

[[rotkiewicz_1964_nombres_naturels_n_k_pseudopremiers/theorem_2|theorem_2]]: Rotkiewicz's theorem that for coprime natural numbers a and b and any
natural number k there are a prime p congruent to b mod a and k
pseudoprimes n_i congruent to 1 mod a such that each p n_i is a pseudoprime
congruent to b mod a.

***

A. Rotkiewicz, *Sur les nombres naturels n et k tels que les nombres n et nk
sont à la fois pseudopremiers*, Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis.
Mat. Nat. (8) **36** (1964), no. 6, 816--818 (note presented by
W. Sierpiński at the session of 10 June 1964).

The copy read for this card is the bdim (Biblioteca Digitale Italiana di
Matematica) digitization: a bdim cover sheet (PDF p. 1; it misspells "sont" as
"soni") followed by the three printed pages 816--818 (PDF p. $n$ is printed
p. $814+n$), a scan whose OCR text layer garbles the formulas; the statements
below were read on the page images. Provenance: a survey download of September
2026; the cover sheet names the record
<http://www.bdim.eu/item?id=RLINA_1964_8_36_6_816_0>; 354,579 bytes. Read
status: claims checked for Théorèmes 1 and 2 and Lemmes 1 and 2 (statements read
on the page images); the proofs were followed for structure only and nothing was
verified. The file prints the digitizer's notice on its bdim cover sheet (PDF p.
1), "L'utilizzo e la stampa di questo documento digitale è consentito
liberamente per motivi di ricerca e studio. Non è consentito l'utilizzo dello
stesso per motivi commerciali. Tutte le copie di questo documento devono
riportare questo avvertimento.", a research-and-study grant that forbids
commercial use and names no license, every other right reserved.

## Contents

A pseudoprime is a composite $n$ with $n\mid 2^n-2$.

- [[rotkiewicz_1964_nombres_naturels_n_k_pseudopremiers/theorem_1|Théorème 1]] (p. 816; proof pp. 816--817):
  the least integer $k>1$ for which there is a pseudoprime $n$ with $kn$ also
  pseudoprime is $k=23$; the corresponding numbers are $n=89\cdot683=60787$
  and $kn=23\cdot89\cdot683=1398101$. The proof uses Lemme 1 to exclude
  $1<k\le10$ and $k=13,14,18$, for which no pseudoprime divides $2^k-2$; it
  excludes $k=12,16,20$ because then $4\mid kn$ and no pseudoprime is
  divisible by 4; for $k=11,15,17,19,21,22$ it lists the pseudoprime divisors
  $n$ of $2^k-2$ and checks that no $kn$ is a pseudoprime. For $k=21$ the list
  gives only $11\cdot31$; a computation made for this card finds a second
  pseudoprime divisor of $2^{21}-2$, namely $11\cdot31\cdot41=13981$, but
  $21\cdot13981$ is not a pseudoprime either, so the theorem stands.
- [[rotkiewicz_1964_nombres_naturels_n_k_pseudopremiers/theorem_2|Théorème 2]] (p. 816; proof p. 818):
  for coprime natural numbers $a,b$ and any natural number $k$ there are a
  prime $p$ and natural numbers $n_1,\dots,n_k$ with $p\equiv b\pmod a$, each
  $n_i$ a pseudoprime with $n_i\equiv1\pmod a$, and each $pn_i$ a pseudoprime
  with $pn_i\equiv b\pmod a$. The proof takes $p$ in a progression $amq^2x+r$
  and applies Lemme 2, whose proof uses Zsigmondy's theorem [3] and Lemme 1 of
  [2], a note of the author with A. Schinzel (see also [1]); infinitely many
  such primes $p$ satisfying condition (5) of Lemme 2 are obtained as in the
  proof of Lemme 2 of the author's note [1].
- Lemme 1 (p. 816): if $n$ and $kn$ are pseudoprimes then $n\mid 2^k-2$.
  Stated with Théorème 1 on its result page.
- Lemme 2 (p. 817): let $p,q$ be primes and $m_1,\dots,m_{k+2}$ distinct
  natural numbers dividing $m$, and suppose (3) $m\mid p-1$ and
  $((p-1)/m,m)=1$; (4) $q^2\mid p-1$ and $ma\,\varphi(ma)\mid q-1$; (5)
  $(p-1)/m=q_1^{\alpha_1}\cdots q_s^{\alpha_s}$ with $q_1<\dots<q_s$ and
  $q_1^{\alpha_1}\cdots q_{s-1}^{\alpha_{s-1}}\nmid q_s-1$. Then each
  $n_i=f_{(p-1)/m_i}(2)\,f_{(p-1)/m_{i+1}}(2)$ with $1\le i\le k+1$ is a
  pseudoprime with $n_i\equiv1\pmod a$, where
  $f_n(2)=\prod_{i\mid n}(2^i-1)^{\mu(n/i)}$; the lemma does not introduce
  $a$, which in its use is the modulus of Théorème 2. Stated with Théorème 2
  on its result page.

## Compiled scope

All three printed pages were read on the page images; the statements above
were checked there, and the proofs were followed for structure only.
Nothing here is independently reviewed.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only. Lemme 2 builds its pseudoprimes from the
cyclotomic values $f_n(2)=\Phi_n(2)$, and with condition (5) uses
Zsigmondy's theorem on the primitive prime divisors of $2^m-1$ to put every
prime divisor of $f_{(p-1)/m_i}(2)$ in the class $1$ modulo $(p-1)/m_i$.
[[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_index|L75]] applies the same
theorem to $A^g-B^g$ with $A=2^{\hat n}$ and $B=3^{\hat k}$, the difference
$2^n-3^k$ along a ray of the cycle window, to obtain a ray-primitive prime
$p\equiv1\pmod g$; its citable carriers include
[[bilu_hanrot_voutier_2001_primitive_divisors/_index|Bilu–Hanrot–Voutier (2001)]]
and the corrected small-index tables of
[[abouzaid_2006_jtnb/_index|Abouzaid (2006)]], not this note. The note uses
only the case $B=1$ with base 2 and says nothing about differences of powers
of 2 and 3, nor about the coprime directions $g=1$, where
[[../wiki/research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|L75's walled primitive-ladder door]]
records why the machinery does not transport. It is an example of the
technique, not a consumed result; no lead or claim consumes it.
