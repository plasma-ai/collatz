If `r_k ~ C k^p` for fixed C,p>0, every fixed-J ratio tends to
one: divide `r_(k+J)/r_k` by `((k+J)/k)^p` and use the two
asymptotic equivalences. These schedules survive the rational necessary
condition, as do any other schedules satisfying that condition.

A polynomial upper bound, or even two-sided polynomial comparability,
does not imply this conclusion. For example, set r_0=0 and

```text
r_k = 2k+4^m,       2^m <= k < 2^(m+1),       k>=1,
d_j = 1,           g_j = r_(j+1)-r_j-1.
```

All run lengths and gaps are positive integers, and `r_k=Theta(k^2)`.
For every fixed J and n=2^m sufficiently large,

```text
r_n/r_(n-J) = (n^2+2n)/(n^2/4+2n-2J) -> 4.
```

A fixed-J interval eventually crosses at most one dyadic boundary.
Away from boundaries its ratio tends to one; across a boundary the
same calculation gives four. Thus the fixed-J limsup is four.
This example fails the rational necessary condition despite its
polynomial comparability.

Neither DIV* nor TENDING is proved to contradict the surviving
fixed-cluster condition. Excluding integer seeds in that class remains
the gap to the full tower-horn exclusion.
