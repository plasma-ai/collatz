# Decision Algorithms

# for Ostrowski-Automatic Sequences

#### Aseem Baranwal

Supervised by Jeffrey Shallit

School of Computer Science University of Waterloo

## Acknowledgements

### This work would not have been possible without

- Jeffrey Shallit,
- Luke Schaeffer,
- Hamoon Mousavi,
- Narad Rampersad, and
- many others for discussions, feedback and reviews.

## What is this about?

- We extend the notion of *k*-automatic sequences (Schaeffer, Shallit, Mousavi, Du, Allouche, Rowland) to Ostrowski-automatic sequences
- We develop a procedure to computationally decide certain combinatorial and enumeration questions about these sequences that can be expressed as predicates in first-order logic.

## Numeration system

A numeration system is a triple  $\mathcal{N} = (\Sigma, L, f_{\mathcal{N}})$ 

· a finite alphabet  $\Sigma$ 

## Numeration system

A numeration system is a triple  $\mathcal{N} = (\Sigma, L, f_{\mathcal{N}})$ 

- · a finite alphabet  $\Sigma$
- · a language  $L \subseteq \Sigma^*$

## Numeration system

A numeration system is a triple  $\mathcal{N} = (\Sigma, L, f_{\mathcal{N}})$ 

- · a finite alphabet  $\Sigma$
- · a language  $L \subseteq \Sigma^*$
- · an onto function  $f_{\mathcal{N}}: \mathbf{\Sigma}^* \to \mathbb{N}$

## Numeration system

A numeration system is a triple  $\mathcal{N} = (\Sigma, L, f_{\mathcal{N}})$ 

- · a finite alphabet  $\Sigma$
- · a language  $L \subseteq \Sigma^*$
- · an onto function  $f_{\mathcal{N}}: \Sigma^* \to \mathbb{N}$

### Numeration system

A numeration system is a triple  $\mathcal{N} = (\Sigma, L, f_{\mathcal{N}})$ 

- $\cdot$  a finite alphabet  $\Sigma$
- · a language  $L \subseteq \Sigma^*$
- · an onto function  $f_{\mathcal{N}}: \Sigma^* \to \mathbb{N}$

 $w \in L$  is a **representation** for  $N \ge 0$  if  $f_{\mathcal{N}}(w) = N$ .

Notation:  $[w]_{\mathcal{N}} = f_{\mathcal{N}}(w)$ .

## Preliminaries

### Numeration system

A numeration system is a triple N = (Σ, *L*, *f*<sup>N</sup> )

- a finite alphabet Σ
- a language *L* ⊆ Σ ∗
- an onto function *f*<sup>N</sup> : Σ<sup>∗</sup> → N

*w* ∈ *L* is a representation for *N* ≥ 0 if *f*<sup>N</sup> (*w*) = *N*.

Notation: [*w*]<sup>N</sup> = *f*<sup>N</sup> (*w*).

### Example

Standard base-*b* number system: (Σ*b*, Σ ∗ *b* , *fb*).

$$f_b = [a_{n-1}a_{n-2}\cdots a_0]_b = \sum_{0 \le i < n} a_i b^i.$$

e.g.: [31]<sup>8</sup> = [25]10.

### Continued fraction

Notation: 
$$\alpha = [d_0; d_1, d_2, \dots]$$
, if  $\alpha = d_0 + \frac{1}{d_1 + \frac{1}{d_2 + \dots}}$ .

### **Continued fraction**

Notation: 
$$\alpha = [d_0; d_1, d_2, ...]$$
, if  $\alpha = d_0 + \frac{1}{d_1 + \frac{1}{d_2 + \cdots}}$ 

### **Examples**

• The golden ratio  $\varphi = [\bar{1}] = [1; 1, 1, \ldots].$ 

### **Continued fraction**

Notation: 
$$\alpha = [d_0; d_1, d_2, \dots]$$
, if  $\alpha = d_0 + \frac{1}{d_1 + \frac{1}{d_2 + \dots}}$ .

### **Examples**

- The golden ratio  $\varphi = [\overline{1}] = [1; 1, 1, \ldots].$
- $\cdot e = [2; 1, 2, 1, 1, 4, 1, 1, 6, \dots].$

### **Continued fraction**

Notation: 
$$\alpha = [d_0; d_1, d_2, ...]$$
, if  $\alpha = d_0 + \frac{1}{d_1 + \frac{1}{d_2 + \cdots}}$ 

### **Examples**

- The golden ratio  $\varphi = [\overline{1}] = [1; 1, 1, \ldots].$
- e = [2; 1, 2, 1, 1, 4, 1, 1, 6, ...].
- The real number  $\frac{63-\sqrt{10}}{107}=0.55923\cdots=[0;1,1,3,\overline{1,2,1}].$  Preperiod: 0,1,1,3.

## Convergents

For a real  $\alpha = [d_0; d_1, d_2, \dots]$ ,

### Convergents

For a real  $\alpha = [d_0; d_1, d_2, ...]$ ,

$$\frac{p_n}{q_n}=[d_0;d_1,d_2,\ldots,d_n]$$

is a **convergent** of  $\alpha$ , where:

### Convergents

For a real  $\alpha = [d_0; d_1, d_2, \dots]$ ,

$$\frac{p_n}{q_n}=[d_0;d_1,d_2,\ldots,d_n]$$

is a **convergent** of  $\alpha$ , where:

$$p_0 = d_0,$$
  $p_1 = d_1 d_0 + 1,$   $p_n = d_n p_{n-1} + p_{n-2},$   $q_0 = 1,$   $q_1 = d_1,$   $q_n = d_n q_{n-1} + q_{n-2}.$ 

## Preliminaries

### Convergents

For a real α = [*d*0; *d*<sup>1</sup> , *d*2, . . . ],

$$\frac{p_n}{q_n} = [d_0; d_1, d_2, \dots, d_n]$$

is a convergent of α, where:

$$p_0 = d_0,$$
  $p_1 = d_1 d_0 + 1,$   $p_n = d_n p_{n-1} + p_{n-2},$   
 $q_0 = 1,$   $q_1 = d_1,$   $q_n = d_n q_{n-1} + q_{n-2}.$ 

## Ostrowski numeration system

Named after Alexander Markowich Ostrowski (1922).

Use continued fraction of an irrational α to represent integers.

# Examples

