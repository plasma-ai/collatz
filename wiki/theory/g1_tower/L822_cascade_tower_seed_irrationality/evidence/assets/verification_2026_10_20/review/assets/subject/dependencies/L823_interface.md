[cut]

## 1. The literal telescope and all subsums

Let A_j=sum_(i<j)d_i, and set

```text
X_j = 2^r_(j+1) / 3^A_(j+1),
Y_j = 2^(r_j+d_j) / 3^A_(j+1),
F = sum_(j>=0) (X_j-Y_j).
```

Each one-run contributes
`2^r_j/3^A_j - Y_j` to the negative seed. Summing the first m
blocks gives

```text
sum_(t<r_m) w_t 2^t/3^O_(t+1)
  = 1 + sum_(j<m) (X_j-Y_j) - 2^r_m/3^A_m.
```

The final term tends to zero 2-adically. Hence

```text
-nu(w) = 1+F.                                           (1)
```

Positivity of both d_j and g_j gives

```text
v_2(Y_j)=r_j+d_j < r_(j+1)=v_2(X_j)
                  < r_(j+1)+d_(j+1)=v_2(Y_(j+1)).        (2)
```

All the signed terms, ordered as −Y_0,X_0,−Y_1,X_1,…, have
distinct increasing valuations tending to infinity. Every infinite
remainder obtained by deleting finitely many terms is therefore
nonzero: its first term is the unique term of least valuation.

Write

```text
F_k = sum_(j>=k) (X_j-Y_j).
```

Then `v_2(F_k)=r_k+d_k`, and the same nonvanishing assertion holds
after deleting any subset of a finite initial segment of this tail.
Signs do not change the valuation argument.

[cut]

## 4. All bounded positive gaps in the paired dyadic family

For

```text
W_(D,g) = product_(m>=0)
          1^(D 2^m) 0^g_(2m) 1^(D 2^m) 0^g_(2m+1),
D>=1,       1<=g_j<=G<infinity,
```

the run starts satisfy

```text
r_(2m)   = 2D(2^m-1) + O(m),
r_(2m+1) = D(3*2^m-2) + O(m).
```

The constants in O(m) may depend on G. For both parities,
`r_(j+2)/r_j -> 2`. Thus h=2 and any fixed eta in (1,2)
satisfy the hypothesis eventually. The seed is transcendental for
every such gap sequence, including aperiodic ones. No functional
equation, L699 premise, or eventual periodicity of g is used.

The [[research/spine_potential/g1_tower_kill_l527/doors/digit_forcing/leads/periodic_gap_family_reach/_index|gap-family
page]] separately records its DIV*/TENDING membership argument.
That membership is not a premise of the arithmetic conclusion here.

[cut]
