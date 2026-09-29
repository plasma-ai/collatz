**Figure 4.3:** Scaled trajectories of $n_k$ maximizing $\gamma(n)$ for record values from Table 1 (thin for $1 \leq k \leq 10$; regular for $11 \leq k \leq 15$; thick for $16 \leq k \leq 19$), plotted against the predicted trajectory.

[[figure: colored scaled trajectories plotted against a dashed black predicted trajectory]]

**Conjecture 4.1** ($3x+1$ Scaled Stopping Constant Conjecture) The $3x+1$ scaled stopping constant $\gamma$ is finite and is given by

$$
\gamma=\gamma_{RRW}\approx 41.677647. \tag{4.8}
$$

The large deviations model does more than predict an extremal value, it also predicts that the numbers that approach the extremal value must have a trajectory of iterates whose graph have a specified shape, which is a linear function when properly scaled. In Figure 4.3 we graph the set of scaled points

$$
\left\{\left(\frac{k}{\log n},\frac{\log T^{(k)}(n)}{\log n}\right): 0\leq k\leq \sigma_\infty(n)\right\}.
$$

The predicted large deviations extremal trajectory in this scaling has graph a straight line connecting the points $(0,1)$ and $(\gamma_{RRW},0)$. Figure 4.3 shows the scaled trajectories with starting seeds $n_k$ taken from Table 1, i.e. those with record values for $\gamma_\infty(n)$. Compare to Lagarias and Weiss [23, Figure 3].

### 4.3. $3x+1$ RRW Model Prediction: Maximum Excursion Constant

For the $3x+1$ RRW Stochastic Model, an appropriate statistic for a single trial that corresponds to the maximum excursion value is

$$
t(n;\omega):=\sup(e^{Z_{k,n}}: k\geq 0).
$$

The $3x+1$ RRW model behavior for extremal behavior of maximum excursions $t(n;\omega)$ is given in the following result [23, Theorem 2.3].