$$\alpha = 1/\phi^{2} = [0; 2, \overline{1}] \qquad \alpha = 2 - \sqrt{3} = [0; 3, \overline{1, 2}]$$

$$(q_{i})_{i \geq 0} = 1, 2, 3, 5, 8, \dots \qquad (q_{i})_{i \geq 0} = 1, 3, 4, 11, 15, 41, \dots$$

$$\cdot [1010]_{\alpha} = 7 \qquad \cdot [1000]_{\alpha} = 11$$

$$\cdot [100]_{\alpha} = 3 \qquad \cdot [110]_{\alpha} = 7$$

# Examples

$$\alpha = 1/\phi^{2} = [0; 2, \overline{1}] \qquad \alpha = 2 - \sqrt{3} = [0; 3, \overline{1, 2}]$$

$$(q_{i})_{i \geq 0} = 1, 2, 3, 5, 8, \dots \qquad (q_{i})_{i \geq 0} = 1, 3, 4, 11, 15, 41, \dots$$

$$\cdot [1010]_{\alpha} = 7 \qquad \cdot [1000]_{\alpha} = 11 = [210]_{\alpha}?$$

$$\cdot [100]_{\alpha} = 3 \qquad \cdot [110]_{\alpha} = 7 = [103]_{\alpha}?$$

## Preliminaries

### Examples

$$\alpha = 1/\phi^{2} = [0; 2, \overline{1}] \qquad \alpha = 2 - \sqrt{3} = [0; 3, \overline{1, 2}]$$

$$(q_{i})_{i \ge 0} = 1, 2, 3, 5, 8, \dots \qquad (q_{i})_{i \ge 0} = 1, 3, 4, 11, 15, 41, \dots$$

$$\cdot [1010]_{\alpha} = 7 \qquad \cdot [1000]_{\alpha} = 11 = [210]_{\alpha}?$$

$$\cdot [100]_{\alpha} = 3 \qquad \cdot [110]_{\alpha} = 7 = [103]_{\alpha}?$$

### Unique representation

A representation [*ak*−1*ak*−<sup>2</sup> · · · *a*0]<sup>α</sup> = P *i aiq<sup>i</sup>* is canonical if

- 0 ≤ *a*<sup>0</sup> < *d*<sup>1</sup> ,
- 0 ≤ *a<sup>i</sup>* ≤ *di*+<sup>1</sup> , for *i* ≥ 1, and
- for all *i* ≥ 1, if *a<sup>i</sup>* = *di*+<sup>1</sup> then *ai*−<sup>1</sup> = 0.

#### **AUTOMATIC SEQUENCES**

### Automatic sequence

A sequence  $\mathbf{a}=(a_n)_{n\geq 0}$  is automatic if there exists a DFAO M and a number system  $\mathcal{N}$ , such that  $M([n]_{\mathcal{N}})=\mathbf{a}[n]$ .

## Automatic sequences

### Automatic sequence

A sequence a = (*an*)*n*≥<sup>0</sup> is automatic if there exists a DFAO *M* and a number system N , such that *M*([*n*]<sup>N</sup> ) = a[*n*].

The Thue-Morse sequence t = *t*0*t*1*t*<sup>2</sup> · · · = 01101001 · · · is given by the DFAO below, where *t<sup>n</sup>* is the output associated with the state reached on completely reading *n* in base 2.

Figure 1: DFAO computing the Thue-Morse sequence t.

#### **DECIDABILITY**

- The logical theory  $Th(\mathbb{N}, +)$  is decidable.
- Büchi showed that adding  $V_k(n) = k^e$ , where  $e = \max\{i : k^i | n\}$  maintains decidability.

#### Theorem 1

There exists an algorithm that, given a proposition  $\mathcal{P}$  phrased using only  $\forall$ ,  $\exists$ , +, -, comparisons, logical operations, and indexing into one or more automatic sequences, will decide the truth of  $\mathcal{P}$ .

## Decidability

- The logical theory Th(N, +) is decidable.
- Büchi showed that adding *Vk*(*n*) = *k e* , where *e* = max{*i* : *k i* |*n*} maintains decidability.

### Theorem 1

There exists an algorithm that, given a proposition P phrased using only ∀, ∃, +, −, comparisons, logical operations, and indexing into one or more automatic sequences, will decide the truth of P.

- Schaeffer and Shallit (2012) showed that this is possible for *k*-automatic sequences.
- Hamoon Mousavi implemented the decision procedures in Walnut (2016).

### Goal

We need an automaton that reads in 3 inputs x, y, z in parallel, and accepts if and only if x + y = z.

#### Goal

We need an automaton that reads in 3 inputs x, y, z in parallel, and accepts if and only if x + y = z.

#### Define:

$$x = x_{b-1} \cdots x_0,$$

$$y = y_{b-1} \cdots y_0,$$

$$z = z_{b-1} \cdots z_0,$$

$$w_i = z_i - (x_i + y_i) \text{ for } 0 \le i < b.$$

**Figure 2:** Base-*k* adder automaton.

#### Goal

We need an automaton that reads in 3 inputs x, y, z in parallel, and accepts if and only if x + y = z.

#### Define:

$$x = x_{b-1} \cdots x_0,$$

$$y = y_{b-1} \cdots y_0,$$

$$z = z_{b-1} \cdots z_0,$$

$$w_i = z_i - (x_i + y_i) \text{ for } 0 \le i < b.$$

• Transition  $r \rightarrow s$  is of the form -rk + s.

**Figure 2:** Base-*k* adder automaton.

## Example for the standard case

#### Goal

We need an automaton that reads in 3 inputs *x*, *y*, *z* in parallel, and accepts if and only if *x* + *y* = *z*.

### Define:

$$x = x_{b-1} \cdots x_0,$$

$$y = y_{b-1} \cdots y_0,$$

$$z = z_{b-1} \cdots z_0,$$

$$w_i = z_i - (x_i + y_i) \text{ for } 0 \le i < b.$$

- Transition *r* → *s* is of the form −*rk* + *s*.
- Example: [0100]<sup>2</sup> + [0110]<sup>2</sup> = [1010]2.

Figure 2: Base-*k* adder automaton.

• Define state r such that reading  $w_{i-1} \cdots w_0$  while in state r leads to an accepting state iff  $\sum_{0 \le i \le i} w_i k^j = -rk^i$ .

## Example for the standard case

