## ATTI ACCADEMIA NAZIONALE DEI LINCEI

### CLASSE SCIENZE FISICHE MATEMATICHE NATURALI

# RENDICONTI

## Corrado Böhm, Giovanna Sontacchi

# On the existence of cycles of given length in integer sequences like xn+1 = xn/2 if x<sup>n</sup> even, and

$$x_{n+1} = 3x_n + 1$$

Atti della Accademia Nazionale dei Lincei. Classe di Scienze Fisiche, Matematiche e Naturali. Rendiconti, Serie 8, Vol. 64 (1978), n.3, p. 260–264. Accademia Nazionale dei Lincei

<[http://www.bdim.eu/item?id=RLINA\\_1978\\_8\\_64\\_3\\_260\\_0](http://www.bdim.eu/item?id=RLINA_1978_8_64_3_260_0)>

L'utilizzo e la stampa di questo documento digitale è consentito liberamente per motivi di ricerca e studio. Non è consentito l'utilizzo dello stesso per motivi commerciali. Tutte le copie di questo documento devono riportare questo avvertimento.

**Teoria dei numeri. —** *On the existence of cycles of given length in integer sequences like xn+1* = *x j <sup>2</sup> if xn even, and xn+1* = 3 *xn* + 1 *otherwise* **<\*>.** Nota di C o r r a d o B ö h m e G io v a n n a S o n t a c c h i , presentata <\*\*> dal Corrisp. B. De F i n e t t i .

**RIASSUNTO.** — Fino ad ora non **è** stato possibile provare la validità della seguente nota congettura: dato un qualsiasi intero positivo *x0,* la sequenza relativa ad esso definita nel titolo contiene il valore i. Un primo passo in direzione della dimostrazione della validità della congettura potrebbe consistere nello stabilire che non esiste nessun ciclo eccetto 1,4,2,1,... . Nella prima parte gli autori forniscono una procedura effettiva per decidere se esistono cicli di lunghezza data relativamente alle sequenze di razionali così definite: *xn+1 — axn-\~ b* se *p (xn)* **è** vera, *xn+1* = *cxn* + *d* altrimenti, dove *xQìa , b , c , d* sono razionali e *p* **è** un predicato ricorsivo. In particolare, riguardo alla congettura, propongono una nuova formulazione, più generale, e derivano, nella seconda parte, una limitazione sul valore assoluto dei termini appartenenti ad un ciclo di lunghezza data.

#### I n tr o d u c t io n

A conjecture, erroneously attributed to S. Ulam [6], says that, starting from any positive integer *x 0* and computing the integer sequence

$$x_{n+1} = \begin{cases} x_n/2 & \text{if } x_n \text{ even} \\ 3x_n + 1 & \text{if } x_n \text{ odd} \end{cases}$$

there exists an integer *I* such that *Xi* = I .

The conjecture has been verified for some millions integers [i], [3], but, to o u r! knowledge, nobody settled it up to the present.

The content of the conjecture may be also presented in a number of other ways [2], [4].

The conjecture circulated among computer scientists some years ago as a hard statement to prove by some induction arguments inside fixed point theory of recursive functions. It would be interesting to see how much number theory is relevant to that statement.

An algebraic version of the conjecture is: any positive integer *p* is obtainable starting from 1 and applying a finite numbers of times the unary operators *\ x .2 x* and *Xx .( x* — i)/3. Similar results for slightly different operators have been found [5], but the conjecture remained unproved.

<sup>(\*)</sup> This research was supported by «Centro Linceo Interdisciplinare di Scienze Matematiche e loro Applicazioni » and by CNR.

<sup>(\*\*)</sup> Nella seduta dell'u marzo 1978.

The Authors' research followed two directions:

- i) W hat can be proved by splitting the conjecture in two parts and focusing only one part of it.
- ii) How should the conjecture be modified if we change the basic domain from the set of positives P to the full set Z of integers.

Relatively to i) we notice that the conjecture is equivalent to the simultaneous verifying of two conditions for every initial value of *x 0 :*

- I) The only positive cyclic sequence is 1, 4, 2, 1 , • .
- II) Every sequence is bounded.

Relatively to ii) we rem ark that taking into account zero and negative numbers some more cyclic sequences occur:

$$0,0,0,\cdots$$
 $-1,-2,-4,-1,\cdots$ 
 $-5,-14,-7,-20,-10,-5,\cdots$ 
 $-17,-50,-25,-74,-37,-110,-55,-164,-82$ 
 $-41,-122,-61,-182,-91,-272,-136,$ 
 $-68,-34,-17,\cdots$ 

The Authors think that the conjecture should be consequently modified into:

