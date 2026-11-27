---
name: theory/models_computation/burst_compression/L4472_tight_spanning_bound/_refutation
title: "A ternary projection obstruction at order three"
desc: "Every vector using the last coordinate pays a factor 3^20, exceeding the tight counting bound."
tags: []
sources: []
created: 2026-10-27T23:16:45Z
updated: 2026-10-27T23:16:45Z
---

# A ternary projection obstruction at order three

***

Take $n=3$, $M=24$, $d=6$, and the local bits $001000000$ at indices
$18,\ldots,26$. All other bits may be zero. The row-cleared local matrix,
with each row divided by its integer content, is

$$\mathcal A=\begin{pmatrix}
22876792454961&22876792454961&20334926626632&16067102519808&11284439629824&7925422620672&4398046511104\\
344373768&387420489&387420489&344373768&272097792&191102976&134217728\\
373248&472392&531441&531441&472392&373248&262144
\end{pmatrix}.$$

Row content division does not alter the rational or integral kernel. Exact
elimination of columns $4,5,6$ gives, for every integral $r$ in that kernel,

$$17\cdot2^{36}r_6
=3^{20}(2465r_0+1953r_1+1224r_2+512r_3).$$

The three eliminated columns form a nonsingular matrix; its inverse times
the first four columns verifies the displayed coefficients exactly. Since
$17\cdot2^{36}$ is coprime to three, $3^{20}\mid r_6$. The kernel does
contain a vector with nonzero last coordinate, for example

$$(740706201,143173535,-431523039,-798912881,
-888488581,-494367705,3486784401).$$

Direct multiplication by $\mathcal A$ is zero, and its last coordinate is
$3^{20}$. Every rationally spanning family of integral kernel vectors must
therefore include one with norm at least $3^{20}$.

On the other hand, $S_3=37$ and

$$B_3^4=7^3\,3^{74}<3^{80}=(3^{20})^4,$$

because $7^3=343<729=3^6$. Thus no spanning family lies inside the tight
bound $B_3$. This refutes the stated all-word, all-order assertion, not
merely one basis algorithm's output.

The larger proposed bound $3^{4n^2+4n}$ at $n=3$ exceeds this divisor.
Neither that bound, cofinal tight spanning along an infinite word, nor
existence of one short source-avoiding vector is refuted. A finite local
pattern is not a divergent positive integer orbit.