- Define state *r* such that reading *wi*−<sup>1</sup> · · ·*w*<sup>0</sup> while in state *r* leads to an accepting state iff P <sup>0</sup>≤*j*<*<sup>i</sup> wjk <sup>j</sup>* = −*rk<sup>i</sup>* .
- Separate out the first transition:

$$w_{i-1}k^{i-1} + \sum_{0 \le j < i-1} w_j k^j = -rk^i$$

$$\implies \sum_{0 \le j < i-1} w_j k^j = (rk - s)k^{i-1} - rk^i$$

$$= -sk^{i-1}.$$

## CORE FRAMEWORK

| Given:   |                              | Goal: recognize $(x, y, z)$ s.t. $x + y = z$ .       |  |
|----------|------------------------------|------------------------------------------------------|--|
| $\alpha$ | $= [0; d_1, d_2, \ldots],$   | • $w = w_{k-1} \cdots w_0$ ,                         |  |
| X        | $= X_{k-1} \cdots X_0,$      | $w_i = z_i - (x_i + y_i) \text{ for } 0 \le i < k.$  |  |
| У        | $= y_{k-1} \cdots y_0$ , and | <ul> <li>Automaton reads the pair (d, w).</li> </ul> |  |
| Ζ        | $= z_{k-1} \cdots z_0.$      | • States are labelled $(r,s)$ .                      |  |

### CORE FRAMEWORK

| Given:   |                              | Goal: recognize $(x, y, z)$ s.t. $x + y = z$ .      |
|----------|------------------------------|-----------------------------------------------------|
| $\alpha$ | $= [0; d_1, d_2, \ldots],$   | $\cdot w = w_{k-1} \cdots w_0,$                     |
| X        | $= X_{k-1} \cdots X_0,$      | $w_i = z_i - (x_i + y_i) \text{ for } 0 \le i < k.$ |
| У        | $= y_{k-1} \cdots y_0$ , and | • Automaton reads the pair $(d, w)$ .               |
| Z        | $= z_{k-1} \cdots z_0.$      | • States are labelled ( <i>r</i> , <i>s</i> ).      |

The adder automaton accepts the input  $w_{i-1}w_{i-2}\cdots w_0$ , starting from state (r,s), if and only if

$$\sum_{0 \le j < i} q_j w_j = rq_{i-1} + sq_i.$$

## Core Framework

| Given: |                                           | Goal: recognize<br>(x,<br>y,<br>z)<br>s.t.<br>x<br>+<br>y<br>=<br>z.                       |
|--------|-------------------------------------------|--------------------------------------------------------------------------------------------|
| α      | = [0;<br>d<br>,<br>d<br>,<br>],<br>1<br>2 | •<br>w<br>=<br>w<br>· · ·w<br>,<br>k−1<br>0                                                |
| x      | =<br>x<br>· · ·<br>x<br>,<br>0<br>k−1     | w<br>=<br>z<br>−<br>(x<br>+<br>y<br>)<br>for<br>0<br>≤<br>i<br><<br>k.<br>i<br>i<br>i<br>i |
| y      | =<br>y<br>· · ·<br>y<br>, and<br>k−1<br>0 | •<br>Automaton reads the pair<br>(d,w).                                                    |
| z      | · · ·<br>=<br>z<br>z<br>k−1<br>0          | •<br>States are labelled<br>(r,<br>s).                                                     |

The adder automaton accepts the input *wi*−1*wi*−<sup>2</sup> · · ·*w*0, starting from state (*r*, *s*), if and only if

$$\sum_{0 \le j < i} q_j w_j = r q_{i-1} + s q_i.$$

Naturally, the initial state must be (0, 0) to accept a valid addition.

## The Adder

Figure 3: Ostrowski adder automaton. 12/47

#### MAIN RESULT

#### **Main Theorem**

If the automaton is to process an input of length  $i: w_{i-1} \cdots w_0$ , starting in the state (r,s), then meaningful transitions from (r,s) are of the form  $w_{i-1} = r + sd_i - t$ , and the destination state is (s,t). Here,  $r,s,t \in \{-1,0,1\}$ .

## Main Result

### Main Theorem

If the automaton is to process an input of length *i*: *wi*−<sup>1</sup> · · ·*w*0, starting in the state (*r*, *s*), then meaningful transitions from (*r*, *s*) are of the form *wi*−<sup>1</sup> = *r* + *sd<sup>i</sup>* − *t*, and the destination state is (*s*,*t*). Here, *r*, *s*,*t* ∈ {−1, 0, 1}.

## Proof sketch:

- Similar construction to the standard base-*k* number system.
- Look at how transitions change the required sum from the remaining input.
- Create corresponding destination states.

After reading  $w_{i-1}$ , the sum of the remaining input is bounded:

$$-2q_{i-1} + 2 \le \sum_{0 \le j < i-1} q_j w_j \le q_{i-1} - 1.$$

## Proof: main result

After reading *wi*−<sup>1</sup> , the sum of the remaining input is bounded:

$$-2q_{i-1} + 2 \le \sum_{0 \le j < i-1} q_j w_j \le q_{i-1} - 1.$$

- Upper bound:
  - *x<sup>j</sup>* , *y<sup>j</sup>* = 0 for *j* < *i* − 1,
  - [*zi*−<sup>2</sup> · · · *z*0]<sup>α</sup> = *qi*−<sup>1</sup> − 1.
- Lower bound:
  - *z<sup>j</sup>* = 0 for *j* < *i* − 1,
  - [*xi*−<sup>2</sup> · · · *x*0]<sup>α</sup> = [*yi*−<sup>2</sup> · · · *y*0]<sup>α</sup> = *qi*−<sup>1</sup> − 1.

Separate out the immediate next transition:

$$-2q_{i-1}+2 \leq (rq_{i-1}+sq_i)-w_{i-1}q_{i-1} \leq q_{i-1}-1.$$

Separate out the immediate next transition:

$$-2q_{i-1}+2 \leq (rq_{i-1}+sq_i)-w_{i-1}q_{i-1} \leq q_{i-1}-1.$$

For the upper bound on  $w_{i-1}$  we have

$$w_{i-1}q_{i-1} \le rq_{i-1} + sq_i + 2q_{i-1} - 2$$

$$\le rq_{i-1} + s(d_iq_{i-1} + q_{i-2}) + 2q_{i-1} - 2$$

$$\le (r + sd_i + 2)q_{i-1} + sq_{i-2} - 2.$$

