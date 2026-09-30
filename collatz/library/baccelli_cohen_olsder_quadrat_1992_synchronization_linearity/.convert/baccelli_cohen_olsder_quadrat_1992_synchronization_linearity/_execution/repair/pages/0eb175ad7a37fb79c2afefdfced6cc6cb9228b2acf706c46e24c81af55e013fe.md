arbitrarily large $n$ and $t$. Therefore, one may view $\varepsilon$ inputs as those which correspond to bringing an infinity of tokens at time $-\infty$.

■

So far, only the inequalities (5.35) have been obtained. Without further information, the behavior of the system is not completely specified and nothing more can be said. In particular, lag times of tokens of the initial marking (see Definition 2.49) have not been stipulated. For the time being, we give a mathematical answer to this lack of information by selecting a ‘canonical’ solution to the system of inequalities. Later on, a more concrete interpretation of this uniquely defined solution in terms of arrival times of tokens of the initial marking in places will be given.

From Theorem 4.75, we know that the least solution of (5.35) is given by

$$
x = A^* B u \,, \qquad y = Cx = CA^* B u \,, \qquad (5.36)
$$

and that it satisfies the equalities in (5.35). This solution corresponds to the earliest possible occurrences of all events. For the time being, let us assume that the least solution is indeed the one of interest. We will return to this issue later on. As an exer-cise, the reader may try to evaluate the expression $CA^*B$ for the considered example. This can be done either by Gaussian elimination (hint: first express $x_2$ with respect to $x_1$ and $u$, then solve a fixed-point equation in $x_1$), or, equivalently, by using the for-mulæ (4.100), or preferably (4.110), and (4.109), plus the simplification rules (5.5). Finally, one obtains

$$
y = \delta^2(\gamma\delta)^*u . \qquad (5.37)
$$

Under the assumption that the earliest possible behavior is the one which will occur, we reach the conclusion that the input-output relation of the event graph of Figure 5.1 is given by (5.37): in general $CA^*B$ will be called the *transfer function* of the system (for single-input-single-output (SISO) systems).

Note that $CA^*B$ encodes the output dater caused by the input dater $e$. One possible representation of $e$ is $\delta^0(\gamma^0 \oplus \gamma^1 \oplus \gamma^2 \oplus \cdots)$. *Due to the convention adopted earlier* regarding the initial time and the initial numbering value of events, the input $e$ may be interpreted as the action of firing the transition $u$ an infinite number of times at time 0 (or putting an infinite amount of tokens at time 0 at the inlet of this transition)[^2]. This is the analogue of an *impulse* in conventional system theory, and therefore the transfer function may be viewed as the coding of the *impulse response*.

We now return to the issue of selecting the ‘earliest possible solution’ of (5.35). This solution corresponds to the least constraining conditions. It does not only mean that transitions are fired immediately after being enabled, but also that ‘the best initial condition’ must be selected: this concerns the time at which tokens of the initial mark-ing are available; these tokens must not determine the firing epochs of transitions they contribute to enable, whatever the input $u$ is, and whatever the holding times are. For the relations (5.36) to be valid for all $u$, irrespective of the initial marking and holding times, we thus assume the following condition.

[^2]: With the convention of §2.5.2.3 regarding the numbering of events, the same sequence of events would be coded by $\delta^0(\gamma^1 \oplus \gamma^2 \oplus \cdots) = \gamma$.