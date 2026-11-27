---
name: research/models_computation/native_seam_return/local_preliminaries
title: "Local valuations, shadow exits and exact return domains"
desc: "Elementary arithmetic of translated native cycles, including full height charges and the terminal-cylinder obstruction."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:00:00Z
---

# Local valuations, shadow exits and exact return domains

***

All results here are elementary author-recorded arguments, with exact finite
checks in the local evidence. They supply the preliminary links of
[[research/models_computation/native_seam_return/_index|the whole-cycle sketch]].
For controls use an odd coefficient m>=3 and c in {1,-1}. A positive native
cycle has labels x_j, exponents a_{j+1}, P_j=2^{a_1+...+a_j},
E=sum a_i, Q=P_{n-1}=2^q, D=2^E-m^n and
S=sum_{j=0}^{n-1}m^{n-1-j}P_j, so Dx_0=cS. Ordinary source labels are
odd integers. Rational controls have odd reduced numerators and denominators.
The shortcut map T sends an odd input to (mx+c)/2 and an even input to x/2.
Whole height includes mx+c before this division.

## Complete first deviation

For a positive integer shift s put y=x_0+sQ and u=Ds+c=2^beta u', u'
odd. The first n-2 odd steps retain their exponents and have labels
x_j+s m^jQ/P_j. For h=x_{n-1}+s m^{n-1}, closure gives mh=2^{a_n}y-u.
Consequently the next exponent and label are exactly:

| Condition | Incoming exponent | Next odd label |
|---|---|---|
| beta<a_n | a_{n-1}+beta | (2^{a_n-beta}y-u')/m |
| beta>a_n | a_{n-1}+a_n | (y-u/2^{a_n})/m |
| beta=a_n | a_{n-1}+a_n+d, d=v2(y-u') | (y-u')/(m2^d) |

The earlier perturbations remain even relative to the source odd quotients,
and the table follows by taking the valuation of mh. Positivity excludes a
zero numerator in the equality case. The first row closes with the prescribed
remaining exponent a_n-beta exactly when u'=c. It is not a classification of
later returns under other words. Original closure is used in this calculation.

## Finite shadow and the exit

Put rho=x_0-cQ/D and K=q+beta. Then y-rho=2^K u'/D, and induction on
the common shortcut prefix gives

\[
T^j y-T^j\rho=m^{o_j}2^{K-j}u'/D,\qquad 0\le j\le K,
\]

where o_j counts its odd steps. Parities agree for j<K and disagree at
j=K: the difference there has valuation zero. Agreement at the endpoint
would be false. The exit term is m^{o_K}u'/D, with no additional c.
For the canonical family s=c(2^beta-1)/D one has u'=c.

The shadow itself satisfies T^E rho=rho/m, with n-1 odd steps and word
(a_1,...,a_{n-2},a_{n-1}+a_n). Substitute s=-c/D in the h identity;
the earlier shifted labels remain odd, and the last merged valuation is
exact. Also rho>0 since S>Q and c/D>0. This scaling identity is not
periodicity of the shadow or return of the original integer.

For an ordinary source, gcd(D rho,D)=1 when |D|>1. Writing X=D rho,
the rational native map changes X to (mX+cD)/2^a. As both m and 2 are
coprime to D, its gcd with D stays one. Thus the shadow's exact denominator
is |D| forever. The transported residue is

\[
D\rho_L\equiv-cm^{o_L}Q2^{-L}\pmod D.
\]

A changed shadow cycle may have a different word denominator D_G; its word
numerator must then be scaled by D/D_G before using this residue. A formula
of the form DS modulo D is identically zero and cannot encode it.

One adjacent unit transfer between positive source exponents changes just
one partial power after a cyclic cut away from that transfer. Its change in
S is a signed power of m times a power of 2, a unit modulo D. Therefore
no such neighbor of an integral source word is integral when |D|>1.
This is a local obstruction, not a prohibition on arbitrary changed words.

The signed seven-cycle has observed shadow types (74,136), (14,22) and
(7,11), so preservation of the source type is already false on that control.
The production-five shadow probes reach their stated diagnostic limits;
this is no nonreturn or divergence verdict. Repeated terminal words have
the sibling (2,...,2,1,3); its largest odd label is
2-3^{n-1}/(4^n-3^n), and its whole maximum is
7-3^n/(4^n-3^n)>4. In the tested presentations n=2,...,7 its only
integral adjacent unit neighbor is the terminal source.

## Parameter domains and whole excursion height

For a specified parity word W=(p_0,...,p_{L-1}), let h_j count preceding
odd steps and set B_0=0. Use B_{j+1}=B_j when p_j=0 and
B_{j+1}=mB_j+c2^j when p_j=1. On the word's actual cylinder,

\[
z_j(s)=\frac{m^{h_j}(x_i+Q_i s)+B_j}{2^j}.
\]

To land in x_l+Q_l Z, put A=m^{h_L}Q_i,
V=m^{h_L}x_i+B_L-2^Lx_l and M=2^LQ_l. The new parameter is
R(s)=(As+V)/M. For integer s it requires V integral and gcd(A,M)
dividing V. If so its membership domain is one congruence class modulo
M/gcd(A,M), intersected with the actual parity cylinder and R(s)>0.
No itinerary or positivity condition is implicit in the divisibility alone.
When L>=E, as in the retained source-family tests, that congruence fixes
the input modulo 2^L, so one representative tests the itinerary.

The exact charge is

\[
H_W(s)=\max\bigl(\{z_j(s):0\le j\le L\}
 \cup\{mz_j(s)+c:j<L,\ p_j=1\}\bigr).
\]

This finite affine envelope includes the endpoint and every unhalved odd
production. A homogeneous logarithmic endpoint estimate alone would omit
the offset and the intermediate maximum.

For the merged overlong first block, a return to the same ordinary source
family has the particularly simple formula

\[
R(s)=\frac{m^{n-1}s-C_0}{2^E},\quad
C_0=(m-1)x_{n-1}+c,\quad m^{n-1}s\equiv C_0\pmod{2^E}.
\]

The congruence enforces the actual block. For c=1 it gives R(s)<s when
R(s)>0, but the domain is not invariant: increasing s by 2^E changes
R(s) by the odd number m^{n-1}, so images range over every dyadic residue.
Its affine fixed point -C_0/(2^E-m^{n-1}) is negative for c=1, excluding
an infinite positive iteration of this one contracting branch.

| Ordinary source | Input class | Input s | Output R(s) |
|---|---|---:|---:|
| 3x-1 at 5 | 7 modulo 8 | 7 | 1 |
| 3x-1 at 17 | 829 modulo 2048 | 829 | 295 |
| 5x+1 at 13 | 85 modulo 128 | 85 | 14 |
| 5x+1 at 17 | 117 modulo 128 | 117 | 22 |
| Threefold terminal 3x+1 word | 43 modulo 64 | 43 | 6 |

All displayed outputs leave their input class. The last gives
689 to 97 after six shortcut steps, with whole excursion maximum 2068.
Repeating the original cycle word does not provide invariant precision:
the test input s=2^{rE} returns after r periods to parameter m^{rn}, odd
and outside the next input class. This is checked for r=1,2,3 at every
fixture seam. Adaptive unions of words are outside this single-branch
obstruction and remain unsupplied.

## Terminal recovery cannot use a finite cylinder alone

For m=3 and c=1 or -1, every nonempty finite parity cylinder contains
arbitrarily large positive ordinary integers reaching 1. If a word has L
shortcut steps and h>=1 odd steps, its formula is (3^h z+B)/2^L, with
3 not dividing B: the last odd contribution is a signed power of two and
all earlier ones are divisible by 3. The powers of 2 exhaust the units
modulo 3^h. Indeed the order is 2 modulo 3 and
v3(4^{3^r}-1)=r+1 follows by cubing 1+3^{r+1}u inductively.
Choose q so 2^{L+q}=B modulo 3^h, and increase q by the order until
z=(2^{L+q}-B)/3^h is positive and larger than any prescribed bound.
It has the word's unique parity residue modulo 2^L and T^Lz=2^q.
The all-even word is immediate. Large enough z also makes every intermediate
value positive for the signed map.

Thus a finite dyadic refinement alone cannot transfer nonterminality from a
source cycle to all translates in that class. This does not decide the sparse
canonical values t_k. The same construction works for m=5: start with order
4 and lift v5(16^{5^r}-1)=r+1. Explicit overlong preimages include 4193
for both production-five source families and 115 for the signed cycle at 5.

The following seven fixed witnesses are complete native replays, not a bound
on arbitrary orbits:

| Start and map | Reached cycle | Full excursion maximum |
|---|---|---:|
| 79/5, 3x+1 | (23,37,29)/5 | 368/5 |
| 143/5, 3x+1 | 1/5 | 656/5 |
| 19/7, 3x+1 | (5,11)/7 | 64/7 |
| 131/7, 3x+1 | (5,11)/7 | 472/7 |
| 97, 5x+1 | (3,1) | 1216 |
| 19, 3x-1 | (7,5) | 56 |
| 29716530481, 3x+1 | 1 after 87 odd steps | 89149591444 |

Both production-five source cycles give the same overlong integer 97: from
13 use beta=6,s=21,Q=4; from 17 use beta=4,s=5,Q=16. Its path is
97,243,19,3,1,3. Short seam transfers also go both ways in cycle height:
13+4=17 gives maximum 216 instead of 416, whereas 17+16=33 gives 416
instead of 216. Rational terminal fibers and finite native prefixes cannot
be imported as an integer cycle decoder.