## Proof: main result

Separate out the immediate next transition:

$$-2q_{i-1}+2 \le (rq_{i-1}+sq_i)-w_{i-1}q_{i-1} \le q_{i-1}-1.$$

For the upper bound on *wi*−<sup>1</sup> we have

$$w_{i-1}q_{i-1} \le rq_{i-1} + sq_i + 2q_{i-1} - 2$$

$$\le rq_{i-1} + s(d_iq_{i-1} + q_{i-2}) + 2q_{i-1} - 2$$

$$\le (r + sd_i + 2)q_{i-1} + sq_{i-2} - 2.$$

We analyze this in two cases:

- *s* = 1, and
- *s* ∈ {−1, 0}.

• For s = 1, we have

$$w_{i-1}q_{i-1} \leq (r+d_i+2)q_{i-1}+q_{i-2}-2.$$

• For s = 1, we have

$$w_{i-1}q_{i-1} \le (r+d_i+2)q_{i-1}+q_{i-2}-2.$$

Since  $w_{i-1} = z_{i-1} - (x_{i-1} + y_{i-1})$ , we have that  $w_{i-1} \le d_i$ .

• For s = 1, we have

$$w_{i-1}q_{i-1} \leq (r+d_i+2)q_{i-1}+q_{i-2}-2.$$

Since  $w_{i-1} = z_{i-1} - (x_{i-1} + y_{i-1})$ , we have that  $w_{i-1} \le d_i$ . Hence, for  $r \in \{-1, 0, 1\}$ , we have

$$w_{i-1} \leq r + d_i + 1.$$

## Proof: main result

• For *s* = 1, we have

$$w_{i-1}q_{i-1} \le (r+d_i+2)q_{i-1}+q_{i-2}-2.$$

Since *wi*−<sup>1</sup> = *zi*−<sup>1</sup> − (*xi*−<sup>1</sup> + *yi*−1), we have that *wi*−<sup>1</sup> ≤ *d<sup>i</sup>* . Hence, for *r* ∈ {−1, 0, 1}, we have

$$w_{i-1} \le r + d_i + 1.$$

• For *s* ∈ {−1, 0}, we have

$$w_{i-1}q_{i-1} \le (r + sd_i + 2)q_{i-1} + sq_{i-2} - 2$$
  
 $< (r + sd_i + 2)q_{i-1}$   
 $\implies w_{i-1} \le r + sd_i + 1.$ 

For the lower bound:

$$w_{i-1}q_{i-1} \ge rq_{i-1} + sq_i - q_{i-1} + 1$$

$$\ge rq_{i-1} + sd_iq_{i-1} + sq_{i-2} - q_{i-1} + 1$$

$$\ge (r + sd_i - 1)q_{i-1} + sq_{i-2} + 1$$

$$\implies w_{i-1} \ge r + sd_i - 1.$$

For the lower bound:

$$w_{i-1}q_{i-1} \ge rq_{i-1} + sq_i - q_{i-1} + 1$$

$$\ge rq_{i-1} + sd_iq_{i-1} + sq_{i-2} - q_{i-1} + 1$$

$$\ge (r + sd_i - 1)q_{i-1} + sq_{i-2} + 1$$

$$\implies w_{i-1} \ge r + sd_i - 1.$$

Therefore, we have the following bounds on  $w_{i-1}$ .

$$r + sd_i - 1 \le w_{i-1} \le r + sd_i + 1.$$

## Proof: main result

For the lower bound:

$$w_{i-1}q_{i-1} \ge rq_{i-1} + sq_i - q_{i-1} + 1$$

$$\ge rq_{i-1} + sd_iq_{i-1} + sq_{i-2} - q_{i-1} + 1$$

$$\ge (r + sd_i - 1)q_{i-1} + sq_{i-2} + 1$$

$$\implies w_{i-1} \ge r + sd_i - 1.$$

Therefore, we have the following bounds on *wi*−<sup>1</sup> .

$$r + sd_i - 1 \le w_{i-1} \le r + sd_i + 1.$$

Hence, all transitions are of the form *r* + *sd<sup>i</sup>* − *t* for *t* ∈ {−1, 0, 1}.

Consider transition  $r + sd_i - t$  from state (r, s). Separate out the immediate next transition, we have that

$$\sum_{0 \le j < i-1} q_j w_j + w_{i-1} q_{i-1} = r q_{i-1} + s q_i$$

$$\sum_{0 \le j < i-1} q_j w_j = r q_{i-1} + s q_i - (r + s d_i - t) q_{i-1}$$

$$= s (d_i q_{i-1} + q_{i-2}) - (s d_i - t) q_{i-1}$$

$$= s q_{i-2} + t q_{i-1}.$$

## Proof: main result

Consider transition *r* + *sd<sup>i</sup>* − *t* from state (*r*, *s*). Separate out the immediate next transition, we have that

$$\sum_{0 \le j < i-1} q_j w_j + w_{i-1} q_{i-1} = r q_{i-1} + s q_i$$

$$\sum_{0 \le j < i-1} q_j w_j = r q_{i-1} + s q_i - (r + s d_i - t) q_{i-1}$$

$$= s (d_i q_{i-1} + q_{i-2}) - (s d_i - t) q_{i-1}$$

$$= s q_{i-2} + t q_{i-1}.$$

This gives us the transition function,

$$\delta((r,s), r + sd_i - t) = (s,t)$$
, for all  $r, s, t \in \{-1, 0, 1\}$ .

We implement the adder for the case where  $\boldsymbol{\alpha}$  is a quadratic irrational.

We implement the adder for the case where  $\boldsymbol{\alpha}$  is a quadratic irrational.

Why not for all  $\alpha$ ?

We implement the adder for the case where  $\boldsymbol{\alpha}$  is a quadratic irrational.

### Why not for all $\alpha$ ?

An adder in Walnut reads 3 inputs.

We implement the adder for the case where  $\alpha$  is a quadratic irrational.

### Why not for all $\alpha$ ?

- · An adder in Walnut reads 3 inputs.
- For quadratic irrational  $\alpha$ , the c.f. is ultimately periodic.

## Walnut implementation

We implement the adder for the case where α is a quadratic irrational.

### Why not for all α?

- An adder in Walnut reads 3 inputs.
- For quadratic irrational α, the c.f. is ultimately periodic.

## Example

