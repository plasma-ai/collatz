[cut]

Write E(m)=W(2m)-W(m) and O(m)=W(2m+1)-W(3m+2).

[cut]

## Exact joint representation

Use row states, A_0=F, A_1=T, z(n)=alpha A_b(n). Put Z_c(m)=z(3m+c).
The initial state is

    J(1)=(alpha, alpha T, alpha FF, alpha FT).

Appending bit 0 transforms (z,Z_0,Z_1,Z_2) into

    (zF,Z_0 F,Z_0 T,Z_1 F),

and appending bit 1 transforms it into

    (zT,Z_1 T,Z_2 F,Z_2 T).

These follow directly by expanding 3(2m+x)+c. The two difference
functionals on the joint state are

    E=z(F-I)beta, O=zT beta-Z_2 beta.



[cut]
