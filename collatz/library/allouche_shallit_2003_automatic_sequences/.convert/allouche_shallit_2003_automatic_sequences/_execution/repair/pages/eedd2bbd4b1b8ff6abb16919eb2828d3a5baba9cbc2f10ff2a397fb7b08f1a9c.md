Figure 5.6: Building the Regular Paperfolding Sequence: Twelve Folds.

[[figure: Gray line drawing of the regular paperfolding curve after twelve folds.]]

Figure 5.7: 2-DFAO for the Paperfolding Sequence.

[[figure: Four-state automaton with states $A/1$, $B/1$, $C/-1$, and $D/-1$, labeled transitions 0 and 1, self-loops, and an initial arrow into $A/1$.]]

There is another interesting method to generate the regular paperfolding se-
quence, called the *Toeplitz* construction. Start with the following infinite periodic
word, of period length 4, over $\{-1, 0, +1\}$,

$$
w = +1\ 0\ -1\ 0\ +1\ 0\ -1\ 0\ \dots.
$$

Now replace all the 0's consecutively by the terms of $w$. We get

$$
w' = +1\ +1\ -1\ 0\ +1\ -1\ -1\ 0\ \dots.
$$

Continue iterating this transformation; in the limit we get the paperfolding sequence $\mathbf{R}$. For a proof, see Exercise 7.

**Example 5.1.7 (The Baum–Sweet Sequence)** This sequence $\mathbf{b} = (b_n)_{n \geq 0}$ takes the value 1 if the binary representation of $n$ contains no block of consecutive 0's of