- T) No cycle occurs for *x 0* < 272 and *x 0* > 4.
- II') Every sequence is bounded in absolute value.

The fact that by the natural generalization from P to Z automatically the joined sequence (for *x 0* > o)

$$x_{n+1} = x_n/2$$
 if  $x_n$  even and  $x_{n+1} = 3 x_n - 1$  otherwise

comes into consideration, suggested us a further generalization, even by limiting us to consider property I or I' only.

We limited us therefore to study the sequences of rational numbers (1) (the set of which is denoted by Q) defined by

(o) 
$$x_{n+1} = ax_n + b$$
 if  $p(x_n)$  is true and  $x_{n+1} = cx_n + d$  otherwise where  $p$  is any recursive predicate, and  $x_0$ ,  $a$ ,  $b$ ,  $c$ ,  $d \in \mathbf{Q}$ .

<sup>(1)</sup> The extension from Q to R could also be taken into account by applying to the intuitionistic theory of real numbers without losing the constructive character (as remarked by W. Gross).

In order to acquire a better insight of the conjecture I or I', we present here a constructive result about the existence of cycles of given length in the original sequence deduced almost exclusively from the study of (o). It is to be hoped that further results could be achieved by a more profound usage of number theory.

I – Let us consider the class L of the functions from Q to Q which contains all and only the functions l(x) thus defined:

$$l(x) = \begin{cases} f(x) = ax + b & \text{if } p(x) \text{ is true} \\ g(x) = cx + d & \text{otherwise} \end{cases}$$

where a, b, c, d are rationals and p is any recursive predicate.

Once  $n \in \mathbf{P}$  has been fixed, it is possible to determine in correspondence to each  $l \in \mathbf{L}$ , the set  $\{l_j(x)\}_{1 \leq j \leq 2^n}$  of all the functions defined by the application, iterated n times, of f and g (we have, obviously, for each  $l \in \mathbf{L}$ ,  $l^n(x) \in \{l_j(x)\}_{1 \leq j \leq 2^n}$ ).

For the generic composition of f and g, the following is valid:

PROPOSITION 1.  $\forall x \in \mathbf{Q} \text{ and } \forall (n_0, n_1, \dots, n_m) \in \mathbf{N}^{m+1}(\mathbf{N} = \text{set of naturals})$  we have:

$$f^{n_m} g f^{n_{m-1}} g \cdots f^{n_1} g f^{n_0} (x) =$$

$$c^m a^{n-m} x + b \frac{a^{n_m} - 1}{a - 1} + \sum_{i=1}^m a^{i-j} c^{m-j} \left( bc \frac{a^{n_{j-1}} - 1}{a - 1} + d \right)$$

where

$$n=m+\sum_{j=0}^m n_j.$$

(the proof by induction on m is substantially obvious).

From the preceding definitions and from Proposition 1 it then follows:

PROPOSITION 2.  $\forall l_j \in \{l_j\}_{1 \leq j \leq 2^n}$ ,  $\exists ! x \in \mathbf{Q}$ , such that  $l_j(x) = x$ ; therefore  $\forall n \in \mathbf{P}$  and  $\forall l \in \mathbf{L}$ , there exists at most  $2^n$  rationals such that  $l^n(x) = x$ .

PROPOSITION 3.  $\forall x \in \mathbf{Q}$ ,  $\forall l \in \mathbf{L}$  and  $\forall n \in \mathbf{P}$ , if  $l^n(x) = x$  we have  $p_1 < x < p_2$ , where  $p_1$  and  $p_2$  are elements of  $\mathbf{Q}$  depending from a, b, c, d, n (2).

From the preceding propositions we obtain:

- I) an effective procedure is given to construct the rationals which can belong to cycles of a defined length for a fixed  $l \in L$ ;
- (2) The explicit dependence of  $p_1$  and  $p_2$  from a, b, c, d, n is here omitted, while in the particular case of the sequence of the title will expressed in the Proposition 6.

- ll) since the overmentioned rationals are in finite number (at most 2<sup>n</sup>), it is possible to proceed to an effective test of their belonging to such cycles;
- III) the absolute value of such rationals is bounded.

The Proposition 3 (and, consequently, observation III) achieves a particularly simple form when a, c > 0. In fact, if we consider the interval  $\left(\min\left\{\frac{b}{1-a}, \frac{d}{1-c}\right\}, \max\left\{\frac{b}{1-a}, \frac{d}{1-c}\right\}\right)$ , it is possible to prove that if a, c > 1 or a, c < 1 the rationals belonging to a cycle are necessarily internal to it while if a > 1 and c < 1 are external to it.