The Fibonacci numeration system has α = 1/φ<sup>2</sup> = [0; 2, 1], the preperiod 0, 2, and the period 1. The following command generates the required automata.

```
ost fib [0 2] [1];
```

Now we can use the new system in predicates like usual:

```
eval test "?msd_fib <predicate>";
```

## Applications

We apply the developed procedures to several problems in combinatorics on words.

- 1. Repetition threshold for balanced words.
- 2. Critical exponent of rich words.
- 3. Avoiding antisquares in binary words.
- 4. Deciding properties of Lucas words.

#### **BALANCED WORDS**

### Balanced word

A word w over  $\Sigma$  is **balanced** if, for all equal-length pair of factors u, v of w, we have  $||u|_a - |v|_a| \le 1$  for all letters a.

#### **BALANCED WORDS**

#### Balanced word

A word w over  $\Sigma$  is **balanced** if, for all equal-length pair of factors u, v of w, we have  $||u|_a - |v|_a| \le 1$  for all letters a.

### Period

The word w = alfalfa has three periods: 3, 6, and 7. The corresponding exponents are 7/3, 7/6, and 1.

## Balanced words

### Balanced word

A word *w* over Σ is balanced if, for all equal-length pair of factors *u*, *v* of *w*, we have ||*u*|*<sup>a</sup>* − |*v*|*a*| ≤ 1 for all letters *a*.

### Period

The word *w* = alfalfa has three periods: 3, 6, and 7. The corresponding exponents are 7/3, 7/6, and 1.

### Critical exponent

The critical exponent of an infinite word *w*, denoted *E*(*w*), is the supremum of the set of all *e* such that there exists a nonempty factor of *w* with exponent *e*.

#### **BALANCED WORDS**

#### Sturmian words

A Sturmian word, denoted by  $\mathbf{c}_{\alpha}$  is produced as the limit of the sequence of standard words  $\mathbf{s}_n$  defined as follows:

$$s_0 = 0$$
,  $s_1 = 0^{d_1 - 1}1$ ,  $s_n = s_{n-1}^{d_n} s_{n-2}$  for  $n \ge 2$ ,

where  $[d_0,d_1,d_2,\ldots]$  is the continued fraction expansion of  $\alpha$ .

## Balanced words

### Sturmian words

A Sturmian word, denoted by c<sup>α</sup> is produced as the limit of the sequence of *standard words s<sup>n</sup>* defined as follows:

$$s_0 = 0$$
,  $s_1 = 0^{d_1 - 1}$ ,  $s_n = s_{n-1}^{d_n} s_{n-2}$  for  $n \ge 2$ ,

where [*d*0, *d*<sup>1</sup> , *d*2, . . .] is the continued fraction expansion of α.

## Previous work

Rampersad et al. (2018).

- Constructed infinite balanced words x*<sup>k</sup>* over Σ*<sup>k</sup>* for 3 ≤ *k* ≤ 10 using c<sup>α</sup> and a characterization by Hubert.
- Computed *E*(x3) and *E*(x4).
- Proved that x3, x<sup>4</sup> achieve the minimum possible repetition.

## **BALANCED WORDS**

| k  | α                       | c.f.                                     |
|----|-------------------------|------------------------------------------|
| 3  | $\sqrt{2} - 1$          | $[0;\overline{2}]$                       |
| 4  | $1/\varphi^2$           | $[0; 2, \overline{1}]$                   |
| 5  | $\sqrt{2} - 1$          | [0; 2]                                   |
| 6  | $(78 - 2\sqrt{6})/101$  | $[0; 1, 2, 1, 1, \overline{1, 1, 1, 2}]$ |
| 7  | $(63 - \sqrt{10})/107$  | $[0;1,1,3,\overline{1,2,1}]$             |
| 8  | $(23 + \sqrt{2})/31$    | $[0;1,3,1,\overline{2}]$                 |
| 9  | $(23 - \sqrt{2})/31$    | $[0;1,2,3,\overline{2}]$                 |
| 10 | $(109 + \sqrt{13})/138$ | $[0;1,4,2,\overline{3}]$                 |

## Balanced words

| k  | α<br>√                       | c.f.                                                |
|----|------------------------------|-----------------------------------------------------|
| 3  | −<br>2<br>1                  | [0;<br>2]                                           |
| 4  | 1/ϕ2<br>√                    | [0;<br>2,<br>1]                                     |
| 5  | 2<br>−<br>1<br>√             | [0;<br>2]                                           |
| 6  | (78<br>−<br>2<br>6)/101<br>√ | [0;<br>1,<br>2,<br>1,<br>1,<br>1,<br>1,<br>1,<br>2] |
| 7  | −<br>(63<br>10)/107<br>√     | [0;<br>1,<br>1,<br>3,<br>1,<br>2,<br>1]             |
| 8  | (23<br>+<br>2)/31<br>√       | [0;<br>1,<br>3,<br>1,<br>2]                         |
| 9  | (23<br>−<br>2)/31<br>√       | [0;<br>1,<br>2,<br>3,<br>2]                         |
| 10 | (109<br>+<br>13)/138         | [0;<br>1,<br>4,<br>2,<br>3]                         |

## Conjecture (Rampersad et al.)

$$E(\mathbf{x}_k) = \frac{k-2}{k-3}, \text{ for } k \ge 5.$$

We resolve the conjecture for *k* ≤ 8.

#### **BALANCED WORDS**

The words  $\mathbf{x}_k$  are Ostrowski-automatic. To determine the critical exponent:

- Construct a DFAO producing  $\mathbf{x}_k$ .
- Assert with first-order predicates that the maximum possible exponent of a factor in  $\mathbf{x}_k$  is (k-2)/(k-3).

## Balanced words

The words x*<sup>k</sup>* are Ostrowski-automatic. To determine the critical exponent:

- Construct a DFAO producing x*k*.
- Assert with first-order predicates that the maximum possible exponent of a factor in x*<sup>k</sup>* is (*k* − 2)/(*k* − 3).

### Observation

The DFAO are small in size if we do everything in LSD-first notation.

#### **COMMANDS**

We create the numeration system and assert two first-order statements. Example for  $\mathbf{x}_6$ :

#### COMMANDS

We create the numeration system and assert two first-order statements. Example for  $\mathbf{x}_6$ :

1. ost ns6 [0 1 2 1 1] [1 1 1 2];

#### **COMMANDS**

