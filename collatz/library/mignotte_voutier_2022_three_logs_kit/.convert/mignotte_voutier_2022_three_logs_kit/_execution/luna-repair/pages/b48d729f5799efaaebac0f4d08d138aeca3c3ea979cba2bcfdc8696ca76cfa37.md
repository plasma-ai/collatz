(2.8) would then become $KL$, rather than $KL/2$. This would improve the bounds obtained by a factor of roughly 5.

(3) Improving the zero estimate in Proposition 3.11. Conjecturally, the constants on the right-hand sides of (3.17)–(3.19) should all be 1. The most important of these inequalities for our work is (3.19). Replacing $3K^2L$ by $K^2L$ would lead to a further reduction by a factor of roughly 2 in the bounds obtained.

**1.6. Structure of this article.** In Section 2, we first provide some conventions and notations that will be used throughout this paper and then present our main result for linear forms in three logs in Theorem 2.1. Section 3 contains the lemmas required to prove it, along with Matveev’s result which we use in step (2). Section 4 contains the proof of Theorem 2.1.

Section 5 provides information on the choice of the parameters in Theorem 2.1. This simplifies the use of Theorem 2.1, reducing the selection of the required parameters to the choice of four parameters. The best choice of these four parameters can be found by a quick and easy brute force search.

To demonstrate both the usage of our kit and its benefits, we provide two examples in Section 6, revisiting the linear forms in [9] and [10]. We obtain significant improvements in both examples. The second example also corrects the use of the kit in [10].

Lastly, we include a zero estimate due to Michel Laurent in Appendix A. This is the unpublished zero estimate [18] used in [10], as well as in an earlier version of this paper. In fact, Laurent’s result was responsible for the original kit, as it allowed improvements over [4]. It is also applicable more generally than our situation here, so it will be of interest to other researchers of diophantine and transcendence problems.

**1.7. Acknowledgements.** Foremost, our thanks go to Michel Waldschmidt. He first proposed investigating linear forms in three logarithms to the second author nearly 30 years ago. Since then, he has been very supportive and encouraging to both authors in many ways. Similarly, Michel Laurent has been very generous to this project and to both authors over the years. Damien Roy and Patrice Philippon thoughtfully answered our many questions about zero estimates. Mike Bennett and Yann Bugeaud also deserve our thanks as they were instrumental in bringing both authors together to complete this work. Lastly, we thank the referee for their very careful reading of our paper and their helpful comments.

## 2. RESULTS

**2.1. Conventions.** We start by presenting the type of linear forms in three logarithms that we shall study. We consider three distinct non-zero algebraic numbers $\alpha_1$, $\alpha_2$ and $\alpha_3$, positive rational integers $b_1$, $b_2$, $b_3$ with $\gcd(b_1,b_2,b_3)=1$, and the linear form

$$\Lambda = b_1 \log \alpha_1 + b_2 \log \alpha_2 - b_3 \log \alpha_3 \neq 0. \tag{2.1}$$

We restrict our study to the following two cases:

- the real case: $\alpha_1$, $\alpha_2$ and $\alpha_3$ are real numbers greater than 1, and the logarithms of the $\alpha_i$’s are all real and positive. Furthermore, we assume that $\alpha_1$, $\alpha_2$ and $\alpha_3$ are multiplicatively independent over $\mathbb{Q}$. Of course, then the $\log\alpha_j$’s are $\mathbb{Q}$-linearly independent. For many applications, this last assumption holds, so in practice this should cause little restriction.

- the imaginary case: $\alpha_1$, $\alpha_2$ and $\alpha_3$ are complex numbers $\neq 1$ of modulus one, and the logarithms of the $\alpha_i$ are arbitrary determinations of the logarithm (then any of these determinations is purely imaginary). Similar to the previous case, here we will assume that at least two of these $\alpha$’s are multiplicatively independent over $\mathbb{Q}$ and the third one,