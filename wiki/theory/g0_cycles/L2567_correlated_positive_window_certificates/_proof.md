---
name: theory/g0_cycles/L2567_correlated_positive_window_certificates/_proof
desc: "Correlated carries give positive literal windows with E below twelve outside the excluded independent rounding box."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2567_correlated_positive_window_certificates/_proof

***

Let S and H be the extended prefix sums of w and the chosen target v, with S(j+15)=S(j)+24 and H(j+15)=H(j)+24. Define the rational matrix and positive right-hand side

    F_(j,t)=2^S(j-t),
    U_j=3^c_j * 2^H(j-c_j),
    B=F^(-1)*U,                0<=j,t<15.

The source word, two target words and carry vectors determine every coefficient exactly; their retained input is `evidence/assets/windows.json` under the research owner. Exact rational elimination verifies that F is invertible and every entry of B is strictly positive. The labels (j-c_j) modulo 15 are a permutation. The replay verifies all source-window equalities F*B=U and every crossing identity of [[theory/g0_cycles/L2542_joint_source_projection_transport/_index|L2542's literal transport theorem]]. It then applies and checks [[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|L2544's actual affine and finite-lap closure]], with every target edge and seam checked.

For the two certificates the exact maxima of the crossing correction are

    21365089328155563750355838430727505/10384593717069655257060992658440192,
    4883273315622928382843/1494186269970473680896.

Both are below 12. The carry spans are 80 and 49; no small-span assertion is needed. The target maxima are respectively 540937673/2428309 and 182087333/2428309, below the source maximum 2188171493/2428309. Their full reduced conductors remain 2428309. These are finite rational certificates, not unit-forcing integer examples.

For each certificate some actual source-window mean exceeds

    19571675527308097573489/503677990982184994989,

the all-label mean bound proved for the geometric independent rounding box in [[theory/g0_cycles/L2560_positive_window_box_obstruction/_index|L2560]]. Thus these correlations explicitly leave that box rather than contradicting its scoped obstruction. The same concrete construction that fails in that box succeeds outside it. The conditional ordinary maximum consumer is relevant only after ordinary admission; none is inferred from these rational witnesses.