We create the numeration system and assert two first-order statements. Example for  $\mathbf{x}_6$ :

```
1. ost ns6 [0 1 2 1 1] [1 1 1 2];
```

2. There exists a factor that has exponent 4/3.

```
eval CritExp "?lsd_ns6 Ei,p
  (i>=1) & (p>=1) & (Aj (3*j<p) =>
  X6[i+j] = X6[i+j+p])";
```

We create the numeration system and assert two first-order statements. Example for x6:

- 1. ost ns6 [0 1 2 1 1] [1 1 1 2];
- 2. There exists a factor that has exponent 4/3.

```
eval CritExp "?lsd_ns6 Ei,p
 (i>=1) & (p>=1) & (Aj (3*j<p) =>
 X6[i+j] = X6[i+j+p])";
```

3. There does not exist a factor that has exponent greater than 4/3.

```
eval CritExp "?lsd_ns6 Ẽi,p
 (i>=1) & (p>=1) &
 (Aj (3*j<=p) => X6[i+j] = X6[i+j+p])";
```

## Commands

Both predicates produce the true automaton for all 5 ≤ *k* ≤ 8, proving the result.

| k  | States | Memory | Time       |
|----|--------|--------|------------|
| 5  | 24     | 2 GB   | 30 seconds |
| 6  | 210    | 40 GB  | 5 minutes  |
| 7  | 591    | 150 GB | 45 minutes |
| 8  | 781    | 360 GB | 2 hours    |
| 9  | 780    | —      | —          |
| 10 | 1458   | —      | —          |

Table 1: Computational statistics.

## Factors: balanced words

Factors achieving the critical exponent.

- The factor of x<sup>6</sup> = 1203410530214 · · · , x6[7..10] = 0530, has exponent 4/3.
- The factor of x<sup>7</sup> = 2031405216041 · · · , x7[2..6] = 03140, has exponent 5/4.
- The factor of x<sup>8</sup> = 2340526713254 · · · , x8[1..6] = 234052, has exponent 6/5.

#### REPETITIONS IN INFINITE RICH WORDS

### Rich words

- A finite word w is palindrome-rich, or simply rich if it contains
   |w| nonempty distinct palindromic factors.
- An infinite word is *rich* if all of its factors are rich.

#### REPETITIONS IN INFINITE RICH WORDS

#### Rich words

- A finite word w is palindrome-rich, or simply rich if it contains
   |w| nonempty distinct palindromic factors.
- · An infinite word is rich if all of its factors are rich.

### **Examples**

- The word **00010110** is rich contains 8 distinct nonempty palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.
- The word **00101100** is not rich only 7 distinct palindromes.

## Repetitions in infinite rich words

### Rich words

- A finite word *w* is palindrome-rich, or simply *rich* if it contains |*w*| nonempty distinct palindromic factors.
- An infinite word is *rich* if all of its factors are rich.

## Examples

- The word 00010110 is rich contains 8 distinct nonempty palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.
- The word 00101100 is not rich only 7 distinct palindromes.

## Problem

What is the repetition threshold for infinite rich words over a *k*-letter alphabet?

## RICH WORDS

Known results

#### **RICH WORDS**

#### Known results

 Pelantová and Starosta (2013) showed that every infinite rich word contains a square, implying that the repetition threshold is greater than 2.

#### **RICH WORDS**

#### Known results

- Pelantová and Starosta (2013) showed that every infinite rich word contains a square, implying that the repetition threshold is greater than 2.
- Vesti gave upper and lower bounds on the length of the longest square-free rich words (2017). He also proposed the open problem of determining the repetition threshold.

## Rich words

### Known results

- Pelantová and Starosta (2013) showed that every infinite rich word contains a square, implying that the repetition threshold is greater than 2.
- Vesti gave upper and lower bounds on the length of the longest square-free rich words (2017). He also proposed the open problem of determining the repetition threshold.

## Our contributions

- We make the first progress on Vesti's problem by constructing a binary word that achieves the repetition threshold.
- Our approach is computation-based and utilizes the decision procedures we implemented in Walnut.

### **CONSTRUCTING THE WORD**

# Morphisms

$$\phi: \quad 0 \mapsto 01 \qquad \tau: \quad 0 \mapsto 0$$

$$1 \mapsto 02 \qquad \qquad 1 \mapsto 01$$

$$2 \mapsto 022 \qquad \qquad 2 \mapsto 011$$

#### **CONSTRUCTING THE WORD**

### Morphisms

$$\phi: \quad 0 \mapsto 01 \qquad \tau: \quad 0 \mapsto 0$$

$$1 \mapsto 02 \qquad \qquad 1 \mapsto 01$$

$$2 \mapsto 022 \qquad \qquad 2 \mapsto 011$$

#### **Theorem**

The infinite word  $\mathbf{r} = \tau(\phi^{\omega}(0)) = 00100110010 \cdots$  is rich, and has the critical exponent  $2 + \frac{\sqrt{2}}{2}$ .

## Constructing the word

### Morphisms

$$\phi: \quad 0 \mapsto 01 \qquad \tau: \quad 0 \mapsto 0$$

$$1 \mapsto 02 \qquad \qquad 1 \mapsto 01$$

$$2 \mapsto 022 \qquad \qquad 2 \mapsto 011$$

### Theorem

The infinite word r = τ (φ <sup>ω</sup>(0)) = 00100110010 · · · is rich, and has the critical exponent 2 + √ .

Remark: Currie et al. have proved that our word achieves the repetition threshold.

### **CONSTRUCTING THE AUTOMATON**

### Observation

The lengths  $L_i = |\tau(\phi^i(0))|$  follow the recurrence relation:

$$L_0 = 1$$
,  $L_1 = 3$ , and  $L_i = 2L_{i-1} + L_{i-2}$  for all  $i \ge 2$ .

### **CONSTRUCTING THE AUTOMATON**

### Observation

The lengths  $L_i = |\tau(\phi^i(0))|$  follow the recurrence relation:  $L_0 = 1$ ,  $L_1 = 3$ , and  $L_i = 2L_{i-1} + L_{i-2}$  for all  $i \ge 2$ .

The word  $\mathbf{r}$  might be Pell-automatic.

## Constructing The Automaton

### Observation

