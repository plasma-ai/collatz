---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/heuristic_model
desc: A nonrigorous entropy model with exact bank-unit accounting and no counting conclusion.
tags: []
sources: []
created: 2026-10-28T02:12:43Z
updated: 2026-10-28T02:12:43Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/heuristic_model

***

This is a heuristic for selecting finite tests, not a premise of any
bound or construction. In exact closure, integer banks automatically have
the required natural units. One cannot multiply a model for the closure
divisibility by an additional independent factor $2^{-t}$ for bank oddness.

For $\lambda=\log_2q$, average binary exponent $a$ and exponent floor $h$,
write
$$
E_h(x)=(x-h+1)H_2((x-h+1)^{-1}),
$$
where $H_2(p)=-p\log_2p-(1-p)\log_2(1-p)$ and $E_h(h)=0$.
With toll density $\rho_q=(q-1)/(2q)$, the proposed exponential rate is
$$
R(a,\mu)=E_h(a)+E_h(a/\lambda)-.01a+
\log_2\rho_q+\log_2(e\ln2(.99a-\mu))-\mu.             \tag{H}
$$
This combines composition counts, a toll-product volume and a putative
uniform closure-residue probability. The latter is not established:
different words and their repetitions have correlated divisibility events.
Neither a positive nor a negative value of (H) counts integer cycles.

For orientation, solving $R(a,\mu)=0$ and scanning
$a=\lambda h(1.005)^j<\max(20000,40h)$ gives approximate native thresholds
$23.396,23.370,23.242,22.512,11.745,-2.354$ for
$h=1,4,19,100,1000,2000$. These rounded figures describe that particular
grid and model, not a supremum or a certified constant. The script
evidence/produce_model.py recomputes them without modifying any asset.

The exact arithmetic obstruction and repair remain
[[theory/g1_tower/L8487_unrestricted_closure_toll_minima/_index|closure congruences]]
and coordinated word selection. The model cannot replace their integrality
conditions or establish the supplier.
