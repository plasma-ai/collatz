We create the numeration system and assert two first-order  
statements. Example for $x_6$:

1. `ost ns6 [0 1 2 1 1] [1 1 1 2];`
2. There exists a factor that has exponent $4/3$.

    eval CritExp "?lsd_ns6 Ei,p
        (i>=1) & (p>=1) & (Aj (3*j<p) =>
        X6[i+j] = X6[i+j+p])";