(b) $L$ is regular if and only if $N_L(n) = O(1)$;  
(c) for all $n \geq 0$ we have $N_L(n) \leq A_L(n) \leq 2^{N_L(n)}$.

*Proof.* Left to the reader as Exercise 4. ■

It is indeed possible for $N_L$ to be exponentially smaller than $A_L$, as the following example shows:

**Example 15.2.2** Let $PAL = \{x \in \{0, 1\}^* : x = x^R\}$, the language of palindromes over $\{0, 1\}$, and let $UNPAL = \overline{PAL}$, the language of nonpalindromes. Then $A_{PAL}(n) = \Omega(2^{n/2})$, as it is easy to see that all strings of length $\lfloor n/2 \rfloor$ form a pairwise $n$-dissimilar set. Hence $A_{UNPAL}(n) = \Omega(2^{n/2})$ by Theorem 15.1.4. However, we can prove $N_{UNPAL}(n) = \Theta(n)$. The lower bound comes from Theorem 15.2.1 (c). For the upper bound, we can create a DFA with $O(n)$ states that accepts an $n$th-order approximation to $UNPAL$, as follows: we use a “counter” in the range $[0, n/2]$ to guess a position of a symbol in the first half of the string that is different from the corresponding symbol in the second half. Once a position is guessed, the input symbols are processed until we guess and verify that a mismatch has actually occurred. The construction for $n = 9$ is given in Figure 15.2.

Figure 15.2: Plan for NFA Accepting $n$th-Order Approximation to $UNPAL$.

[[figure: An NFA diagram for $n=9$ with start state 0, two central counter branches labeled 1 through 4, mismatch-check transitions, epsilon transitions, self-loops labeled 0,1, and accepting states on both sides.]]