---
name: theory/g1_tower/L3381_slow_cube_free_h1_exclusion/_proof
desc: |
  Symbolic H1 and cube-freeness, followed by a rational backward
  extension of long constant-base Thue-Morse blocks and its height bound.
tags: []
sources: []
created: 2026-10-26T10:30:00Z
updated: 2026-10-26T10:30:00Z
---

# theory/g1_tower/L3381_slow_cube_free_h1_exclusion/_proof

***

## The formal word

Write t_j=s_2(j) mod 2. It satisfies t_(2j)=t_j and
t_(2j+1)=1-t_j. The sequence is cube-free by the following elementary
argument. A cube of even period 2q projects, on either parity of
positions, to a cube of period q, possibly complemented.
For an odd period p, consider the middle p+1 letters of a hypothetical
cube. Every adjacent pair beginning at an even index differs.
A pair beginning at an odd index also differs, by shifting it
backwards by p to an aligned even pair in the same cube. Hence
the middle p+1 letters alternate. Their endpoints, distance p apart,
are unequal because p is odd, contradicting the period. Repeatedly
halving an even period therefore excludes every cube.

The parity of d_j=6+2b_j+t_j is t_j, so a cube of depths would project
to a cube of these bits. Thus the depth word is cube-free.

The integer sequence b_j=floor(log2(log2(j+2))) is nondecreasing,
tends to infinity, and increases by at most one in one step. Thus
d_j>=6, d_j tends to infinity, and d_(j+1)-d_j<=3.
At successive anchors c_(j+1)=c_j+d_j+1,

~~~text
B_(c_(j+1))-B_(c_j)
   =3(d_(j+1)-d_j)-2(d_j+1)<=-5.
~~~

Within a one-run, B decreases by five at each step. At its single
zero, the next anchor has larger B, since 3d_(j+1)-2>0.
The anchor scores strictly decrease to minus infinity, and all
future maxima are attained. Each anchor is present-dominated.

If c_j+r, 0<=r<d_j, is present-dominated, comparison with the next
anchor gives

~~~text
5(d_j-r)>=3d_(j+1)-2.
~~~

Thus its depth is at least (3d_(j+1)-2)/5, which tends to infinity.
No zero is present-dominated. This proves formal H1 with its
eventual-always quantifiers.

We have d_j=O(log log(j+2)), while c_j>=7j. Hence
d_j/log2(c_j+2) tends to zero. Also c_j has order j log log j,
so a fixed number of completed runs has vanishing depth fraction.
Cube-freeness makes every literal power exponent at most two;
the un-repeated depth in any concatenation of such powers is
at least half its represented depth.

## The same-integer contradiction

Suppose a positive integer realizes this word. At the exit of run j
write Y_j=x_(c_j+d_j)+1. Then Y_j is a positive odd integer and

~~~text
Y_j=f_(d_j)(Y_(j-1)),    f_e(Y)=3^e(Y+1)/2^(e+1)      (j>=1).
~~~

The initial Y_0 is fixed throughout the argument.

For an integer t>=1 set

~~~text
J=2^(2^t), E=2^(2^(t+1)-1), d=6+2t.
~~~

For every J<=j<E, b_j=t, so the actual destination depths there
are d+t_j. Let A_J be the chronological composition of the first
J maps f_(d+t_j), now starting at index zero. Define the rational
backward extension Z by

~~~text
A_J(Z)=Y_(J-1).
~~~

It is a uniquely determined rational function of the actual earlier
endpoint. It is not a newly chosen integer realizer.
Composing the remaining maps, which agree with the actual word,
shows that the full first E=2^n maps at this constant base send Z
to the actual integer Y_(E-1). L3380 applies.

Here is the complete height price of this extension. Write

~~~text
A_J(Z)=(3^D Z+C_J)/2^K,
D=sum_(j<J)(d+t_j),   K=sum_(j<J)(d+t_j+1).
~~~

All depths are at least two. Thus 2^K<3^D and
0<C_J<=9*3^D: each elementary affine map has fixed-point
offset in (1,9], and composition makes the offset a positive
weighted mean. Therefore

~~~text
Z=(2^K Y_(J-1)-C_J)/3^D,
H(Z)<=3^D(Y_(J-1)+9).
~~~

For the earlier actual portion, every destination depth is at most
d+1. The elementary inequality
f_e(Y)+9<=3^e(Y+9), for Y>=1 and e>=1, yields

~~~text
log2(Y_(J-1)+9)<=log2(Y_0+9)+log2(3)(d+1)J,
log2 H(Z)<=log2(Y_0+9)+2log2(3)(d+1)J.                (1)
~~~

The first E Thue-Morse bits contain equally many zeros and ones.
Their total clock is (2d+3)E/2. The endpoint is an integer, so
[[theory/g1_tower/L3380_thue_morse_reset_budget/_index|L3380's
finite block bound]], followed by (1), gives

~~~text
(2d+3)E/2
 < 30log2(3)(d+1)J+15log2(Y_0+9)+97d+134.
~~~

But E/J=2^(2^t-1) tends to infinity, while d=6+2t.
The one fixed integer Y_0 contributes a constant. This is impossible.

The contradiction uses the entire denominator and numerator of Z.
The symbolic word still has compatible finite positive-integer lifts;
those lifts vary with the endpoint and do not contradict this proof.
The periodic cyclic controls are not this cube-free unbounded-depth
word. No general conclusion about arbitrary H1 words follows.
