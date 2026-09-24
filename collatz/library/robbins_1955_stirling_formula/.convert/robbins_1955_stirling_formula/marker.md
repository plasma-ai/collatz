A Remark on Stirling's Formula

Author(s): Herbert Robbins

Source: The American Mathematical Monthly , Jan., 1955, Vol. 62, No. 1 (Jan., 1955), pp.

26-29

Published by: Taylor & Francis, Ltd. on behalf of the Mathematical Association of

America

Stable URL:<https://www.jstor.org/stable/2308012>

JSTOR is a not-for-profit service that helps scholars, researchers, and students discover, use, and build upon a wide range of content in a trusted digital archive. We use information technology and tools to increase productivity and facilitate new forms of scholarship. For more information about JSTOR, please contact support@jstor.org.

Your use of the JSTOR archive indicates your acceptance of the Terms & Conditions of Use, available at https://about.jstor.org/terms

Taylor & Francis, Ltd. and Mathematical Association of America are collaborating with JSTOR to digitize, preserve and extend access to The American Mathematical Monthly

## MATHEMATICAL NOTES

EDITED BY F. A. FICKEN, University of Tennessee

Material for this department should be sent to F. A. Ficken, University of Tennessee, Knoxville 16, Tenn.

## A REMARK ON STIRLING'S FORMULA

HERBERT ROBBINS, Columbia University

We shall prove Stirling's formula by showing that for  $n = 1, 2, \cdots$ 

(1) 
$$n! = \sqrt{2\pi} n^{n+1/2} e^{-n} \cdot e^{r_n}$$

where  $r_n$  satisfies the double inequality

$$\frac{1}{12n+1} < r_n < \frac{1}{12n} .$$

The usual textbook proofs replace the first inequality in (2) by the weaker inequality

$$0 < r_n$$

or

$$\frac{1}{12n+6} < r_n.$$

Proof. Let

$$S_n = \log (n!) = \sum_{n=1}^{n-1} \log (p+1)$$

and write

$$\log (p+1) = A_p + b_p - \epsilon_p$$

where

$$A_{p} = \int_{p}^{p+1} \log x \, dx, \ b_{p} = \frac{1}{2} [\log (p+1) - \log p],$$

$$\epsilon_{p} = \int_{p}^{p+1} \log x \, dx - \frac{1}{2} [\log (p+1) + \log p].$$

The partition (3) of log (p+1), regarded as the area of a rectangle with base (p, p+1) and height log (p+1), into a curvilinear area, a triangle, and a small sliver\* is suggested by the geometry of the curve  $y = \log x$ . Then

<sup>\*</sup> Taken from G. Darmois, Statistique Mathématique, Paris, 1928, pp. 315-317. The only novelty of the present note is the inequality (7) which permits the first part of the estimate (2).

$$S_n = \sum_{p=1}^{n-1} (A_p + b_p - \epsilon_p) = \int_1^n \log x \, dx + \frac{1}{2} \log n - \sum_{p=1}^{n-1} \epsilon_p.$$

Since  $\int \log x \, dx = x \log x - x$  we can write

(4) 
$$S_n = (n + \frac{1}{2}) \log n - n + 1 - \sum_{n=1}^{n-1} \epsilon_p,$$

where

$$\epsilon_p = \frac{2p+1}{2}\log\left(\frac{p+1}{p}\right) - 1.$$

Using the well known series

$$\log\left(\frac{1+x}{1-x}\right) = 2\left(x + \frac{x^3}{3} + \frac{x^5}{5} + \cdots\right)$$

valid for |x| < 1, and setting  $x = (2p+1)^{-1}$ , so that (1+x)/(1-x) = (p+1)/p, we find that

(5) 
$$\epsilon_p = \frac{1}{3(2p+1)^2} + \frac{1}{5(2p+1)^4} + \frac{1}{7(2p+1)^6} + \cdots$$

We can therefore bound  $\epsilon_p$  above and below:

(6) 
$$\epsilon_{p} < \frac{1}{3(2p+1)^{2}} \left\{ 1 + \frac{1}{(2p+1)^{2}} + \frac{1}{(2p+1)^{4}} + \cdots \right\}$$

$$= \frac{1}{3(2p+1)^{2}} \cdot \frac{1}{1 - \frac{1}{(2p+1)^{2}}} = \frac{1}{12} \left( \frac{1}{p} - \frac{1}{p+1} \right),$$

(7) 
$$\epsilon_{p} > \frac{1}{3(2p+1)^{2}} \left\{ 1 + \frac{1}{3(2p+1)^{2}} + \frac{1}{[3(2p+1)^{2}]^{2}} + \cdots \right\}$$