The lengths *L<sup>i</sup>* = |τ (φ *i* (0))| follow the recurrence relation: *L*<sup>0</sup> = 1, *L*<sup>1</sup> = 3, and *L<sup>i</sup>* = 2*Li*−<sup>1</sup> + *Li*−<sup>2</sup> for all *i* ≥ 2.

The word r might be Pell-automatic.

- We require an automaton producing the word r for Walnut to understand predicates involving r.
- We create the adder automaton using the following command: ost pell [0] [2];

### CONSTRUCTING THE DFAO

 We construct the DFAO producing the word r using the L\* algorithm by Dana Angluin (1987).

#### CONSTRUCTING THE DFAO

- We construct the DFAO producing the word r using the L\* algorithm by Dana Angluin (1987).
- An induction based proof verifies that this DFAO produces the same word as  $\tau(\phi^{\omega}(0))$ .

## Constructing the DFAO

- We construct the DFAO producing the word r using the L\* algorithm by Dana Angluin (1987).
- An induction based proof verifies that this DFAO produces the same word as τ (φ <sup>ω</sup>(0)).

Figure 4: Automaton for the infinite word r.

## Fundamental predicates

Length-*n* factors of R starting at indices *i* and *j* are equal.

FactorEq
$$(i, j, n)$$
  
 $\forall k \ (k < n) \implies R[i + k] = R[j + k]$ 

Length-*n* factor of R starting at index *i* is a palindrome.

Palindrome
$$(i, n)$$
  
 $\forall j \ \forall k \ (k < n) \implies \mathsf{R}[i + k] = \mathsf{R}[n - 1 - k]$ 

The word R[*i*..*i* + *m* − 1] occurs in the word R[*j*..*j* + *n* − 1].

Occurs
$$(i, j, m, n)$$
  
 $(m \le n) \land (\exists k (k + m \le n) \land \mathsf{FactorEq}(i, j + k, m))$ 

## Fundamental predicates

Length-*n* factors of R starting at indices *i* and *j* are equal.

FactorEq
$$(i, j, n)$$
 67 states  $\forall k \ (k < n) \implies R[i + k] = R[j + k]$ 

Length-*n* factor of R starting at index *i* is a palindrome.

Palindrome
$$(i, n)$$
 27 states  $\forall j \ \forall k \ (k < n) \implies R[i + k] = R[n - 1 - k]$ 

The word R[*i*..*i* + *m* − 1] occurs in the word R[*j*..*j* + *n* − 1].

Occurs
$$(i, j, m, n)$$
 1715 states  $(m \le n) \land (\exists k \ (k + m \le n) \land \mathsf{FactorEq}(i, j + k, m))$ 

#### VERIFYING RICHNESS

#### **Fact**

An infinite word is rich if and only if all its factors are rich. We could also look at only the prefixes instead of all factors.

### Fact

An infinite word is rich if and only if all its factors are rich. We could also look at only the prefixes instead of all factors.

### Theorem

(Glen et al.) A finite word *w* is rich if and only if every prefix of *w* has a unioccurrent palindromic suffix.

Figure 5: Constructing the predicate RichFactor(*i*, *n*).

RichFactor(*i*, *n*):

Figure 5: Constructing the predicate RichFactor(*i*, *n*).

