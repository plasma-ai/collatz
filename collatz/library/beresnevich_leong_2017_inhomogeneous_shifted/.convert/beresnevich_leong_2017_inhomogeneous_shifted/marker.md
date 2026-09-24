# Sums of reciprocals and the three distance theorem

Victor Beresnevich<sup>∗</sup> Nicol Leong

#### Abstract

In this paper we investigate the sums of reciprocals to an arithmetic progression taken modulo one, that is sums of {nα − γ} −1 , where α and γ are real parameters and { · } is the fractional part of a real number. Bounds for these sums have been studied for a long while in connection with various applications. In this paper we develop an alternative technique for obtaining upper bounds for the sums and obtain new efficient and fully explicit results. The technique uses the so-called three distance theorem.

# 1 Introduction

Throughout, given an x ∈ R, we write [x] for its integer part, {x} = x − [x] for its fractional part and kxk for the distance of x from the nearest integer. Throughout α, γ ∈ R and α is irrational. The key object of interest of this paper is the following sum

<span id="page-0-0"></span>
$$T_N(\alpha, \gamma) := \sum_{\substack{0 \le n \le N \\ n \ne n'}} \frac{1}{\{n\alpha - \gamma\}}$$
 (1)

where N ∈ N and 0 ≤ n ′ ≤ N is an integer such that

<span id="page-0-1"></span>
$$\{n'\alpha - \gamma\} = \min_{0 \le n \le N} \{n\alpha - \gamma\}.$$
 (2)

Note that n ′ depends on α, γ and N and, since α is irrational, n ′ is unique. One obvious reason for imposing the condition n 6= n ′ in [\(1\)](#page-0-0) is to avoid a vanishing denominator. However, even if {n ′α− γ} does not vanish the term {n ′α− γ} −1 cannot be bounded by a function of N and α. This is because, for any given N and α, the parameter γ can be arbitrarily close to one of the points {nα} with 0 ≤ n ≤ N. Also in this paper, we shall consider the sums with {nα − γ} replaced by knα − γk and the more general expression n <sup>a</sup>{nα − γ} <sup>b</sup> – see the last section.

<sup>∗</sup> Supported by EPSRC grant EP/J018260/1

There are various applications of bounds on T<sup>N</sup> (α, γ), e.g. for counting lattice points in polygons, in the theory of uniform distribution, metric theory of Diophantine approximation and so on. The above sums have therefore been studied in depth for a long while and also recently, see, for example, [\[2\]](#page-13-0), [\[3\]](#page-13-1), [\[4\]](#page-13-2), [\[5\]](#page-13-3), [\[9\]](#page-13-4), [\[11\]](#page-13-5), [\[12\]](#page-13-6), [\[13\]](#page-13-7), [\[15,](#page-13-8) pp. 108-110], [\[16\]](#page-13-9), [\[17\]](#page-13-10), [\[19\]](#page-14-0), [\[24\]](#page-14-1), [\[26\]](#page-14-2), [\[32\]](#page-14-3), [\[33\]](#page-14-4).

The purpose of this paper is to introduce yet another technique for studying the above sums and obtain new results as well as recover known bounds in a more precise form. A detailed overview of previously obtained bounds for the sums of reciprocals can be found in the recent paper [\[5\]](#page-13-3). The technique we propose makes use of the so-called Three Distance Theorem, see §[2.](#page-2-0) This theorem relies on the theory of continued fractions. The facts from the theory of continued fractions we use in this paper can be found in any textbook on the topic, for example, [\[14\]](#page-13-11), [\[18\]](#page-13-12) or [\[23\]](#page-14-5).

From now on, unless otherwise stated, [a0; a1, a2, . . . ] will denote the simple continued fraction expansion of a fixed real irrational number α, where the a<sup>k</sup> are partial quotients. Thus, a<sup>0</sup> ∈ Z, a1, a2, · · · ∈ N are the unique integers such that

$$\alpha = a_0 + \frac{1}{a_1 + \frac{1}{a_2 + \dots}}.$$

Further, pk/q<sup>k</sup> = [a0; a1, a2, . . . , ak] will denote the kth convergent to α. Recall that the numbers p<sup>k</sup> and q<sup>k</sup> are coprime integers that satisfy the following recurrence relations:

<span id="page-1-1"></span>
$$q_{k+1} = a_{k+1}q_k + q_{k-1}, p_{k+1} = a_{k+1}p_k + p_{k-1} (k \ge 0)$$
 (3)

with p<sup>0</sup> = a0, p−<sup>1</sup> = 1, q<sup>0</sup> = 1, q−<sup>1</sup> = 0, and

<span id="page-1-2"></span>
$$q_{k+1}p_k - q_k p_{k+1} = (-1)^{k+1} \quad (k \ge -1). \tag{4}$$

Our key result concerting T<sup>N</sup> (α, γ) is the following.

<span id="page-1-0"></span>Theorem 1. Let N ∈ N, α ∈ R\Q, pk/q<sup>k</sup> denote the convergents to α and K = K(N, α) be the largest integer satisfying q<sup>K</sup> ≤ N. Further, let γ ∈ R and n ′ ∈ [0, N] be an integer given by [\(2\)](#page-0-1). Then

<span id="page-1-3"></span>
$$T_N(\alpha, \gamma) < 4N\left(\log q_K + 1\right) + 2q_{K+1}\left(\log\left(\frac{N}{q_K}\right) + 1\right)$$
 (5)

and furthermore

<span id="page-1-4"></span>
$$\sum_{\substack{0 \le n \le N \\ n \not\equiv n' \pmod{q_K}}} \frac{1}{\{n\alpha - \gamma\}} < 4N \left(\log q_K + 1\right). \tag{6}$$

Remark 1. The sequence  $(q_k)_{k\geq 1}$  of the denominators of the convergents to  $\alpha$  is the unique largest increasing sequence of positive integers such that  $||q_1\alpha|| > ||q_2\alpha|| > ||q_3\alpha|| > \dots$  Since for any positive integer q we have that  $||q(-\alpha)|| = ||q\alpha||$ , we have that  $q_k(-\alpha) = q_k(\alpha)$  for all  $\alpha$ . Therefore Theorem 1 is applicable to  $-\alpha$ , resulting in the same bounds. Further for any real number x note that  $||x|| = \min(\{x\}, \{-x\})$  and furthermore that  $\frac{1}{2} \leq \max(\{x\}, \{-x\}) \leq 1$ . Hence

<span id="page-2-1"></span>
$$1 < \frac{1}{\{x\}} + \frac{1}{\{-x\}} - \frac{1}{\|x\|} \le 2. \tag{7}$$

We shall use the above observations to prove the following

<span id="page-2-4"></span>**Corollary 1.** Let N,  $\alpha$ ,  $p_k/q_k$  and K be the same as in Theorem 1. Further, let  $\gamma \in \mathbb{R}$  and  $n^* \in [0, N]$  be an integer such that

$$||n^*\alpha - \gamma|| = \min_{0 \le n \le N} ||n\alpha - \gamma||.$$

Then

$$\sum_{\substack{0 \le n \le N \\ n \ne n^*}} \frac{1}{\|n\alpha - \gamma\|} \le 8N(\log q_K + 1) + 4q_{K+1} \left(\log \left(\frac{N}{q_K}\right) + 2\right). \tag{8}$$

*Proof.* Let n' be the same as in Theorem 1 and similarly let n'' be the unique integer in [0, N] such that  $\{n''(-\alpha) + \gamma\} = \min_{0 \le n \le N} \{n(-\alpha) + \gamma\}$ . Then, by Theorem 1 and inequalities (7), we have that

$$\sum_{\substack{0 \le n \le N \\ n \ne n', n''}} \frac{1}{\|n\alpha - \gamma\|} \le \sum_{\substack{0 \le n \le N \\ n \ne n'}} \frac{1}{\{n\alpha - \gamma\}} + \sum_{\substack{0 \le n \le N \\ n \ne n''}} \frac{1}{\{-(n\alpha - \gamma)\}}$$

$$\le 8N \left(\log q_K + 1\right) + 4q_{K+1} \left(\log \left(\frac{N}{q_K}\right) + 1\right) . \tag{9}$$

Note that  $n^*$  is either n' or n''. If  $n' \neq n''$  then we also have that  $||n'\alpha - n''\alpha|| \ge ||q_K\alpha||$  since  $q_K$  is the largest best approximation  $\le N$  and  $1 \le |n' - n''| \le N$ . Therefore, the  $\max\{||n'\alpha - \gamma||, ||n''\alpha - \gamma||\} \ge \frac{1}{2}||q_K\alpha|| \ge 1/(4q_{K+1})$ . Hence

$$\min\left\{\frac{1}{\|n'\alpha - \gamma\|}, \frac{1}{\|n''\alpha - \gamma\|}\right\} \le 4q_{K+1}$$

<span id="page-2-0"></span>and combining this with (9) completes the proof.

## 2 The Three Distance Theorem

The main question we discuss in this section is the following: given an  $N \in \mathbb{N}$  and  $\alpha \in \mathbb{R}$ , what can we say about the distribution of the points

<span id="page-2-3"></span>
$$\{\alpha\}, \{2\alpha\}, \dots, \{N\alpha\} \tag{10}$$

<span id="page-2-2"></span>

in the unit interval [0, 1)? Equivalently this question can be posed using circle rotations on identifying [0, 1) with the unit circle in the usual way via the map α 7→ e <sup>2</sup>πiα. The following statement conjectured by Hugo Steinhaus is widely known as the three distance theorem or three gaps theorem.

Theorem 2 (The Three Distance Theorem). For any α ∈ R\Q and any integer N ≥ 1 the points [\(10\)](#page-2-3) partition [0, 1] into N + 1 intervals which lengths take at most 3 different values δA, δ<sup>B</sup> and δ<sup>C</sup> with δ<sup>C</sup> = δ<sup>A</sup> + δB.

There are various generalisations of the above fact and several independent proofs, in particular in [\[10,](#page-13-13) [20,](#page-14-6) [21,](#page-14-7) [27,](#page-14-8) [28,](#page-14-9) [29,](#page-14-10) [30,](#page-14-11) [31\]](#page-14-12). Remarkably, the length of the gaps as well as the number of gaps of every length can be exactly specified using the continued fraction expansion of α. Within this paper we will use an even more refined statement which in addition specifies the order in which the intervals of each length appear. The theorem will require the theory of continued fractions. Some basic notation and facts of this theory have already been recalled in the introduction above. In addition, for k ≥ 0, we define the following quantities, which measure how the kth convergent approximates α:

<span id="page-3-5"></span><span id="page-3-0"></span>
$$D_k = q_k \alpha - p_k. \tag{11}$$

By [\(3\)](#page-1-1) and the definition of Dk, we clearly have that

$$a_{k+1}D_k = D_{k+1} - D_{k-1} (k \ge 1).$$
 (12)

The following well known statement, that can be found in [\[18\]](#page-13-12), reveals the approximation properties of the convergents to α:

Lemma 1. The sequence of even convergents p2k/q2<sup>k</sup> is strictly increasing, the sequence of odd convergents p2k+1/q2k+1 is strictly decreasing. Both converge to α and furthermore we have that

$$\frac{1}{2q_{k+1}} < \frac{1}{q_{k+1} + q_k} < |D_k| < \frac{1}{q_{k+1}}.$$
 (13)

Since q<sup>k</sup> ≥ 2 for k ≥ 2, we have from the above lemma that D<sup>k</sup> = (−1)kkqkαk for all k ≥ 1. Also we have that D<sup>k</sup> alternates the sign, that is

<span id="page-3-3"></span><span id="page-3-1"></span>
$$D_k D_{k+1} < 0 (k \ge 0). (14)$$

In particular, in view of [\(12\)](#page-3-0) and [\(14\)](#page-3-1) we have that

$$a_{k+1}|D_k| + |D_{k+1}| = |D_{k-1}| (k \ge 1).$$
 (15)

We are now ready to state the full version of the three distance theorem that we will use in this paper.

<span id="page-3-2"></span>Theorem 3. Let α ∈ R \Q, [a0; a1, a2, . . . ] be the continued fraction expansion of α, pk/q<sup>k</sup> be the convergents to α and D<sup>k</sup> = qkα − pk. Then for any N ∈ N there exists a unique integer k ≥ 0 such that

<span id="page-3-4"></span>
$$q_k + q_{k-1} \le N < q_{k+1} + q_k \tag{16}$$

and unique integers r and s satisfying

<span id="page-4-1"></span>
$$N = rq_k + q_{k-1} + s,$$
  $1 \le r \le a_{k+1},$   $0 \le s \le q_k - 1,$  (17)

such that the points  $\{\alpha\}, \{2\alpha\}, \dots, \{N\alpha\}$  split [0,1] into N+1 intervals, namely

<span id="page-4-0"></span>
$$J_0 := [0, \{n_1\alpha\}], \quad J_1 := [\{n_1\alpha\}, \{n_2\alpha\}], \dots, \quad J_N := [\{n_N\alpha\}, 1], \quad (18)$$

of which

$$N_A := N + 1 - q_k \quad \text{are of length } \delta_A := |D_k|, \tag{19}$$

$$N_B := s + 1 \qquad are \ of \ length \ \delta_B := |D_{k+1}| + (a_{k+1} - r)|D_k|, \qquad (20)$$
  
$$N_C := q_k - s - 1 \qquad are \ of \ length \ \delta_C := \delta_A + \delta_B. \qquad (21)$$

$$N_C := q_k - s - 1$$
 are of length  $\delta_C := \delta_A + \delta_B$ . (21)

Furthermore, the unique permutation  $(n_1, \ldots, n_N)$  of  $(1, \ldots, N)$  such that

<span id="page-4-8"></span>
$$0 < \{n_1 \alpha\} < \{n_2 \alpha\} < \dots < \{n_{N-1} \alpha\} < \{n_N \alpha\} < 1$$
 (22)

can be found by setting  $n_0 := 0$  and then defining

<span id="page-4-5"></span><span id="page-4-4"></span><span id="page-4-3"></span><span id="page-4-2"></span>
$$n_{i+1} := n_i + \Delta_i \quad \text{for } i = 0, \dots, N-1,$$
 (23)

where

$$\Delta_{i} := \begin{cases} (-1)^{k} q_{k} & \text{if } n_{i} \in A, \\ (-1)^{k-1} (q_{k-1} + rq_{k}) & \text{if } n_{i} \in B, \\ (-1)^{k-1} (q_{k-1} + (r-1)q_{k}) & \text{if } n_{i} \in C \end{cases}$$
(24)

and

$$A := \left\{ n \in \mathbb{Z} \cap [0, N] : 0 \le n + (-1)^k q_k \le N \right\},$$

$$B := \left\{ n \in \mathbb{Z} \cap [0, N] : 0 \le n + (-1)^{k-1} (q_{k-1} + rq_k) \le N \right\},$$

$$C := \left\{ n \in \mathbb{Z} \cap [0, N] : n \notin (A \cup B) \right\}$$
(25)

are disjoint subsets of integers; the length of the intervals (18) is given by

<span id="page-4-9"></span><span id="page-4-7"></span><span id="page-4-6"></span>
$$|J_i| = \begin{cases} \delta_A & \text{if } n_i \in A, \\ \delta_B & \text{if } n_i \in B, \\ \delta_C & \text{if } n_i \in C. \end{cases}$$
 (26)

Remark 2. Strictly speaking Theorem 3 is not new and can be assembled from published results. The closest versions can be found in [1]. However, given that Theorem 3 underpins our approach, in §2.1 we present a complete yet short proof of the result, which also makes this paper self-contained.

Remark 3. Throughout this paper the length of the interval  $J_i$  will be referred to as the ith gap. It is clear from (13) that  $|D_{k+1}| < |D_k|$ . Hence,  $\delta_B < \delta_A$  if and only if  $r = a_{k+1}$ , and if  $r \neq a_{k+1}$ ,  $\delta_A$  will be the smallest (of  $\delta_A$ ,  $\delta_B$  and  $\delta_C$ ) gap.

Remark 4. As  $\alpha$  is irrational,  $\delta_A$ ,  $\delta_B$  and  $\delta_C$  are distinct. In fact, while the two gaps  $\delta_A$  and  $\delta_B$  always appear,  $\delta_C$ -gaps exist if and only if  $s < q_k - 1$ . There are infinitely many integers N for which there are only two gaps. The structure and the transformation rules for partitioning intervals are studied in details in [21]. Other in-depth studies involving the two-gaps case can be found in [6, 7, 8, 22, 25].

## <span id="page-5-0"></span>2.1 Proof of Theorem [3](#page-3-2)

Observe that (q<sup>k</sup> +qk−1)k≥<sup>0</sup> is a strictly increasing sequence of integers starting from q<sup>0</sup> + q−<sup>1</sup> = 1, whence the existence of k satisfying [\(16\)](#page-3-4) readily follows. Next, observe that q<sup>k</sup> ≤ N −qk−<sup>1</sup> < qk+1 +q<sup>k</sup> −qk−<sup>1</sup> = (ak+1 + 1)qk. Therefore, by division with remainder, r and s satisfying [\(17\)](#page-4-1) exist and are unique.

Now we verify that A ∩ B = ∅. Indeed, if there existed n ∈ A ∩ B, then for even k we would have that

$$rq_k + q_{k-1} \overset{n \in B}{\leq} n \overset{n \in A}{\leq} N - q_k = rq_k + q_{k-1} + s - q_k \overset{s < q_k}{<} rq_k + q_{k-1} ,$$

while for odd k we would have that

$$q_k \stackrel{n \in A}{\leq} n \stackrel{n \in B}{\leq} N - (rq_k + q_{k-1}) = s < q_k.$$

In both instances we would get a contradiction. In addition, note that C is disjoint from A and from B simply by its definition.

Now we show that

<span id="page-5-1"></span>
$$0 \le n_i \le N$$
 for all  $0 \le i \le N$ . (27)

We use induction on i. Clearly, n<sup>0</sup> = 0 satisfies the inequalities. Now assuming that i < N and 0 ≤ n<sup>i</sup> ≤ N we shall verify that 0 ≤ ni+1 ≤ N. Indeed, if n<sup>i</sup> ∈ A ∪ B this claim follows immediately from the definitions of A and B and [\(23\)](#page-4-2). Thus we only need to consider n<sup>i</sup> ∈ C. First assume that k is even. Then, since n<sup>i</sup> 6∈ A, we have that n<sup>i</sup> > N − q<sup>k</sup> and therefore

$$n_{i+1} \stackrel{(23)}{=} n_i - \left( q_{k-1} + (r-1)q_k \right) \ge N - q_k - \left( q_{k-1} + (r-1)q_k \right)$$

$$\stackrel{(17)}{=} rq_k + q_{k-1} + s - q_k - \left( q_{k-1} + (r-1)q_k \right) = s \ge 0$$

while clearly ni+1 < n<sup>i</sup> ≤ N as required. Now assume that k is odd. Then, since n<sup>i</sup> 6∈ A, we have that n<sup>i</sup> < q<sup>k</sup> and therefore

$$n_{i+1} \stackrel{(23)}{=} n_i + (q_{k-1} + (r-1)q_k) < q_k + (q_{k-1} + (r-1)q_k) \stackrel{(17)}{=} N - s \le N$$

while clearly 0 ≤ n<sup>i</sup> < ni+1. This completes the proof of [\(27\)](#page-5-1). The disjointness of A, B and C together with [\(27\)](#page-5-1) imply that n<sup>i</sup> given by [\(23\)](#page-4-2) is well defined.

<span id="page-5-3"></span>Next, by [\(19\)](#page-4-3), [\(20\)](#page-4-4), [\(21\)](#page-4-5) and [\(25\)](#page-4-6), we have that

$$N_A = \#A, \quad N_B = \#B, \quad N_C = \#C \quad \text{and} \quad N_A + N_B + N_C = N + 1.$$
 (28)  
Furthermore,

<span id="page-5-2"></span>
$$N_{A}\delta_{A} + N_{B}\delta_{B} + N_{C}\delta_{C} = (N - s)\delta_{A} + q_{k}\delta_{B}$$

$$= (rq_{k} + q_{k-1})|D_{k}| + q_{k}(|D_{k+1}| + (a_{k+1} - r)|D_{k}|)$$

$$= (a_{k+1}q_{k} + q_{k-1})|D_{k}| + q_{k}|D_{k+1}| \stackrel{(3)}{=} q_{k+1}|D_{k}| + q_{k}|D_{k+1}|$$

$$\stackrel{(14)}{=} |q_{k+1}D_{k} - q_{k}D_{k+1}| \stackrel{(11)}{=} |-q_{k+1}p_{k} + q_{k}p_{k+1}| \stackrel{(4)}{=} 1. \quad (29)$$

In particular, it means that  $\delta_A$ ,  $\delta_B$  and  $\delta_C$  are all strictly less than 1, except when N=1 in which case  $N_C=0$  and  $\delta_C=1$ .

Next we will show that for  $0 \le i < N$ 

<span id="page-6-0"></span>
$$\{(n_{i+1} - n_i)\alpha\} = \begin{cases} \delta_A & \text{if } n_i \in A, \\ \delta_B & \text{if } n_i \in B, \\ \delta_C & \text{if } n_i \in C. \end{cases}$$
(30)

We shall use (23) and (24). In the case  $n_i \in A$  we have that

$$\{(n_{i+1} - n_i)\alpha\} = \{(-1)^k q_k \alpha\} = \{(-1)^k (q_k \alpha - p_k)\} = \{|D_k|\} = \{\delta_A\} = \delta_A,$$

since  $0 < \delta_A < 1$ . In the case  $n_i \in B$  we have that

$$\{(n_{i+1} - n_i)\alpha\} = \{(-1)^{k-1} (q_{k-1} + rq_k)\alpha\} \stackrel{(3)}{=} \{(-1)^{k-1} (q_{k+1} - (a_{k+1} - r)q_k)\alpha\}$$

$$= \{(-1)^{k-1} (q_{k+1}\alpha - p_{k+1} - (a_{k+1} - r)(q_k\alpha - p_k))\}$$

$$= \{|D_{k+1}| + (a_{k+1} - r)|D_k|\} = \{\delta_B\} = \delta_B,$$

since  $0 < \delta_B < 1$ . Finally, in the case  $n_i \in C$  we have that

$$\{(n_{i+1} - n_i)\alpha\} = \{(-1)^{k-1} (q_{k-1} + (r-1)q_k)\alpha\}$$

$$\stackrel{(3)}{=} \{(-1)^{k-1} (q_{k+1} - (a_{k+1} + 1 - r)q_k)\alpha\}$$

$$= \{(-1)^{k-1} (q_{k+1}\alpha - p_{k+1} - (a_{k+1} + 1 - r)(q_k\alpha - p_k))\}$$

$$= \{|D_{k+1}| + (a_{k+1} + 1 - r)|D_k|\} = \{\delta_C\} = \delta_C,$$

since in this case  $N_C \neq 0$  and so  $0 < \delta_C < 1$ .

Now, we prove (22). First of all note that  $0 < \{n_1\alpha\}$  since  $\alpha$  is irrational. The proof continues by induction. Suppose that  $1 \le i < N$  and that  $0 < \{n_1\alpha\} < \cdots < \{n_i\alpha\}$ . This means that  $n_0, n_1, \ldots, n_i$  are all different. Therefore, by (30) and the disjointness of A, B and C, we get that

$$\sum_{j=0}^{i} \{ (n_{j+1} - n_j)\alpha \} < N_A \delta_A + N_B \delta_B + N_C \delta_C \stackrel{(29)}{=} 1.$$
 (31)

Therefore,

$$\sum_{j=0}^{i} \{(n_{j+1} - n_j)\alpha\} = \{\sum_{j=0}^{i} (n_{j+1} - n_j)\alpha\} = \{(n_{i+1} - n_0)\alpha\} = \{n_{i+1}\alpha\}.$$

Similarly,  $\sum_{j=0}^{i-1} \{(n_{j+1} - n_j)\alpha\} = \{n_i\alpha\}$  and thus

<span id="page-6-1"></span>
$$\{n_{i+1}\alpha\} = \{(n_{i+1} - n_i)\alpha\} + \{n_i\alpha\} > \{n_i\alpha\}.$$
 (32)

This completes the proof of (22). Furthermore, since  $n_0 = 0$ , by (22) and (27), we have that  $(n_1, \ldots, n_N)$  is the required permutation of  $(1, \ldots, N)$ .

Finally, (30) and (32) verify (26) for  $0 \le i \le N-1$ , while the facts that  $n_0, \ldots, n_N$  are all different and lie in the disjoint sets A, B and C put together with (29) implies (26) for i = N. In turn, (19), (20) and (21) are a consequence of (26) and (28), namely that  $N_A = \#A$ ,  $N_B = \#B$ ,  $N_C = \#C$ . The proof of Theorem 3 is thus complete.

<span id="page-7-0"></span>Remark 5. Since  $0 \le n_N \le N$ , one can formally define  $n_{N+1}$  using (23) and (24). This number is easy to compute since amongst  $\Delta_0, \ldots, \Delta_N$  there are clearly  $N_A$  values of  $(-1)^k q_k$ ,  $N_B$  values of  $(-1)^{k-1} (q_{k-1} + rq_k)$  and  $N_C$  values of  $(-1)^{k-1} (q_{k-1} + (r-1)q_k)$ . Hence,  $n_{N+1}$  is exactly

$$(-1)^k q_k N_A + (-1)^{k-1} (q_{k-1} + rq_k) N_B + (-1)^{k-1} (q_{k-1} + (r-1)q_k) N_C.$$

Substituting the values for  $N_A$ ,  $N_B$  and  $N_C$  into the above expression and also taking into account that  $N = rq_k + q_{k-1} + s$  one readily verifies that

$$n_{N+1} = 0$$
.

This means that the sequence  $n_i$  can be continued for i beyond N and that it will always be well defined and cyclic. Furthermore it will satisfy the property that

$$n_i = n_j \iff i \equiv j \pmod{N+1}$$
.

## <span id="page-7-4"></span>3 Proof of Theorem 1

#### 3.1 Semi-homogeneous case

We begin by establishing Theorem 1 in the case  $\{n'\alpha - \gamma\} = 0$ . Without loss of generality we may assume that  $\gamma = n'\alpha$ . In what follows we will use the following basic estimate

<span id="page-7-2"></span>
$$\sum_{t=1}^{T} \frac{1}{t} \le 1 + \int_{1}^{T} \frac{dt}{t} = \log T + 1. \tag{33}$$

Let  $(n_i)_{i\geq 0}$  be the sequence defined by (23) and (24) extended to all i as described in Remark 5. Then, there exists a unique integer  $\ell \in [0, N]$  such that  $n_{\ell} = n'$ . By Theorem 3 and Remark 5,  $(n_{\ell}, \ldots, n_{\ell+N})$  is the permutation of integers  $(0, \ldots, N)$  such that

<span id="page-7-3"></span>
$$0 = \{(n_{\ell} - n')\alpha\} < \{(n_{\ell+1} - n')\alpha\} < \dots < \{(n_{\ell+N} - n')\alpha\} < 1.$$
 (34)

Hence

<span id="page-7-1"></span>
$$\sum_{\substack{0 \le n \le N \\ n \ne n'}} \frac{1}{\{(n-n')\alpha\}} = \sum_{j=1}^{N} \frac{1}{\{(n_{\ell+j} - n')\alpha\}},$$
 (35)

where the sum on the right of (35) is of decreasing terms. We shall be considering two cases depending on the relative size of  $\delta_A$  and  $\delta_B$ .

Case (i):  $\delta_A < \delta_B$ . Note that this means that  $r \neq a_{k+1}$  and that K = k, where k is as in Theorem 3 and K is as in Theorem 1. Given an index j with  $\ell \leq j \leq \ell + N$ , let  $h_j$  denote the largest integer such that  $0 \leq h_j \leq \max\{0, \ell + N - j\}$  and

$$\{(n_{j+i} - n')\alpha\} - \{(n_{j+i-1} - n')\alpha\} = \delta_A \text{ for all } i \text{ with } 1 \le i \le h_j.$$
 (36)

By (23) and (24), we have that  $\{(n_{j+i}-n')\alpha\} - \{(n_{j+i-1}-n')\alpha\} = \delta_A$  if and only if  $n_{j+i}-n_{j+i-1}=(-1)^kq_k$ . Hence  $n_{j+h_j}=n_j+h_j(-1)^kq_k$ . Now, since  $0 \le n_{j+h_j}, n_j \le N$ , we must have that

<span id="page-8-0"></span>
$$h_j = \frac{(-1)^k (n_{j+h_j} - n_j)}{q_k} = \frac{|n_{j+h_j} - n_j|}{q_k} \le \left\lceil \frac{N}{q_k} \right\rceil =: H.$$
 (37)

Hence, by (33) and the fact that  $\delta_A = |D_k|$ , we have that the first H terms on the right of (35) in total give us at most

<span id="page-8-4"></span>
$$\sum_{i=1}^{H} \frac{1}{j\delta_A} < \frac{1}{|D_k|} (\log H + 1) \stackrel{(13)}{<} 2q_{k+1} \left( \log \left( \frac{N}{q_k} \right) + 1 \right)$$
 (38)

which is the right most term in (5), since k = K.

Now consider the remaining terms of (35):  $\sum_{j=H+1}^{N} \{(n_{\ell+j} - n')\alpha\}^{-1}$ . By (37), amongst any H+1 consecutive gaps in (34), there will be at least one of length  $\delta_B$  or  $\delta_C$ . Therefore, writing j by division with remainder as t(H+1)+u with  $0 \le u \le H$  we get that

$$\{(n_{\ell+j} - n')\alpha\} = \sum_{i=1}^{j} \underbrace{\left(\{(n_{\ell+i} - n')\alpha\} - \{(n_{\ell+i-1} - n')\alpha\}\right)}_{\text{gaps}} \ge t(\delta_B + H\delta_A).$$

Observe that

<span id="page-8-3"></span>
$$t = \left[\frac{j}{H+1}\right] \le \left[\frac{N}{[N/q_k]+1}\right] \le q_k$$

and that  $t \ge 1$  if and only if  $j \ge H + 1$ . Then

$$\sum_{j=H+1}^{N} \frac{1}{\{(n_{\ell+j} - n')\alpha\}} \le \sum_{t=1}^{q_k} \sum_{u=0}^{H} \frac{1}{t(\delta_B + H\delta_A)} \le \frac{H+1}{\delta_B + H\delta_A} \sum_{t=1}^{q_k} \frac{1}{t}.$$
 (39)

Note that  $r = [(N - q_{k-1})/q_k] \le H$ . Then, using the explicit values for  $\delta_A$  and  $\delta_B$  given in Theorem 3 and inequalities (13), we get that

<span id="page-8-2"></span>
$$\frac{H+1}{\delta_B + H\delta_A} \le \frac{H+1}{(a_{k+1} + H - r)|D_k|} \le \frac{H+1}{a_{k+1}|D_k|} \le \frac{(q_{k+1} + q_k)(H+1)}{a_{k+1}}. \tag{40}$$

By (3), we have that

<span id="page-8-1"></span>
$$\frac{q_{k+1} + q_k}{a_{k+1}} = q_k + \frac{1}{a_{k+1}} (q_k + q_{k-1}). \tag{41}$$

Since  $r \neq a_{k+1}$  we must have that  $a_{k+1} \geq 2$  and since  $q_{k-1} < q_k$  we then conclude that (41) is bounded above by  $2q_k$ . Putting this together with (40) and the facts that  $H \leq N/q_k$  and  $q_k \leq N$  we get that

<span id="page-8-5"></span>
$$\frac{H+1}{\delta_B + H\delta_A} \le 2q_k(N/q_k + 1) \le 4N. \tag{42}$$

This together with (39) and (33) gives the left most term on the right of (5) and thus completes the proof of (5).

Case (ii):  $\delta_A > \delta_B$ . Note that this means that  $r = a_{k+1}$  and that K = k+1. Since in this case  $\delta_B = |D_{k+1}|$  is the smallest gap, we have that

<span id="page-9-2"></span>
$$\frac{1}{\{(n_{\ell+1} - n')\alpha\}} \le \frac{1}{\delta_B} \stackrel{(13)}{\le} 2q_{k+2} = 2q_{K+1} \le 2q_{K+1} \left(\log\left(\frac{N}{q_K}\right) + 1\right), \quad (43)$$

which gives the right most term in (5). Now consider the remaining terms of (35), namely  $\sum_{i=2}^{N} \{(n_{\ell+i} - n')\alpha\}^{-1}$ .

Given an index j with  $\ell \leq j \leq \ell + N$ , let  $h_j$  denote the largest integer such that  $0 \leq h_j \leq \max\{0, \ell + N - j\}$  and

$$\{(n_{j+i} - n')\alpha\} - \{(n_{j+i-1} - n')\alpha\} = \delta_B \text{ for all } i \text{ with } 1 \le i \le h_i.$$
 (44)

By (23) and (24), we have that  $\{(n_{j+i}-n')\alpha\}-\{(n_{j+i-1}-n')\alpha\}=\delta_B$  if and only if  $n_{j+i}-n_{j+i-1}=(-1)^{k-1}(q_{k-1}+rq_k)$ . Hence  $n_{j+h_j}=n_j+h_j(-1)^{k-1}(q_{k-1}+rq_k)$ . Now, since  $0 \le n_{j+h_j}, n_j \le N$ , we must have that

$$h_j = \frac{(-1)^k (n_{j+h_j} - n_j)}{q_{k-1} + rq_k} = \frac{|n_{j+h_j} - n_j|}{q_{k-1} + rq_k} \le \left[ \frac{N}{q_{k-1} + rq_k} \right] \stackrel{(17)}{=} 1.$$
 (45)

Hence, there may not be two consecutive  $\delta_B$ -gaps in (34) and every other gap in there is of length at least  $\delta_A$ . Therefore, writing j by division with remainder as 2t + u with  $0 \le u \le 1$  we get that

$$\{(n_{\ell+j} - n')\alpha\} = \sum_{i=1}^{j} \underbrace{\left(\{(n_{\ell+i} - n')\alpha\} - \{(n_{\ell+i-1} - n')\alpha\}\right)}_{\text{gaps}} \ge t(\delta_B + \delta_A).$$

Observe that

$$t = \left\lfloor \frac{j}{2} \right\rfloor \le \left\lfloor \frac{N}{2} \right\rfloor \le \left\lfloor \frac{q_{k+1} + q_k}{2} \right\rfloor < q_{k+1} = q_K$$

and that  $t \geq 1$  if and only if  $j \geq 2$ . Then

$$\sum_{j=2}^{N} \frac{1}{\{(n_{\ell+j} - n')\alpha\}} \le \sum_{t=1}^{q_K} \sum_{u=0}^{1} \frac{1}{t(\delta_B + \delta_A)} \le \frac{2}{\delta_B + \delta_A} \sum_{t=1}^{q_K} \frac{1}{t}.$$
 (46)

Then, using the explicit values for  $\delta_A$  and  $\delta_B$  given in Theorem 3 and inequalities (13), we get that

<span id="page-9-0"></span>
$$\frac{2}{\delta_B + \delta_A} \le \frac{2}{|D_k| + |D_{k+1}|} \le \frac{2}{|D_k|} \stackrel{(13)}{\le} 2(q_{k+1} + q_k). \tag{47}$$

Since  $r = a_{k+1}$  we must have that  $N = rq_k + q_{k-1} + s \ge q_{k+1}$ . Putting this together with (47) we get that

<span id="page-9-3"></span><span id="page-9-1"></span>
$$\frac{2}{\delta_B + \delta_A} \le 4N. \tag{48}$$

This together with (46) and (33) gives the left most term on the right of (5) and thus completes the proof of (5) in Case (ii).

Finally, note that the condition  $n \equiv n' \pmod{q_K}$  excludes the terms contributing to the right most term of (5). Hence (6) follows and the proof of Theorem 1 is complete in the semi-homogeneous case.

### 3.2 The case of arbitrary $\gamma$

Without loss of generality assume that  $0 < \gamma < 1$  (the case when  $\gamma = 0$  is covered by the semi-homogeneous case). Then,

<span id="page-10-0"></span>
$$\{n\alpha - \gamma\} = \begin{cases} \{n\alpha\} - \gamma & \text{if } \{n\alpha\} \ge \gamma, \\ \{n\alpha\} - \gamma + 1 & \text{if } \{n\alpha\} < \gamma. \end{cases}$$
 (49)

Let  $\ell$  be the largest integer in the range  $0 \le \ell \le N$  such that  $\{n_{\ell}\alpha\} < \gamma$ . Since  $\{0\alpha\} = 0 < \gamma$ ,  $\ell$  does exist. First assume that  $\ell < N$ . Set  $n' = n_{\ell+1}$ . Then, if  $\ell+1 \le i \le N$  we get that

$$\{n_i\alpha - \gamma\} \stackrel{(49)}{=} \{n_i\alpha\} - \gamma \ge \{n_i\alpha\} - \{n_{\ell+1}\alpha\} = \{(n_i - n')\alpha\},\,$$

while if  $0 < i < \ell$  we get that

$$\{n_i\alpha - \gamma\} \stackrel{(49)}{=} \{n_i\alpha\} - \gamma + 1 \ge \{n_i\alpha\} - \{n_{\ell+1}\alpha\} + 1 = \{(n_i - n')\alpha\}.$$

Now assume that  $\ell = N$ . Define n' = 0. Then for all  $0 \le i \le N$ 

$$\{n_i\alpha - \gamma\} \stackrel{(49)}{=} \{n_i\alpha\} - \gamma + 1 \ge \{n_i\alpha\} = \{(n_i - n')\alpha\}.$$

In either case we have that  $T_N(\alpha, \gamma) \leq T_N(\alpha, \{n'\alpha\})$  with appropriately defined n' and therefore we finish the proof of the general case of Theorem 1 by appealing to the semi-homogeneous case that we have already considered in §3.1.

#### 4 Generalisations

The proof of Theorem 1 given above can be easily generalised to give a bound on the following more general sum:

$$T_N^b(\alpha, \gamma) := \sum_{\substack{0 \le n \le N \\ n \ne n'}} \frac{1}{\{n\alpha - \gamma\}^b}.$$

<span id="page-11-0"></span>**Theorem 4.** Let  $N \in \mathbb{N}$ ,  $\alpha \in \mathbb{R} \setminus \mathbb{Q}$ ,  $p_k/q_k$  denote the convergents to  $\alpha$  and  $K = K(N, \alpha)$  be the largest integer satisfying  $q_K \leq N$ . Further, let  $\gamma \in \mathbb{R}$  and  $n' \in [0, N]$  be an integer given by (2). Then

$$T_N^b(\alpha,\gamma) \leq \begin{cases} 2^{1+b}\zeta(b)N^b + 2^b\zeta(b)q_{K+1}^b & \text{if } b > 1\\ \\ \frac{2^{1+b}}{1-b}N + \frac{2^b}{1-b}q_{K+1}^b(N/q_K)^{1-b} & \text{if } b < 1 \,, \end{cases}$$

where  $\zeta(b) = \sum_{j=1}^{\infty} j^{-b}$ .

*Proof.* The arguments are similar to the proof of Theorem 1. We therefore only describe the relevant changes in the calculations made in the proof of Theorem 1. To begin with, note that the general case is again reduced to the semi-homogeneous case. First, assume that b > 1. Then, in **Case** (i), inequalities (38) will be replaced by

$$\sum_{j=1}^{H} \frac{1}{\{(n_{\ell+j} - n')\alpha\}^b} \le \sum_{j=1}^{H} \frac{1}{(j\delta_A)^b} < \frac{1}{|D_k|^b} \sum_{j=1}^{H} j^{-b} < \zeta(b)(2q_{K+1})^b = 2^b \zeta(b) q_{K+1}^b,$$

while (39) will be replaced by

$$\sum_{j=H+1}^{N} \frac{1}{\{(n_{\ell+j} - n')\alpha\}^b} \leq \sum_{t=1}^{q_k} \sum_{u=0}^{H} \frac{1}{(t(\delta_B + H\delta_A))^b} \leq \zeta(b) \frac{H+1}{(\delta_B + H\delta_A)^b}$$

$$= \zeta(b) \left(\frac{H+1}{(\delta_B + H\delta_A)}\right)^b (H+1)^{1-b}$$

$$\stackrel{(42)}{\leq} \zeta(b) (4N)^b (H+1)^{1-b}$$

$$\stackrel{(*)}{\leq} \zeta(b) (4N)^b (N/q_K)^{1-b}$$

$$= 4^b \zeta(b) N q_K^{b-1} \stackrel{q_K \leq N}{\leq} 4^b \zeta(b) N^b,$$

where (\*) is due to the inequalities b > 1 and  $H + 1 = [N/q_K] + 1 \ge N/q_K$ .

In Case (ii), (43) will be replaced by

$$\frac{1}{\{(n_{\ell+1} - n')\alpha\}^b} \le (2q_{K+1})^b \le 2^b \zeta(b) q_{K+1}^b,$$

since  $\zeta(b) > 1$ , while (46) will be replaced by

$$\sum_{j=2}^{N} \frac{1}{\{(n_{\ell+j} - n')\alpha\}} \leq \sum_{t=1}^{q_K} \sum_{u=0}^{1} \frac{1}{(t(\delta_B + \delta_A))^b} \leq \zeta(b) \frac{2}{(\delta_B + \delta_A)^b}$$

$$= 2^{1-b} \zeta(b) \left(\frac{2}{\delta_B + \delta_A}\right)^b \leq 2^{1-b} \zeta(b) (4N)^b = 2^{1+b} \zeta(b) N^b.$$

Now assume that b < 1. In this case we will use the following inequality instead of (33)

$$\sum_{t=1}^{T} \frac{1}{t^b} \le 1 + \int_{1}^{T} \frac{dt}{t^b} = \frac{T^{1-b} - b}{1 - b} \le \frac{T^{1-b}}{1 - b}.$$

Then, in Case (i), (38) will be replaced by

$$\sum_{j=1}^{H} \frac{1}{\{(n_{\ell+j} - n')\alpha\}^b} \le \sum_{j=1}^{H} \frac{1}{(j\delta_A)^b} = \frac{1}{|D_k|^b} \sum_{j=1}^{H} j^{-b} < \frac{1}{1-b} (2q_{K+1})^b (N/q_K)^{1-b},$$

while (39) will be replaced by

$$\sum_{j=H+1}^{N} \frac{1}{\{(n_{\ell+j} - n')\alpha\}^b} \le \sum_{t=1}^{q_k} \sum_{u=0}^{H} \frac{1}{(t(\delta_B + H\delta_A))^b}$$

$$\le \left(\frac{H+1}{(\delta_B + H\delta_A)}\right)^b (H+1)^{1-b} \frac{q_K^{1-b}}{1-b}$$

$$\le (4N)^b (2N/q_K)^{1-b} \frac{q_K^{1-b}}{1-b} = \frac{2^{1+b}}{1-b} N.$$

In Case (ii), (43) will be replaced by

$$\frac{1}{\{(n_{\ell+1} - n')\alpha\}^b} \le (2q_{K+1})^b \le \frac{1}{1 - b} (2q_{K+1})^b (N/q_K)^{1 - b},$$

while (46) will be replaced by

$$\sum_{j=2}^{N} \frac{1}{\{(n_{\ell+j} - n')\alpha\}} \le \sum_{t=1}^{q_K} \sum_{u=0}^{1} \frac{1}{(t(\delta_B + \delta_A))^b} \le 2^{1-b} \left(\frac{2}{\delta_B + \delta_A}\right)^b \frac{q_K^{1-b}}{1-b}$$
$$\le 2^{1-b} (4N)^b \frac{q_K^{1-b}}{1-b} = \frac{2^{1+b}}{1-b} N^b q_K^{1-b} \le \frac{2^{1+b}}{1-b} N.$$

Remark 6. Using the same argument as in Corollary 1 one can easily get an analogue of Theorem 4 for sums that involve the distance to the nearest integer. Finally, note that using the partial summation formula (see for example [5]) an interested reader can readily deduce upper bounds for the even more general sums of the form

$$\sum \frac{1}{n^a \{n\alpha - \gamma\}^b}$$
 and  $\sum \frac{1}{n^a \|n\alpha - \gamma\|^b}$ ,

where  $a \ge 0$  and b > 0.

# <span id="page-13-14"></span>References

- <span id="page-13-0"></span>[1] P. Alessandri, V. Berth´e, Three distance theorems and combinatorics on words, Enseignement Math´ematique 44 (1998), 103-132.
- <span id="page-13-1"></span>[2] J. Beck, Probabilistic Diophantine approximation I: Kronecker sequences, Ann. of Math. (2) 140 (1994), no. 2, 449–502.
- <span id="page-13-2"></span>[3] J. Beck, Probabilistic Diophantine approximation: Randomness in Lattice Point Counting, Springer Monographs in Mathematics, 2014.
- <span id="page-13-3"></span>[4] H. Behnke, Zur theorie der diophantischen approximationen, Abh. Math. Sem. Univ. Hamburg 3 (1924), no. 1, 261–318.
- [5] V. Beresnevich, A. Haynes, S. Velani, Sums of reciprocals of fractional parts and multiplicative Diophantine approximation, Mem. Amer. Math. Soc. (to appear), [arXiv:1511.06862.](http://arxiv.org/abs/1511.06862)
- <span id="page-13-16"></span><span id="page-13-15"></span>[6] N. Chevallier, Distances dans la suite des multiples d'un point du tore `a deux dimensions, Acta Arith. 74 (1996), 47-59.
- [7] N. Chevallier, Meilleures approximations d'un ´el´ement du tore T 2 et g´eom´etrie de la suite des multiples de cet ´el´ement, Acta Arith. 78 (1996), 19-35.
- <span id="page-13-17"></span><span id="page-13-4"></span>[8] N. Chevallier, G´eom´etrie des suites de Kronecker, Manuscripta Mathematica 94, no. 1 (1997), 231-241.
- <span id="page-13-13"></span>[9] S. D. Chowla, Some problems of diophantine approximation (I), Math. Z., 33 (1931), no. 1, 544-563.
- <span id="page-13-5"></span>[10] J. H. Halton, The distribution of the sequence {nξ} (n = 0, 1, 2, . . .), Proc. Cambridge Phil. Soc. 71 (1965), 665-670.
- [11] G. Hardy, J. Littlewood, Some problems of diophantine approximation: The lattice-points of a right-angled triangle, Proc. London Math. Soc. (2) 20 (1922), 15-36.
- <span id="page-13-6"></span>[12] G. Hardy, J. Littlewood, Some problems of diophantine approximation: The lattice-points of a right-angled triangle (second memoir), Abhandlungen aus dem Mathematischen Seminar der Hamburgischen Universit¨at 9 (1922), 212-249.
- <span id="page-13-11"></span><span id="page-13-7"></span>[13] G. Hardy, J. Littlewood, Some problems of diophantine approximation: a series of cosecants, Bull. Calcutta Math. Soc. 20 (1930), 251-266.
- <span id="page-13-8"></span>[14] A. Y. Khintchine, Continued fractions. Dover Publications, 1997.
- <span id="page-13-9"></span>[15] J. F. Koksma, Diophantische Approximationen. (German) Reprint. Springer-Verlag, Berlin-New York, 1974.
- [16] L. Kuipers, H. Niederreiter, Uniform distribution of sequences. Wiley-Interscience, John Wiley & Sons, New York-London-Sydney, 1974.
- <span id="page-13-12"></span><span id="page-13-10"></span>[17] A. H. Kruse, Estimates of P<sup>N</sup> <sup>k</sup>=1 k −s hkxi −t . Acta Arith. 12 (1966/1967), 229-261.
- [18] S. Lang, Introduction to Diophantine Approximations, Springer Science & Business Media, 1995.

- <span id="page-14-6"></span><span id="page-14-0"></span>[19] T. H. Lˆe, J. D. Vaaler, Sums of products of fractional parts. Proc. Lond. Math. Soc. (3) 111 (2015), no. 3, 561-590.
- <span id="page-14-7"></span>[20] M. Mayero, The three gap theorem (Steinhaus Conjecture), Types for Proofs and Programs, Springer Berlin Heidelberg, 2000, 162-173.
- <span id="page-14-13"></span>[21] T. Ravenstein, The three gap theorem (Steinhaus Conjecture), J. Australian Math. Soc. (Series A) 45 (1988), no. 3, 360-370.
- <span id="page-14-5"></span>[22] T. Ravenstein, G. Winley, K. Tognetti, Characteristics and the three gap theorem, Fibonacci Quarterly 28 (1990), no. 3, 204-214.
- <span id="page-14-1"></span>[23] A. Rockett, P. Szusz ¨ , Continued Fractions, World Scientific, Singapore, 1992.
- <span id="page-14-14"></span>[24] W. M. Schmidt, Metrical theorems on fractional parts of sequences, Trans. Amer. Math. Soc. 110 (1964), 493-518.
- <span id="page-14-2"></span>[25] A. Siegel, Th´eor`eme des trois longueurs et suites sturmiennes: mots d'agencement des longueurs, Acta Arith 97 (2001), no. 3, 195-210.
- <span id="page-14-8"></span>[26] Y. Sinai, and C. Ulcigrai, Estimates from above of certain double trigonometric sums. J. Fixed Point Theory Appl. 6 (2009), no. 1, 93-113.
- <span id="page-14-9"></span>[27] N. B. Slater, Gaps and steps for the sequence nθ mod 1, Proc. Cambridge Phil. Soc. 73 (1967), 1115-1122.
- <span id="page-14-10"></span>[28] V. T. Sos´ , On the theory of diophantine approximations. I, Acta Math. Acad. Sci. Hungar. 8 (1957), 461-472.
- <span id="page-14-11"></span>[29] V. T. Sos´ , On the distribution mod 1 of the sequence nα, Ann. Univ. Sci. Budapest. E¨otv¨os Sect. Math. 1 (1958), 127-134.
- [30] J. Suranyi ´ , Uber die Anordnung der Vielfachen einer reelen Zahl mod 1, ¨ Ann. Univ. Sci. Budapest. E¨otv¨os Sect. Math. 1 (1958), 107-111.
- <span id="page-14-12"></span>[31] S. Swierckowski ´ , On successive settings of an arc on the circumference of a circle, Fund. Math. 46 (1958), 187-189.
- <span id="page-14-3"></span>[32] A. Walfisz, Uber einige trigonometrische Summen. (German) ¨ Math. Z. 33 (1931), no. 1, 564-601.
- <span id="page-14-4"></span>[33] A. Walfisz, Uber einige trigonometrische Summen II. (German) ¨ Math. Z. 35 (1932), no. 1, 774-788.