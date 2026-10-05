we have the first statement of the claim,

$$
\begin{aligned}
\tau(\varphi^{n+1}(0)) &= \tau(\varphi^n(001)) \\
&= g(f^{2n+1}(05))^2g(f^{2n-2}(0))g(f^{2n+1}(5)) \\
&= g(f^{2n}(0127))^2g(f^{2n-2}(0))g(f^{2n}(27)) \\
&= g(f^{2n-1}(012345))^2g(f^{2n-2}(0))g(f^{2n-1}(345)) \\
&= g(f^{2n-2}(0123456327))g(f^{2n-2}(0123456327))g(f^{2n-2}(0))g(f^{2n-2}(56327)) \\
&= g(f^{2n-2}(0123456327))g(f^{2n-2}(8563459a27))g(f^{2n-2}(8))g(f^{2n-2}(56327)).
\end{aligned}
$$

Using Lemmas 4.8 and 4.9, we get

$$
\begin{aligned}
\tau(\varphi^{n+1}(0)) &= g(f^{2n-2}(0123456327856))g(f^{2n-2}(3459a27856327)) \\
&= g(f^{2n-1}(01234563))g(f^{2n-1}(27856345)) \\
&= g(f^{2n}(01234))g(f^{2n}(56327)) \\
&= g(f^{2n+1}(012))g(f^{2n+1}(345)) \\
&= g(f^{2n+2}(01))g(f^{2n+2}(27)) \\
&= g(f^{2n+3}(0))g(f^{2n+3}(5)).
\end{aligned}
$$

For the inductive step on the second statement of the claim, we have

$$
\begin{aligned}
\tau(\varphi^{n+1}(1)) &= \tau(\varphi^n(01)) \\
&= g(f^{2n+1}(0))g(f^{2n+1}(5))g(f^{2n-2}(0))g(f^{2n+1}(5)) \\
&= g(f^{2n}(0))g(f^{2n}(1))g(f^{2n+1}(5))g(f^{2n-2}(0))g(f^{2n+1}(5)) \\
&= g(f^{2n}(0))g(f^{2n-2}(34))g(f^{2n-2}(56327))g(f^{2n-2}(0))g(f^{2n-2}(56327)) \\
&= g(f^{2n}(0))g(f^{2n-2}(3456327056327)).
\end{aligned}
$$

Using Lemmas 4.8 and 4.9, we get

$$
\begin{aligned}
\tau(\varphi^{n+1}(1)) &= g(f^{2n}(0))g(f^{2n-2}(3459a27856327)) \\
&= g(f^{2n}(0))g(f^{2n-1}(27856345)) \\
&= g(f^{2n}(0))g(f^{2n}(56327)) \\
&= g(f^{2n}(0))g(f^{2n+1}(345)) \\
&= g(f^{2n}(0))g(f^{2n+2}(27)) \\
&= g(f^{2n}(0))g(f^{2n+3}(5)).
\end{aligned}
$$

Now we let $n \to \infty$ in Equation (4.14) to get $\tau(\varphi^\omega(0)) = g(f^\omega(0))$. $\square$