2 – Let us now particularize what has been observed with respect to the generic  $l \in \mathbf{L}$  to the case of the function u from  $\mathbf{Z}$  to  $\mathbf{Z}$  so defined:

$$u(x) = \begin{cases} x/2 & \text{if } x \text{ is even} \\ (3x+1)/2 & \text{otherwise} \end{cases}$$

(it is to be noticed that it is equivalent to consider the function u or the sequence of the conjecture). If in Proposition I f(x) = x/2 and g(x) = (3x + 1)/2, we obtain for the function u the following formula of iteration:

PROPOSITION 4.  $\forall x \in \mathbf{Z}$  and  $\forall (n_0, n_1, \dots, n_m) \in \mathbf{N}^{m+1}$  we have:

$$u^{n}(x) = \frac{3^{m}x + \sum_{k=0}^{m-1} 3^{m-k-1} 2^{v_{k}}}{2^{n}}$$

where

$$v_i = i + \sum_{j=0}^i n_j$$
 and  $n = v_m$ .

The following is also valid:

PROPOSITION 5.  $\forall x \in \mathbf{Z}$  we have:  $\exists n \in \mathbf{P} \mid u^n(x) = x \text{ if and only if}$   $\exists \langle v_0, v_1, \cdots, v_m \rangle \in \mathbf{N}^{m+1} \quad \text{with} \quad v_{i-1} < v_i \quad \text{for} \quad \mathbf{I} \leq i < m \quad \text{and} \quad v_m = n$  such that

$$x = \frac{\sum_{k=0}^{m-1} 3^{m-k-1} 2^{v_k}}{2^n - 3^m}.$$

**Proof.** It may be observed firstly that f(x) is an integer only if x is even and g(x) is an integer only when x is odd: thus if an alternance of f and g gives an integer (in our case the integer x into itself) then this is precisely that alternance envisaged by the function u. Now if x belongs to a cycle it is

necessarily of the form (\*) (for Proposition 4) and, viceversa, if # is a integer of the form (\* ) it presents, with respect to the iterated application of *u i* exactly that alternance of / and *g* that is implicitly defined by the formula (\*).

It may be observed that the Proposition 5 constitutes an effective refinement of Proposition 2, since it enables the search for integers belonging to a cycle of length *n* (or a submultiple of *n)* to be brought back to the search for integers in the set of the *2n* rationals of the form (\*), corresponding to the 2n functions *Uj* defined in analogy to the functions / . It is moreover possible to find a simple limitation on the absolute value of the integers belonging to cycles of fixed length. The following in fact is valid:

Proposition 6. *Mxe* Z | *un (x)* = *x we have* | *x* | < *3n* .

m—1 *Proof.* From Proposition 5 it follows *\x* | < 2 *2°k* where the *vi* satisfy the usual conditions. Then we have:

$$|x| \le \sum_{k=0}^{m-1} 3^{m-k-1} 2^{n-m-k} = 2^{n-m} (3^m - 2^m) < 3^n$$

Finally let U *= { x e* Z I *In e* P : *un (x)* =1}; it is possible by analogy with Proposition 5 to prove:

Proposition 7. *\/x e* Z *we have\ x e* U *if and only if*

**3 (^0 >** *vi* **> • • \* >** *vm) e***<sup>N</sup> m-1** *with < Vi for* **1** *< i < m such that*

$$(**) x = \frac{2^{v_m} - \sum_{k=0}^{m-1} 3^{m-k-1} 2^{v_k}}{3^m}.$$

The verification of former U lam ^ conjecture can thus be brought back to tike proof that each natural can be expressed in the form (\*\*).

In particular the naturals 1 , 4 X1 + 1 = 5, 4X5 + 1 = 21, 4X21 + 4-1=85 etc., verify, for example, the condition envisaged by the conjecture, since it is possible to write them in the form *(2*2p— i)/3.

#### References

- [1] N. **Adaci** *On Smia's Problem* (in Japanese).
- [2] J. **H. CONWAY** (1972) *Unpredictable iterations.* Proceedings of the 1972 Number Theory Conference. University of Colorado.
- [3] R. **Dunn** (1973) *On Ulam's Problem.* University of Colorado. Report CU-CS-oi 1-73.
- [4] C. J. **Everett** (1977) *Iteration of the Number-Theoretic Function f (2 n) n, f ( 2 n* + 1) = 3 *n* + 2, *«* Advances in Matematics », *25.* Los Alamos, New Mexico.
- [5] D.M. **JACKSON** (1973) Private communication. University of Waterloo.
- **[6] S. Ulam** (1975) Private communication. University of Colorado.