RichFactor(*i*, *n*): ∀*m*,(1 ≤ *m* < *n*) =⇒ (∃*j*,(*i* ≤ *j* < *i* + *m*)∧

Figure 5: Constructing the predicate RichFactor(*i*, *n*).

RichFactor
$$(i, n)$$
:  $\forall m, (1 \le m < n) \implies (\exists j, (i \le j < i + m) \land Palindrome $(j, i + m - j)$$ 

Figure 5: Constructing the predicate RichFactor(*i*, *n*).

RichFactor
$$(i, n)$$
:  $\forall m, (1 \le m < n) \implies (\exists j, (i \le j < i + m) \land$   
Palindrome $(j, i + m - j) \land \neg$ Occurs $(j, i, i + m - j, m - 1))$ 

To determine if r is rich, we check if all its prefixes are rich.

## R\_is\_Rich

∀*n* RichFactor(0, *n*).

- In Walnut, this predicate evaluates to true.
- Conclusion The infinite word r is rich.

### CRITICAL EXPONENT

### Problem

It is difficult to write a first-order predicate to determine the critical exponent because it is an irrational number.

#### CRITICAL EXPONENT

### Problem

It is difficult to write a first-order predicate to determine the critical exponent because it is an irrational number.

#### Solution

Compute the critical exponent as the limit of a monotonic expression for exponents.

## Critical exponent

### Problem

It is difficult to write a first-order predicate to determine the critical exponent because it is an irrational number.

## Solution

Compute the critical exponent as the limit of a monotonic expression for exponents.

## Overview

- Compute periods of high powers (≥ 5/2).
- Compute the maximal lengths associated with the high-power periods above.

## Critical exponent

### Computing the critical exponent

First, compute periods *p* such that the word r has factors with period *p* and exponent > 5/2.

## HighPowerPeriods(*p*)

$$(p \ge 1) \land (\exists i \forall j \ (2j \le 3p) \implies R[i+j] = R[i+j+p]).$$

Figure 6: Automaton for the predicate HighPowerPeriods.

#### CRITICAL EXPONENT

Compute pairs (n, p) such that  $\mathbf{r}$  has a factor of length n + p with period p, which cannot be extended with the same period.

## Critical exponent

Compute pairs (*n*, *p*) such that r has a factor of length *n* + *p* with period *p*, which cannot be extended with the same period.

MaximalReps
$$(n,p)$$
 17 states  $\exists i (\forall j (j < n) \implies R[i+j] = R[i+j+p]) \land (R[i+n] \neq R[i+n+p]).$ 

Compute pairs (*n*, *p*) where *p* satisfies HighPowerPeriods and *n* + *p* is the longest length of any factor with period *p*.

```
HighestPowers(n, p)
 HighPowerPeriods(p)∧
 MaximalReps(n, p)∧
 (∀m MaximalReps(m, p) =⇒ m ≤ n).
```

### CRITICAL EXPONENT

Figure 7: Automaton for the predicate HighestPowers.

Figure 7: Automaton for the predicate HighestPowers.

This automaton accepts pairs (*n*, *p*) of the following formats:

- 1. 0 <sup>∗</sup> 2 <sup>0</sup> <sup>2</sup> <sup>0</sup> <sup>2</sup> <sup>0</sup> <sup>∗</sup> ,
- 2. <sup>∗</sup> <sup>0</sup> <sup>2</sup> <sup>0</sup> <sup>2</sup> <sup>0</sup> <sup>∗</sup> .

## Critical exponent

• Case 1: 0 <sup>∗</sup> 2 1 <sup>0</sup> 1 <sup>2</sup> <sup>0</sup> <sup>2</sup> <sup>0</sup> <sup>∗</sup> , corresponds to:

$$n = 2 \sum_{1 \le i \le k} P_{2i} = P_{2k+1} - 1, \quad p = P_{2k} + P_{2k-1}$$

• Case 2: <sup>∗</sup> 2 <sup>0</sup> <sup>2</sup> <sup>0</sup> <sup>2</sup> <sup>0</sup> <sup>∗</sup> , corresponds to:

$$n = 1 + 2 \sum_{1 \le i \le k} P_{2i+1} = P_{2k+2} - 1, \quad p = P_{2k+1} + P_{2k}$$

#### **CRITICAL EXPONENT**

Substituting m = 2k - 1 in case 1, and m = 2k in case 2, we notice that the expressions for the exponent coincide:

#### CRITICAL EXPONENT

Substituting m = 2k - 1 in case 1, and m = 2k in case 2, we notice that the expressions for the exponent coincide:

$$e = \frac{P_{m+2} + P_{m+1} + P_m - 1}{P_{m+1} + P_m}$$
$$= 2 + \frac{P_{m+1} - 1}{P_{m+1} + P_m}.$$

## Critical exponent

Substituting *m* = 2*k* − 1 in case 1, and *m* = 2*k* in case 2, we notice that the expressions for the exponent coincide:

$$e = \frac{P_{m+2} + P_{m+1} + P_m - 1}{P_{m+1} + P_m}$$
$$= 2 + \frac{P_{m+1} - 1}{P_{m+1} + P_m}.$$

This expression is increasing with *m*, and tends to 2 + √ 2/2 as *m* → ∞. Thus, the critical exponent,

$$E(\mathbf{r}) = 2 + \frac{\sqrt{2}}{2}.$$

### ANTISQUARE AVOIDANCE

### Definition

Antisquare: a finite word xx' where x' is the binary complement of x.

### ANTISQUARE AVOIDANCE

### Definition

Antisquare: a finite word xx' where x' is the binary complement of x.

• Example: 00101101.

## Antisquare avoidance

## Definition

Antisquare: a finite word *xx*<sup>0</sup> where *x* 0 is the binary complement of *x*.

- Example: 00101101.
- Meaningful only for the binary alphabet.

### Contribution

We construct an infinite binary word that avoids as many antisquares as possible and has a small critical exponent.

### **CONSTRUCTION**

## Morphisms

 $\varphi$ :  $0 \mapsto 001$   $\tau$ :  $0 \mapsto 0001$   $1 \mapsto 01$ ,  $1 \mapsto 01$ .

## Construction

### Morphisms

$$\varphi \colon \quad 0 \mapsto 001 \qquad \quad \tau \colon \quad 0 \mapsto 0001 \\ 1 \mapsto 01, \qquad \qquad 1 \mapsto 01.$$

### Claim

The infinite word w = τ (ϕ <sup>ω</sup>(0)) does not have antisquares other than 01 and 10, and has a small critical exponent.

## Construction

Fibonacci automaton producing the word.

Figure 8: DFAO computing the infinite word w avoiding antisquares.

#### ABSENCE OF ANTISQUARES

The word w does not contain antisquares other than 01 and 10.

## **AntisqLengths**(p)

$$(p >= 1) \land (\forall (j < p) W[i+j] \neq W[i+j+p]).$$

#### ABSENCE OF ANTISQUARES

The word w does not contain antisquares other than 01 and 10.

### **AntisqLengths**(p)

$$(p >= 1) \land (\forall (j < p) W[i + j] \neq W[i + j + p]).$$

· AntisqLengths accepts only 1 as the input

#### **ABSENCE OF ANTISQUARES**

The word w does not contain antisquares other than 01 and 10.

### **AntisqLengths**(p)

$$(p >= 1) \land (\forall (j < p) W[i + j] \neq W[i + j + p]).$$

AntisqLengths accepts only 1 as the input
 ⇒ only antisquares: 01 and 10.

## Absence of antisquares

The word w does not contain antisquares other than 01 and 10.

## AntisqLengths(*p*)

$$(p >= 1) \land (\forall (j < p) W[i + j] \neq W[i + j + p]).$$

- AntisqLengths accepts only 1 as the input ⇒ only antisquares: 01 and 10.
- *E*(w) = 2 + φ. Computed using Walnut. We claim that this is the repetition threshold for infinite binary words avoiding antisquares of length > 2.

1. Implementing the 4-input adder that also reads the partial quotients in parallel.

- 1. Implementing the 4-input adder that also reads the partial quotients in parallel.
- 2. Generalizing the procedures to higher-order numeration systems.

$$q_i=q_{i-1}+q_{i-2}$$
 (Fibonacci)  $q_i=aq_{i-1}+q_{i-2}$  (Ostrowski)  $q_i=\sum_{i-n< i< i}a_jq_j$  (Higher-order generalized)

- 1. Implementing the 4-input adder that also reads the partial quotients in parallel.
- 2. Generalizing the procedures to higher-order numeration systems.

$$q_i = q_{i-1} + q_{i-2}$$
 (Fibonacci)  
 $q_i = aq_{i-1} + q_{i-2}$  (Ostrowski)  
 $q_i = \sum_{i-n < j < i} a_j q_j$  (Higher-order generalized)

3. An easier way to resolve the repetition threshold conjecture for balanced words. New ideas by Pelantová et al. regarding complementary symmetric Rote words.

## Further directions

- 1. Implementing the 4-input adder that also reads the partial quotients in parallel.
- 2. Generalizing the procedures to higher-order numeration systems.

$$q_i = q_{i-1} + q_{i-2}$$
 (Fibonacci)  
 $q_i = aq_{i-1} + q_{i-2}$  (Ostrowski)  
 $q_i = \sum_{i-n \le j < i} a_j q_j$  (Higher-order generalized)

- 3. An easier way to resolve the repetition threshold conjecture for balanced words. New ideas by Pelantová et al. regarding complementary symmetric Rote words.
- 4. Construct infinite rich words over larger alphabets that achieve the repetition threshold.