$$= \frac{1}{3(2p+1)^{2}} \cdot \frac{1}{1 - \frac{1}{3(2p+1)^{2}}} > \frac{1}{12} \left( \frac{1}{p+\frac{1}{12}} - \frac{1}{p+1+\frac{1}{12}} \right).$$

Now define

(8) 
$$B = \sum_{n=1}^{\infty} \epsilon_{p}, \qquad r_{n} = \sum_{n=n}^{\infty} \epsilon_{p},$$

where from (6) and (7) we have

(9) 
$$\frac{1}{13} < B < \frac{1}{12}$$

Then we can write (4) in the form

$$S_n = (n + \frac{1}{2}) \log n - n + 1 - B + r_n$$

or, setting  $C = e^{1-B}$ , as

$$n! = C \cdot n^{n+1/2} e^{-n} \cdot e^{r_n}.$$

where  $r_n$  is defined by (8),  $\epsilon_p$  by (5), and from (6) and (7) we have

$$\frac{1}{12n+1} < r_n < \frac{1}{12n}.$$

The constant C, known from (9) to lie between  $e^{11/12}$  and  $e^{12/13}$ , may be shown by one of the usual methods to have the value  $\sqrt{2\pi}$ . This completes the proof.

The preceding derivation was motivated by the geometrically suggestive partition (3). The editor has pointed out that the inequalities (6) and (7) permit the following brief proof\* of (2). Let

$$u_n = n! n^{-(n+1/2)} e^n$$
.

Then the series

$$\log\left(1+\frac{1}{n}\right)^{n+1/2}=1+\frac{1}{3(2n+1)^2}+\frac{1}{5(2n+1)^4}+\cdots$$

together with (6) and (7) yield the inequalities

$$\exp\left\{\frac{1}{12}\left(\frac{1}{n+\frac{1}{12}} - \frac{1}{n+1+\frac{1}{12}}\right)\right\} < \frac{u_n}{u_{n+1}} = e^{-1}\left(1+\frac{1}{n}\right)^{n+1/2}$$

$$< \exp\left\{\frac{1}{12}\left(\frac{1}{n} - \frac{1}{n+1}\right)\right\}.$$

Hence

$$v_n = u_n e^{-1/12n}$$

increases and

$$w_n = u_n e^{-1/(12n+1)}$$

decreases, while

$$v_n < w_n = v_n e^{1/12n(12n+1)}$$
.

Since

$$v_1 = e^{11/12}, \quad w_1 = e^{12/13}$$

<sup>\*</sup> A modification of that attributed to Cesàro by A. Fisher, Mathematical theory of probabilities, New York, 1936, pp. 93-95.

it follows that

$$v_n \to C$$
,  $w_n \to C$ ,  $v_n < C < w_n$ ,  $e^{11/12} < C < e^{12/13}$ .

Thus

$$u_n = Ce^{r_n}$$

where rn satisfies (2).

## ON RESTRICTED FUNCTIONS

BURNETT MEYER, University of Arizona

 Let f(x) be a real function of a real variable defined on a set E. Let P be a point property of f. The functionf is said to be peculiar with respect to the prop erty P if there exists a partition of E into two subsets, E1 and E2, each every where dense in E, such that the property P holds at every point of E1 and fails to hold at every point of E2. Functions peculiar with respect to continuity and differentiability are well known.

 In a recent paper [2], H. P. Thielman investigated two generalizations of continuity-neighborliness, a concept defined by Bledsoe [1], and cliquish ness. He showed that, although there are functions peculiar with respect to con tinuity, neighborliness, and differentiability, there exists no function which is peculiar with respect to cliquishness. It is the purpose of this note to define an other point property which is similar to cliquishness in this respect.

 Let f(x) be defined on a set E, and let a be a limit point of E. The function f(x) is said to be restricted at the point a if lim supx,af(x) and lim infxa.f(x) are both finite. Otherwise, f(x) is said to be unrestricted at a.

 If a function is restricted (unrestricted) at each point of a set E, it is said to be restricted (unrestricted) on E.

 A function may be restricted on a set but not bounded on that set; the func tionf(x) = 1/x, defined on the open interval (0, 1), is such a function.

 THEOREM 1. If irn suP.b f(x) = + 0 for all b E E and if a is a limit point of E, then lim sup.-. f(x) = + oo.

 Proof: Let M and a be arbitrary positive numbers. Let bCE E be such that 0 < Job-a | < 8/2. Choose &i so that 0 < < I b-a - . Then, since lim SUPX-b f(x) =+ co, there exists c EE such that f(c) > M and fc-b I < Si. But

$$|c-a| \leq |c-b| + |b-a| < \delta.$$

Since M and a are arbitrary, lim sup.-a f(x) = + oo.

 COROLLARY. If f(x) is unrestricted on E and if a is a limit point of E, then f(x) is unrestricted at a.