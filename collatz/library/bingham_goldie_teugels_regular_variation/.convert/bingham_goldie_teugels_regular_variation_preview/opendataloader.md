ENCYCLOPEDIA OF MATHEMATICS AND ITS APPLICATIONS

EDITED BY G.-C. ROTA

Volume 27

###### Regular variation

ENCYCLOPEDIA OF MATHEMATICS AND ITS APPLICATIONS

### Regular variation

N.H.BINGHAM

Royal Holloway and Bedford New College University of London

C.M.GOLDIE

University of Sussex

J.L.TEUGELS

Katholieke Universiteit Leuven

The right of Ihe

UniYl!rsily ofCambridge

10 prilll and sell

ull mamle'r 0/books

II'O.f grollt"d by

Hellry VIII ill 1534.

The UniW!rsily has prinlf.'d

and pllblished mnlimlOusfy since /584.

CAMBRIDGE UNIVERSITY PRESS

Cambridge

###### New York New Rochelle

Melbourne Sydney

Published by the Press Syndicate of the University of Cambridge The Pitt Building, Trumpington Street, Cambridge CB2 lRP 32 East 57th Street, New York, NY 10022, USA 10 Stamford Road, Oakleigh, Melbourne 3166, Australia

© Cambridge University Press 1987

First published 1987 First paperback edition (with additions) 1989

British Library cataloguing in publication data Bingham N. H. Regular variation. - (Encyclopedia of mathematics and its applications; 27)

1. Calculus 2. Functions of real variables I. Title II. Goldie, C. M. III. Teugels, J. L. IV. Series

515.8 QA331.5

Library ofCongress cataloguing in publication data Bingham, N. H. Regular variation. (Encyclopedia of mathematics and its applications v.27) Bibliography Includes indexes. 1. Functions and real variables. 2. Calculus. I. Goldie, C. M. II. Teugels, J. L. III. Title. IV..Series. QA331.5.B54 1987 515.8 86-28422

ISBN 0 521 30787 2 hard covers ISBN 0 521 37943 1 paperback

Transferred to digital printing 2001

Me

To

Cecilie Brenda and

###### Rita

###### CONTENTS

Preface xvii Preface to the paperback edition xix

###### 1 Karamata Theory 1

- 1.0 Introduction
- 1.1 Steinhaus Theory and additive functions

- 1.1.1 Additive functions
- 1.1.2 Steinhaus Theory 2
- 1.1.3 The Cauchy jUnctional equation 4
- 1.1.4 Pathological solutions 5
- 1.1.5 Multiplicative notation 6


- 1.2 The Uniform Convergence Theorem 6

- 1.2.1 The Theorem 6
- 1.2.2 Direct proofs 6
- 1.2.3 Indirect proofs 7
- 1.2.4 Pathology 10
- 1.2.5 Remarks 11


- 1.3 The Representation Theorem 12


1 1 1

2

- 1.3.1 The Theorem 12
- 1.3.2 Variants 14
- 1.3.3 Examples and properties 16
- 1.4 The Characterisation Theorem 16

- 1.4.1 The limit jUnction 16
- 1.4.2 Regular variation 17
- 1.4.3 Other characterisation theorems 18
- 1.4.4 Weak regular variation 19
- 1.4.5 Discussion 20


- 1.5 Functions of regular variation 21


- 1.5.1 Uniform convergence and representation 21
- 1.5.2 Monotone equivalents 23
- 1.5.3 The Zygmund class 24
- 1.5.4 Potter bounds 25
- 1.5.5 Properties 25
- 1.5.6 Karamata's Theorem (direct half) 26
- 1.5.7 Asymptotic inversion and conjugacy 28


- 1.6 Karamata's Theorem 30

- 1.6.1 Converse half 30
- 1.6.2 The Aljan i 31
- 1.6.3 Stieltjes integral forms 33
- 1.6.4 Frullani integrals 35


- 1.7- Tauberian Theorems 36

- 1.7.1 LS transforms 37
- 1.7.2 Karamata's Tauberian Theorem 37
- 1.7.3 Monotone Density Theorem 38
- 1.7.4 Power series 40
- 1.7.5 Stieltjes transforms 40
- 1.7.6 Slow decrease 41


- 1.8 Smooth variation 44

- 1.8.1 The Smooth Variation Theorem 44
- 1.8.2 Properties 44
- 1.8.3 The group SR+ 46
- 1.8.4 de Bruijn and Young conjugates 47


- 1.9 Sequences 49
- 1.10 Monotonicity 54
- 1.11 Exercises and complements 57 2 Further Karamata Theory 61


-Karamata Theorem

-Karamata Theorem

- 2.0 Extensions: R 61

- 2.0.1 Uniformity theorems 61
- 2.0.2 Extensions of regular variation 65


- 2.1 Karamata and Matuszewska indices 66

- 2.1.1 Karamata indices 66
- 2.1.2 M atuszewska indices 68


- 2.2 Further properties of ER and OR 71

- 2.2.1 Almost increasing and almost decreasing functions 72
- 2.2.2 Orders 73
- 2.2.3 Representations 74


- 2.3 Rates of convergence and growth 76

- 2.3.1 Rates of slow variation 76
- 2.3.2 de Bruijn conjugates 78
- 2.3.3 Rates of growth 79
- 2.3.4 Approximation by a regularly varying function 81


- 2.4 Rapid variation 83


###### ER OR

- 2.4.1 Function classes 83
- 2.4.2 Uniform Convergence Theorem 84
- 2.4.3 Characterisations and representations 85
- 2.4.4 Maximum and inverse 87
- 2.5 P lya peaks 88
- 2.6 'Karamata's Theorem' for one-sided indices 94

- 2.6.1 Ratio of function and integral 94
- 2.6.2 Stieltjes versions 97
- 2.6.3 Rapid variation 103


- 2.7 Quasi- and near-monotonicity 104


- 2.7.1 Definitions 104


Contents ix

- 2.7.2 Representations 106
- 2.7.3 Examples 109


- 2.8 Gauge functions 110
- 2.9 Exceptional sets 113
- 2.10 Tauberian theorems 116

- 2.10.1 Ratio Tauberian Theorem 116
- 2.10.2 A Tauberian theorem for dominated variation 118
- 2.10.3 O-version of Monotone Density Theorem 119


- 2.11 Beurling slow variation and its relatives 120
- 2.12 Exercises and complements 122 3 de Haan Theory 127


- 3.1 Introduction, definitions, notation 127


- 3.1 Uniformity 130

- 3.1.1 Upper bounds 130
- 3.1.2 Bounds 131
- 3.1.3 Both sides of 1 132
- 3.1.4 Function classes 133
- 3.1.5 Bounded decrease of auxiliary function 133
- 3.1.6 Positive increase and decrease of auxiliary function 134
- 3.1.7 Specified right-hand side 137
- 3.1.8 Rapid variation 139


- 3.2 Limits 139


- 3.2.1 Limits under measurability 140
- 3.2.2 Limits without measurability of f 143
- 3.3 Local indices and 145
- 3.4 Global indices and 148
- 3.5 The indices transform 150
- 3.6 Representations 152

- 3.6.1 The classes 152
- 3.6.2 The class 154
- 3.6.3 Canonical representations 154
- 3.6.4 The class 158
- 3.6.5 M onotone-density versions 159


- 3.7 de Haan's Theorem 160

- 3.7.1 de Haan's Theorem 160
- 3.7.2 O-versions 164
- 3.7.3 Smooth variation 165


- 3.8 One-sided representations 167

- 3.8.1 Local indices 167
- 3.8.2 O-version 170
- 3.8.3 Global bounds 171


- 3.9 Tauberian Theorems 172
- 3.10 The class 174

- 3.10.1 Definition and first properties 174
- 3.10.2 Inverses 175
- 3.10.3 Representation 178
- 3.10.4 Further properties 180


- 3.11 Asymptotic balance 180


- 3.11.1 Definitions 180
- 3.11.2 Uniform Convergence Theorem 182
- 3.11.3 Representations 183
- 3.11.4 Remarks 184


- 3.12 Slow variation with rate 185

- 3.12.1 Slow variation with remainder 185
- 3.12.2 Super-slow variation 186


- 3.13 Exercises and complements 188
- 3.14 Addendum 192 4 Abelian and Tauberian Theorems 193


- 4.0 Preliminaries 193

- 4.0.1 Mellin transforms and convolutions, and notational conventions 194
- 4.0.2 Sequences 194
- 4.0.3 Radiality 195
- 4.0.4 Permanence 197
- 4.0.5 Tauberian conditions on sequences 197
- 4.0.6 Tauberian conditions on functions 198


- 4.1 Abelian Theorems 198

- 4.1.1 Integral averages 198
- 4.1.2 Improper integrals 200
- 4.1.3 Mellin convolutions 201
- 4.1.4 Improper Mellin convolutions 202


- 4.2 Radial matrices 203
- 4.3 Fourier series and integrals 206
- 4.4 MeIlin-Stieltjes convolutions 209
- 4.5 Converse Abelian Theorems 212

- 4.5.1 Integral averages and Mellin convolutions 213
- 4.5.2 Radial matrices 214
- 4.5.3 Improper integrals 216


- 4.6 Elementary Tauberian Theorems 217

- 4.6.1 Matrix transforms 217
- 4.6.2 One-sided Tauberian condition 219
- 4.6.3 O-version 221
- 4.6.4 Convolutions 221


- 4.7 Matrices and convolutions 222

- 4.7.1 Matrix transforms as approximate convolutions 222
- 4.7.2 Asymptotic commutativity 224
- 4.7.3 Non-negative matrix 225


- 4.8 Wiener Tauberian Theorems 227


- 4.8.1 Matrix transforms 227
- 4.8.2 The H4illeumier-Baumann Theory 228
- 4.8.3 Convolutions 229
- 4.8.4 Integral transforms 230
- 4.8.5 On Wiener Theory 231
- 4.8.6 Sine series 232
- 4.8.7 Lambert summability 232
- 4.8.8 Laplace-Stieltjes transform 233
- 4.9 Tauberian Theorems for Mellin-Stieltjes convolutions 234


- 4.9.1 The Theorems 234


- Contents xi
- 4.9.2 Variants 236
- 4.9.3 Alternatives 237


- 4.10 Tauberian Theorems for Fourier series and integrals 237


- 4.10.1 Conditionally convergent trigonometric series 237
- 4.10.2 Monotonicity 240
- 4.10.3 Integrability theorems 241 4.11 Tauberian Theorems for differences 242


- 4.11.1 Abelian matters 242 4.I1.2 A Tauberian theorem 243

- 4.11.3 Non-negative kernel 245
- 4.11.4 Particular kernels 246
- 4.11.5 Remainder formulations 247 4.12 Theorems of exponential type for Laplace transforms 247


- 4.12.1 Kohlbecker's Tauberian Theorem 247


- 4.12.2 Limits of oscillation 252
- 4.12.3 Re-statements 252
- 4.12.4 Kasahara's Tauberian Theorem 253
- 4.12.5 de Bruijn's Tauberian Theorem 254
- 4.12.6 Absolutely continuous measure 254
- 4.12.7 Boundary cases 257
- 4.12.8 Laplace's method 257
- 4.12.9 Applications 258


- 4.13 Addendum: special summability methods 258 5 Mercerian Theorems 259
- 5.0 Preliminaries 259


- 5.1 Mercerian Theorems for differences 260

- 5.1.1 The Theorem 260
- 5.1.2 The integral equation 261
- 5.1.3 Alternative conditions 262
- 5.1.4 Particular kernels 263
- 5.1.5 Connection with the Theorem 263


- 5.2 The Drasin-Shea Theorem 264

- 5.2.1 The Theorem 264
- 5.2.2 Polya's Lemma 266
- 5.2.3 Proof of the Drasin-Shea Theorem 267
- 5.2.4 More variations on the assumptions 273
- 5.2.5 Laplace-Stieltjes transforms 274
- 5.2.6 Extensions 274


- 5.3 Jordan's Theorem 275
- 5.4 Laplace and Kohlbecker transforms 278


Aljan i -Karamata -

- 5.4.1 Embrechts's Theorem 278
- 5.4.2 Converse to Theorem 3.9.1 280
- 5.4.3 Example 281
- 5.4.4 Kohlbecker-transform and slow-variation-with-remainder formulations 281
- 5.4.5 Another example 282
- 5.4.6 Further results 282 6 Applications to Analytic Number Theory 284


- 6.1 Partitions 284
- 6.2 The Prime Number Theorem 287


- 6.3 Multiplicative functions 290
- 6.4 Exercises and complements 295 7 Applications to complex analysis 298


- 7.1 Entire functions 298
- 7.2 Entire functions with negative zeros 301


7.2.1 Formulae 301 7.2.2 Non-integer order 302

- 7.23 Extremal properties 305

- 7.2.4 M eromorphic junctions 306
- 7.2.5 Integer order 306


- 7.2.50 Order p, genus p 306

- 7.2.5b Order p+ genus p 308

- 7.3 Entire functions with real zeros 308
- 7.4 Proximate orders 310

- 7.4.1 Proximate orders and regular variation 310
- 7.4.2 Embeddin!] 312
- 7.4.3 Type 313


- 7.5 Indicators 313


- 7.5.1 Definition and properties 313
- 7.5.2 Examples 315


- 7.53 Order p 315

- 7.6 Completely regular growth 316

7.6.1 Definitions 316 7.6.2 Non-inte!]er order 317

- 7.63 Remarks 318

- 7.6.4 lnte!]er order 319
- 7.6.5 Inte!]eI' and non-inte!]er order 320
- 7.6.6 Examples 321
- 7.7 The minimum modulus 321
- 7.8 Exercises and complements 324


8 Applications to probability theory 326

- 8.0 Preliminaries 326


- 8.0.0 Laws and transjorms 326


- 8.0.1 Conver!]ence in distribution 327


- 8.0.2 Type 327


- 8.0.3 Narrow convergence 328


- 8.0.4 Method of moments 329


1,

= 1

- 8.0.5 Mittag·L~fJler laws 329 8.1 Tail-behaviour and transforms 330
- 8.1.1 Tail-sum and truncated variance 330

- 8.1.2 n'uncated moments 330
- 8.1.3 n'ansforms: laws on a half-line 333
- 8.1.4 Transforms: laws on the line 336


- 8.1 .5 Exponentially small tails 337
- 8.2 Infinite divisibility 337


- 8.2.1 Compound Poisson limits 338


- 8.2.2 Trian!]ular arrays 339


Contents xiii

- 8.2.3 Levy-HinCin formula 339
- 8.2.4 Convergence 339
- 8.2.5 Non-negativity 340
- 8.2.6 Levy processes 340
- 8.2.7 Asymptotic properties 341
- 8.2.8 Rates oftail decay 342
- 8.2.9 Spectral positivity and negativity 342
- 8.2.10 Laws on the positive integers 342


- 8.3 Stability and domains of attraction 343

- 8.3.1 Stable laws 343
- 8.3.2 Domains of attraction 344
- 8.3.3 Stable characteristic functions 347
- 8.3.4 Spectral positivity 348
- 8.3.5 Positive stable laws 349
- 8.3.6 Partial attraction 349
- 8.3.7 Index =0 349
- 8.3.8 The case lines and half-lines 350


- 8.4 Further Central Limit Theory 350


=0:

- 8.4.1 Local limit theorems 350
- 8.4.2 Rates of convergence 353
- 8.4.3 Other summation methods 353
- 8.4.4 Large deviations 354
- 8.5 Self-similarity 354


- 8.5.1 The group Aff 354
- 8.5.2 Self-similar processes 354
- 8.5.3 Limit processes 356
- 8.5.4 Sequential convergence 357
- 8.5.5 Generalities 358
- 8.6 Renewal Theory 359

- 8.6.1 The Renewal Theorem 359
- 8.6.2 Infinite mean lifetime 360
- 8.6.3 The Dynkin-Lamperti condition 364
- 8.6.4 Key renewal theorems 367
- 8.6.5 Convergence rates 367
- 8.6.6 Generalisations 368
- 8.6.7 Transient renewal theory 368
- 8.6.8 The renewal process 368


- 8.7 Regenerative phenomena 369

8.7.1 Discrete-time renewal theory 369 8.7.2 Multiplication 371 8.7.3 Continuous time 372

- 8.8 Relative stability 372

- 8.8.1 Definition 372
- 8.8.2 Laws on [0, 372
- 8.8.3 Laws on 374
- 8.8.4 Stochastic compactness 375


- 8.9 Fluctuation theory 375


)

- 8.9.1 Random walk 375
- 8.9.2 Spitzer's condition: ladder epoch 379


- 8.9.3 Leji-continuous random walk 383
- 8.9.4 Sinats condition: ladder height 384
- 8.9.5 Continuous time 385


- 8.10 Queues 385

- 8.10.1 GI/G/l 385
- 8.10.2 M/G/1 387
- 8.10.3 Dams 389
- 8.10.4 Insurance 389


- 8.11 Occupation times 389

8.11.1 Darling-Kac Theory 389 8.11.2 Variants and extensions 394 8.11.3 The converse problem 395

- 8.12 Branching processes 397

- 8.12.1 Classification 397
- 8.12.2 Subcritical case 398
- 8.12.3 Critical case 399
- 8.12.4 Supercritical case 403
- 8.12.5 Infinite-mean case 406
- 8.12.6 Immigration 406
- 8.12.7 Continuous time 407
- 8.12.8 Continuolls state 407
- 8.12.9 Age-dependent processes 407
- 8.12.10 Multitype processes 407


- 8.13 Extremes 408

- 8.13.1 Extremal types 408
- 8.13.2 Domains {~f attraction 409
- 8.13.3 von Mises' conditions 411
- 8.13.4 Local limit theorems 413
- 8.13.5 Large deviations 413
- 8.13.6 Rates of convergence 413
- 8.13.7 Statistical estimation of tails 414
- 8.13.8 Extremal processes 414
- 8.13.9 Generalisations 414
- 8.13.10 Laws of large numbers 414
- 8.13.11 Other order-statistics 415
- 8.13.12 Stochastic compactness 415


- 8.14 Records 415
- 8.15 Maxima and sums 419
- 8.16 Other limit theorems 420


- 8.16.1 Strong convergence 420
- 8.16.2 Central limit theory under weak dependence 420
- 8.16.3 Tail-behaviour under random stopping 421
- 8.16.4 Sojourns of Gaussian processes 422


Appendices

1 Regular variation in more general settings 423 ALl Topological groups 423

- A1.2 Complex values 423
- A1.3 Complex variable 424 Al.4 Higher dimensions 426 AU Multivariate extremes 426


Contents xv

- 2 Differential equations 427
- 3 Functional equations 428
- 4 Subexponentiality ,429

- A4.1 Theory 429
- A4.2 Applications 430
- A4.3 Extensions 431
- A4.4 Addendum 432


- 5 Calculating the de Bruijn conjugate 433

- A5.1 The problem 433
- A5.2 Bekessy's criterion 433
- A5.3 Lagrange inversion 433
- A5.4 Truncated Lagrange inversion 434


- 6 Bounded variation 436


- A6.1 Variation measures 436
- A6.2 Integration by parts 437
- A6.3 Composition 438
- A6.4 The space NBV(0, 438
- A6.5 Narrow convergence 439
- A6.6 The monotone case 443
- A6.7 Mellin-Stieltjes convolution 443


)

###### References 445

Additional references 466 Index of named theorems 470 Index of notation 472 General index 479

###### PREFACE

The subject of regular variation as we use the term today was initiated by Jovan Karamata in a famous paper of 1930, though preliminary or partial treatments may be found in earlier work of Landau in 1911, Valiron in 1913, P6lya in 1917, and others. Karamata made striking use of his new theory in Tauberian theorems (the 'Hardy-Littlewood-Karamata Theorem' dates from this period), and his ideas were developed by Karamata himself and the 'Yugoslav School' of his collaborators and pupils (Aljancie, Bojanie, Tomie and others), intermittently between 1930 and the 1960s. The great potential of regular variation for probability theory and its applications was realised by William Feller, whose book (in its 1968 and 1971 editions) did much to stimulate interest in the subject. Another major stimulus - again from a probabilistic viewpoint - was provided by Laurens de Haan in his 1970 thesis, while Eugene Seneta gave a treatment of the basic theory of the subject in his monograph of 1976.

In its basic form, regular variation may be viewed as the study of relations such as

f(AX)/f(x) ..... g(A)E(O, oo) (x ..... (0) 'v'A&gt;O,

together with its numerous ramifications. We will refer to this study for convenience as 'Karamata Theory'. In Chapter 1 we set out the essential ingredients - what the 'mathematician in the street' ought to know about regular variation, as it were, following this in Chapter 2 with some refinements. More general than the relation above is

f(AX)-f(x) ..... h(A)E~ (x ..... (0) 'v'A&gt;O.

g(x)

The study of relations of this kind we refer to as 'de Haan Theory', a topic treated in Chapter 3. An extensive treatment ofthose Abelian, Tauberian and Mercerian Theorems relevant to regular variation follows in Chapters 4 and 5,

xviii Preface

completing the first part of the book, on theory. In the remaining three chapters we deal with applications, to analytic number theory (Chapter 6), complex analysis (Chapter 7) and probability (Chapter 8). Some scattered topics are dealt with in Appendices.

The formal prerequisites for the book amount to a good background in analysis at, say, the first-year graduate level, including in particular a knowledge ofmeasure theory. A few results from functional, Fourier, complex or convex analysis and general topology are needed, references to standard texts being provided. However, as usual, the real prerequisites (apart from the persistence needed to absorb a certain amount of unfamiliar notation and terminology) are intangibles concerned with maturity, motivation and the like. The book is intended for those with a taste for classical analysis (particularly questions involving limits), or a pre-existing interest in one ofthe major fields of applications covered (or, like us, both).

Mathematically, regular variation is essentially a chapter in classical realvariable theory, together with its applications in the fields mentioned above and elsewhere. In the half-century or more of the subject's history, the literature has been widely scattered in time and place, while essential parts of the theory are comparatively recent. It seems that the time is now ripe for a full-length treatment of the theory and its major applications. Our unified approach has led to new, corrected or extended results in a number of cases.

Our style oftreatment has varied as between theory and applications. In the first five chapters our treatment of the theory is essentially complete, and full proofs almos~ always are given. However, we have not attempted a complete treatment in the remaining three chapters on applications. Our aim here has been to formulate and discuss the results, and above all to put them in context: key proofs are given, and those that are essential to understanding, but otherwise the reader is referred to the literature.

Each chapter is divided into sections (§ n.p, etc.) within which the results are numbered decimally (Theorem n.q.p) as are formulae ((n.p.q)). Independently, many of the sections have been divided into named and numbered subsections (§n.r.s), where it seemed appropriate; the subsection numbers do not relate to those of results or formulae. Some chapters have a final section of exercises and complements, referred to from elsewhere in the text as individual subsections.

References and historical remarks are in the text proper rather than a 'notes' section at the end. Many important theorems are named, and referred to by name rather than by number. An index of named theorems is provided. Instead of, and we believe more helpfully than, an author index, our list of references gives the page numbers where each cited item is referred to. Names not attached to references are listed in the general index.

We use iff for 'if and only if', := for 'is defined by' and 0 for the end of a

Preface xix

proof. Notation is collected together in the Index of Notation, but we bring a few matters now to the reader's attention. Functions are generally denoted by lower-case letters (1, g, . ..), the exception being the generic slowly varying function which is t (not the usual L). Classes of functions are denoted by upper-case letters (e.g. S for the subexponential class, in Appendix 4). Sequences are (an), (bn), etc. We use Landau's 0,0, '" symbols (defined in the Index ofNotation) with a slight and very convenient extension to the latter: in writing

f(x)-cg(x) (x --+ (0), (0.1) orjust f - cg, the function g( .) is positive (&gt;0) in a neighbourhood of infinity, but the constant c is allowed to be zero. When c=O, (0.1) is interpreted as f(x) = o(g(x)).

Integrals are always Lebesgue or Lebesgue-Stieltjes integrals unless noted otherwise, and 'measurable', 'a.e.' (almost everywhere) refer to Lebesgue measure. Measures take non-negative values. We allow ourselves to write dt/t

dt

as shorthand for - or t- 1dt.

t

We are indebted to a number of people for general advice or specific suggestions. We thank in particular J. Milne Anderson, Julien Cuypers, David Drasin, Paul Embrechts, Laurens de Haan, G. Sam Jordan, Edward Omey, Sid Resnick,Richard Smith and Wim V'ervaat.

We are also most grateful to Sandra Place for her patient and skilful typing ofthe text, to Phyllis Smith for undertaking a huge author-generated revision, and to Sue Bullock and Sheila Collier for their help with the latter task.

N. H. Bingham, C. M. Goldie, J. L. Teugels

Preface to the paperback edition

We take the opportunity to correct such mathematical or typographical errors as we have noticed, and to add at the ends of Chapters 3, 4 and Appendices 1, 4 a few brief addenda. We also include a supplementary bibliography, annotated with the relevant section number in the text. The list is made up of references previously omitted and of recent or forthcoming works; these last give a fair impression of recent progress in the field. We note in particular R. Trautner's recent covering principle (p. 10), providing a natural way to prove the Uniform Convergence Theorem by using Lusin's and Egorov's theorems. We thank also Karl-Goswin Grosse-Erdmann and Makoto Maejima for their comments.

N. H. Bingham, C. M. Goldie, J. L. Teugels

## 1

##### Karamata Theory

###### 1.0 Introduction

Suppose that f(') is a positive function, defined on some neighbourhood [X, (0) of infinity and satisfying

f(A.x)/f(x) --+ g(A.) (x --+ (0) 'iA.&gt;0, (1.0.1) for some function g. If f has some minimal smoothness property - for instance, measurability - the convergence above is uniform on compact subsets of (0, (0), the function g(A.) is restricted to be a power A.P, and the convergence need only be demandedfor some, rather than all, A.&gt;O. The study of these and other properties of relations such as (1.0.1), together with their wide-ranging applications, constitutes the theory of regular variation, instituted by Karamata (1930) and subsequently developed by him and many others.

We begin in § 1.1 with some preliminaries on lemmas ofSteinhaus type and solutions ofthe Cauchy functional equation. The basic uniformity property is studied in § 1.2, followed by representation theorems for the possible functions f in §1.3 and characterisation of the possible limit-functions g in § 1.4. Properties of regularly varying functions follow in § 1.5. Karamata's main theorem is proved in § 1.6, and the principal Tauberian theorems in § 1.7. The extent to which onemay restrict attention to COO-functionsf is studied in§ 1.8. In § 1.9 sequential rather than continuous limits are taken; in § 1.10 monotone functions f are considered.

###### 1.1 Steinhaus Theory and additive functions

1. Additive functions

We shall be concerned initially with certain properties related to the addition structure of sets on the real line with pleasant properties from either a measure-theoretic or a topological viewpoint.

2 1. Karamata Theory

Recall that a set in JR is meagre (of first Baire category) if it is expressible as a countable union ofnowhere dense sets, non-meagre (of second Baire category) otherwise. A set A has the Baire property if there is an open set G with the symmetric difference A.-lG meagre; a function f has the Baire property if for every open set G the set f- 1(G) has the Baire property. We will use the adjective 'Baire' to mean 'with the Baire property' (not 'Baire-measurable'). See Kuratowski (1966), §§ 11,32 for results on the Baire property.

We will suppose that the functions f in (1.0.1) are either (Lebesgue) measurable, or Baire. There are many analogies between the theories of measure and Baire category, the analogue of a null-set [set of positive measure] being a meagre set [a non-meagre set]; see Oxtoby (1980) for a full treatment.

A function k(') is said to be additive if it satisfies the Cauchy functional equation

k(x+y)=k(x)+k(y) \;IX,YEJR.

Obvious examples are k(x) =cx (c EJR). Pathological examples of additive functions not of this form exist (at least, granted the axiom of choice). But subject to smoothness restrictions - measurability or the Baire property additive functions are of the form cx, as will be proved below.

2. Steinhaus Theory

This section takes its name from the following result due to Steinhaus (1920) for measurable A, and to Piccard (1939) (see also McShane (1950), Pettis (1950), (1951» for Baire A. Our proof is from Oxtoby (1980). By the phrase 'open interval', we always mean a non-empty open interval.

- Theorem 1.1.1. If A c JR is measurable of positive measure [is a non-meagre Baire set] then its difference-set {a - a': a, a' E A} contains an open interval containing the origin.


Proof. Throughout this and the ensuing proofs, let x+S:= {x+s:XES} for any x E JR, S c JR.

First suppose A is measurable, with Lebesgue measure IAI&gt;O. IfIAI=00

then we replace A by a subset of positive measure, and so shall assume that

0&lt;IAI&lt; 00. EncloseAinan open setGwithIAI&gt;l:IGI.NowGisthe union ofa

sequence of disjoint open intervals, and there must exist one of these, I, such that IAnII&gt;WI. Set c5:=-tIII. If xE(-c5,c5) then (x+/)uI is an interval of length lessthan WI that contains both AnI and x+(An/). These setsmust intersect, becauseIx+(AnI)I= IAnII&gt;WI.Thus there exista,a'EAnI such that a=x+a', and so x belongs to the difference set, as required.

When A is a non-meagre Baire set it can be represented as the symmetric difference ofan open set and a meagre set (Oxtoby (1980), Theorem 4.6), and because A is non-

1.1. Steinhaus Theory and additive functions 3

meagre, the open set is non-empty, so contains an open interval I. Thus A=&gt; I\P where P is meagre. For any x,

(x+A)r.A =&gt;(x+1)r.1\((x+P)vP).

Iflxl&lt;b:=IIIthelastIineconstitutes an open interval minus ameagre set;it is therefore non-empty. Thus (x+A)r.A# 0, hence x belongs to the difference set. 0

The following extension is also due, under its two alternative assumptions, to Steinhaus and Pettis respectively. See also Kuczma &amp; Kuczma (1971) for an alternative proof in the measurable case.

- Theorem 1.1.2.l£t A and B be measurable and both of positive measure [both non-meagre Baire sets in /R]. Then the difference set D := {a - b: ae A, b e B} contains an open interval.


Proof (measurable case). As in the previous proof we may find a bounded

open intervalI suchthat IAnII&gt;WI,and likewiseabounded open intervalJ

such that IB n JI&gt;~IJI. To proceed we need to alter I and J until theirlengths are not too different. If we divide J into n subintervals of equal length, by removing n- 1 points from it, then one of these intervals, J', must retain the defining property of J, in that IBnJ'I&gt;-£IJ'I. Likewise, on dividing I into m subintervals of equal length, we may find one of them, 1', such that IA nI'l &gt;

WlBy suitablechoiceofmandnwe mayensurealsothat!iI'1~IJ'I&lt;11'1,and because of the latter inequality there exists an open interval ~ of length II'I-IJ'I&gt;O such that x+J'cl' for all xe~, upon which

x+(BnJ')cl' (all xe~). Pick any xe~, then

Ix+(BnJ')1= IBnJ'1&gt;~IJ'I~fll'l, so that A nl' and x+(B nJ') are both containeq in I' and the sum of their measures exceeds ~II'I, which implies that they intersect. Thus there exist aeAnl', beBnJ' such that a=x+b, whence x=a-beD.

(Baire case). As in the proof of the previous theorem, A=&gt; I\P, and similarly B =&gt;J\Q, where I, J are open intervals and P, Qare meagre. There exists an open intervalll such that for all x Ell the set I r.(x+J) is a (non-empty) open interval. But then for each xEll,

Ar.(x+B)=&gt;1 r.(x+J)\(Pv(x+Q», and this is non-meagre because Pv (x+Q) is meagre. So Ar. (x +B) is non-empty, whence xED as before. 0

- Corollary 1.1.3. If S c /R contains a set ofpositive measure [a non-meagre Baire set] then the set S+S := {s+s':s,s' e S} contains an open interval. Proof. Immediate, on taking A to be the set mentioned and B := { - a: a e A},


and applying Theorem 1.1.2. 0

See Rudin (1974), p. 189 for alternative proofs ofthis corollary, hence ofthe previous two theorems.' We note in passing that if S has measure zero S+S may be nonmeasurable (cf. Rubel (1963), and § 1.11.0).

- Corollary 1.1.4. If S is an additive subgroup qflR, and S contains a set of positive measure [a non-meagre Baire set], then S= IR. If T is a multiplicative subgroup of (0,00) containing a set of positive measure [a non-meagre Baire set] then T=(O,cx::).

Proof. By Theorem 1.1.1, S contains (- b, b) for some b&gt;O. Being an additive group, S thus contains ( - nb, nb) for n= 1,2, ..., and so S= IR. 0

- Corollary 1.1.5 (Hille &amp; Phillips, 1957 (measurable case); Bingham &amp; Goldie, 1982a (Baire case)). If S c (0, Cfj) is an additive semi-group, and S contains a set of positive measure [a non-meagre Baire set], then for some bE (0, &lt;Xl) S contains the interval (b, w).


Proof.S+Scontainssomeinterval(a,{3),with°&lt;a&lt;{3,andsothesemigroup

- S contains all the intervals (na, n{3), n= 1,2, .... Fix a positive integer k such that 1+ k- 1&lt; {3la, then for n= k, k + 1, ... each set (na, n{3) overlaps the next, hence U:'=k (na,n{3)=(ka, &lt;Xl), and this is contained in S. 0


3. The Cauchy functional equation First, a preliminary result.

Lemma 1.1.6. If k(') is additive, and bounded above on a set A of positive measure [a non-meagre Baire set], then k(') is bounded on some neighbourhood of the origin.

Proof. Suppose k(x)~M&lt;w for XEA. By Theorem 1.1.3, A+A contains some interval (y-b,y+b) with b&gt;O. So if Itl&lt;b we have t+ y=a+a' with a,a'EA,so

k(t)=k(a)+k(a')-k(y)~2M -k(y). Thus k is bounded above on (- b, b). Since k(t) = - k( - t), k is also bounded below on (-b, b), as required. 0

Next is the main result, due in the measurable case to Ostrowski (1929) (see also Kestelman (1947)), in the Baire case to Mehdi (1964).

- Theorem 1.1.7. If k(') is an additive function, bounded above (or below) on a set A of positive measure [a non-meagre Baire set], then k(x) is of the form cx for some constant c.


1.1. Steinhaus Theory and additive functions 5

Proof By additivity of k, k(nx)=nk(x), k(x/m)=k(x)/m for m, n=1,2, ... , whence k(rx) = rk(x) for rational r.

By Lemma 1.1.6, there areM, 0&gt;0 with Ik(x)I,,;;M for Ixl &lt;0. By additivity, Ik(x)1 ";;M/n for Ixl &lt; o/n (n= 1,2, ...). For any x E IR and n= 1,2, ... we can find rational r with Ir-xl&lt;o/n. Then, since k(r)=rk(l) for rational r,

Ik(x) --xk(l)1 = Ik(x - r) +(r - x)k(1)1

";;(M +oik(l)I)/n (n= 1,2, ...).

Letting n--+ oc, k(x)=xk(l), as required. o

This result is usually stated in a slightly weaker form.

- Theorem 1.1.S. If k is additive, and measurable [Baire], then k(x)=cx for some c.


Proof For n= 1,2,..., the sets An:={x:f(x)&lt;n} are measurable [Baire], and AnilR as n-&gt; 00. In themeasurable case, IAnii00, sosome IAnl&gt;0;inthe Bairecase, some An is non-meagre by Baire's Theorem. The result follows by Theorem 1.1.7. 0

4. Pathological solutions We turn now to additive functions not of the form ex. Consider the set Iffi of reals as a vector space over the rational field Q. "Sy a well-known argument involving Zorn's Lemma (see e.g. Greub (1975», IR has a basis over Q, B say (called a Hamel basis). That is, every real x may be written uniquely as a finite linear combination

n

x= L rib; (n=O, 1, .. .,,;EQ\{O},b;EB).

r=1

For any boE B, we can define a function k on B by k(bo):= bo, k(b) :=0 (b E B, b# bo). If we extend k from B to IR by

n n

k(x):= L r;k(bJ if X=L,;b;,

r=l 1

k is additive but not of the form k(x)=ex for any e.

It follows from Theorem 1.1.7 that k(x) must be unbounded above and below on every set of positive measure and every non-meagre Baire set, in particular on every interval. Thus an additive function is either of the form ex or highly pathological. We will refer to such pathological solutions of the Cauchy functional equation as the Hamel solutions.

Note also that an additive function is, in particular, subadditive (Hille &amp; Phillips (1957» and convex (Hardy et al. (1952)). The theory of subadditivity and convexity, like that ofadditivity above, is complicated by the existence ofthe 'Hamel pathologies': the main theorems of all three subjects require smoothness conditions such as measurability or the Baire property to exclude them.

5. Multiplicative notation

A function g:(0, :x:)--+(O, is said to be multiplicative if

g(A)g(fJ.}=g(AfJ.) VA,~I&gt;O. If k(x) = log g(eX), then k is additive iff g is multiplicative, so Theorem 1.1.8 becomes

Theorem l.1.9. If g is multiplicative, and measurable [Baire], then g(A)=Ac (A&gt;O) for some real c.

1.2 The Uniform Convergence Theorem

10 'l'he Theorem

Definition. Let t be a positive measurable function, defined on some neighbourhood [X, 00) of infinity, and satisfying

t(Jex)/t(x) --&gt;; 1 (x ---&gt;; VA&gt;O; (1.2.1)

then t is said to be slowly varying (in Karamata's sense).

These functions were introduced and studied by Karamata (1930) in a pioneering paper, with continuity in place of measurability.

The neighbourhood [X, :x:) is oflittle importance; we may (and often shall) suppose t defined on (0, - for instance, by taking t(x)=t(X) on (0, X).

The basic Uniform Convergence Theorem -- the most important theorem in the subject- was given by Karamata (1930) in the continuous case, Korevaar et al. (1949) in the measurable case. Because ofits importance, we give several proofs.

- Theorem 1.2.1 (Uniform Convergence Theorem, or UCT). If t is slowly varying then t(AX)/t(X) -+ 1 (x -+ co), un(formly on each compact A-set in (0,00). (1.2.2)


It is actually local uniformity that is being proved - uniformity in each compact subset of the set of A.

2. Direct proofs

First proof (Delange (1955a)). Write h(x):= log t(eX); our assumption is h(x+u)-h(x)--&gt;O (x-+co) VUEIR, (1.2.3)

and we are to prove uniform convergence on compact u-sets in R It suffices to prove uniformity on each [0, A] (for by translation this gives uniformity on each closed interval, hence on each compact by inclusion).

7

1.2. The Uniform Convergence Theorem

Choose 8E(0,A). For x&gt;O, let

Ix:= [x,x+2A], Ex:= {t E Ix: Ih(t) -h(x)1 ;:3:18}, Ei := {t E [0,2A]: Ih(x +t)-h(x)1;:3: 18}.

Then Ex, Ei are measurable, as t is, and IExl= IEil (where 1'1 denotes

Lebesgue measure). By (1.2.3), the indicator-function ofEi tends pointwise to zero as x -+ 00. So by dominated convergence, its integral IE:I-+ 0. Thus IExl&lt;18 for x;:3:xo, say.

Now for cE[O,A], I x+cnIx=[x+c,x+2A] has length 2A-c;:3:A, while for x;:3:xo,

###### IExuEx+cl&lt; IExl+IEx+cl=IE:I+IE:+cl&lt;8&lt;A.

So for cE[O,A], x;:3:xo,

(Ix nIx+c)\(Ex u Ex+J

has positive measure, so is non-empty. Let t be a point of it: then

Ih(t) -h(x)1 &lt;18, Ih(t) -hex+C)I&lt;18.

So for all CE[O,A], x;:3:xo,

Ih(x +c) -h(x)1 &lt;8,

proving the desired uniformity on [0, A], which suffices as above. D

The proofabove uses 'quantitative' aspects of measure theory. The next proof uses only 'qualitative' aspects, in which we are concerned with measures of sets only through observing whether they are zero or positive.

Second proof. Assuming (1.2.3) we first show that for any sequence Xn -&gt; 00 and any bounded sequence Un'

h(xn+un)-h(xn)-+O (n-+oo). (12.4)

Choose e&gt;O. Let B:=l+sup/un/&lt;oo. For each uE[-B,B], n~l, let An,u:= [-B, B] n {v: Ifk~n, /h(xk +u+v) -h(xk+u)/",;;te, /h(xk +uk+v) -h(xk+ud/",;;te}. Fix uE[ - B,B]. Thesets An,. aremeasurableand U:=1An,u= [ - B,B]. So thereexists N(u) such that Amu),u has positive measure. By Theorem 1.1.1 the difference set

{Vl - V2: Vi E AN(u),u} contains an interval (- V(u), V(u» for some V(u»O. Then for any n such that n~ N(u) and /un- u/ &lt; V(u) we may find u', un E AN(u),u such that u+v'= Un +vn. Hence

/h(x" +un) - h(x"+u)/

",;;/h(Xn+u+v') - h(xn+un)/+/h(x" +u+v')- h(xn+u)/

= /h(xn +u"+vn) - h(xn+un)1 + Ih(x" +u+v') - hex.+u)/ ",;;te+te=te. (1.2.5)

The intervals (u- V(u), u+ V(u» form an open cover of [-B,B], so we may select

8 l. Karamata Theory

a finite cover (ui - V(ui), ui + V(ui)), for some finite set {u1, . .., u'} c [ - B, B]. Let N := max(N(u1), ..., N(u')) and then increase N so that also

Ih(xn+ui)-h(xn)I&lt;1e (n~N,j= 1, .. .,r). (1.2.6)

For any n~ N the point Un satisfies IUn- uil &lt; V(ui) for some j, and n~ N(ui) so that Ih(xn+un)-h(xn+ui)I~~e by (1.2.5). Combining with (1.2.6) we find Ih(xn+un)-h(xn)l&lt;e, whence (1.2.4).

Instead of concluding with a quick reductio ad absurdum we choose to continue directly. Take any compact interval [a, b] in IR. For each nwe may find Un E [a, b] such that

Ih(n + un) -h(n)1 &gt;min(n, sup Ih(n + u) -h(n)l-n-1).

uE[a,b]

By (1.2.4), h(n+un)-h(n)--+O as n--+ 00, from which it follows that the above supremum is finite for all large n and indeed tends to zero. Thus h(n +u) -h(n) --+ 0 as n --+ 00, locally uniformly in u.

Lastly, writing [.] for integer part, sup Ih(x+u)-h(x)1

uE[a,b]

###### ~ sup Ih(x+u)-h([x])I+lh(x)-h([x])1

uE[a,b]

###### ~ sup Ih([x] + u) -h([x])1 + sup Ih([x] + u) -h([x])1

uE[a,b+ 1] "E[O,l]

--+0

as [x] --+ 00, bytheabove. o

We note at this point that measurability may be replaced by the Baire property. Here and elsewhere we denote the 'Baire' analogue of a 'measurability' theorem by the suffix B.

- Theorem 1.2.1B. If t is Baire, then (1.2.1) implies (1.2.2).


Proof. Use the second proofofTheorem 1.2.1 above, replacing the terms 'measurable' and 'of positive measure' by 'Baire' and 'non-meagre', and using the Baire version of

- Theorem 1.1.1. 0


It is traditional, and (for reasons which will appear below) convenient, to retain measurability as part of the definition of slow variation; we shall thus refer to Baire functions satisfying (1.2.1) as being 'Baire slowly varying'.

###### 3. Indirect proofs

There are several other interesting proofs of Theorem 1.2.1, which are indirect (by contradiction) but handle the measurable and Baire cases togl\ther and so, incidentally, provide further proofs of Theorem 1.2. lB.

Third proof (Matuszewska (1965)). Assume (1.2.3) but suppose that local uniformity fails, so that there exist e&gt;0, Xn --+ 00 and a bounded sequence Un with

1.2. The Uniform Convergence Theorem 9

ih(Xn+un)-h(xn)i&gt;28 for n= 1,2, .... Passing to a subsequence, we may take Un convergent -- to uo, say. Since ih(x,,+uo)-h(xn)i&lt;8 for all large n, it follows that ih(xn + un) - h(xn+ uo)i &gt; 8 for all large n. Now define

An:= {v: Vk:;;,n,ih(Xk+UO +v) -h(Xk+uo)i&lt;t8, ih(Xk+Uk +V)-h(Xk+Uk)1&lt;te}. The sets An are measurable [Baire] and U:= 1 An = IRL So there exists N such that AN has positive measure [is non-meagreJ, whence again by Theorem 1.1.1 the difference set of AN contains an interval (- V, V) for some V&gt;O. Pick K:;;,N such that iUk - uol &lt; V for all k:;;, K, then for each such k there exist v', v" E AN such that Uo+v'=Uk+v". Hence

ih(Xk +ud - h(xk+ uo)i

~ ih(xk+Uo+v') - h(xk+uk)i +ih(Xk +Uo+v') - h(Xk + uo)i = ih(Xk +Uk +v") - h(Xk+uk)i + ih(Xk +Uo+v') - h(xk + uo)i

&lt;~B+t8=e,

a contradiction.

###### II

Fourth proof (after CSlszar &amp; Erdos (1964)). Assume (1.2.3) but suppose that local uniformity fails, so that there exist 8&gt;0, x" -+ CfJ and a bounded sequence Un with ih(xn+ Un) -h(Xn)i &gt;28 for n= 1,2, .... Passing to a suitable subsequence, we may take it that Un converges to some Uoand that iUn - uoi ~ 1for all n. For every y we know that ih(xn + y) - h(xn)i &lt;8 for all large n, hence ih(xn +un) - h(xn +y)i &gt; 8 for all large n. Thus [ -1,1] = Uk'= 11k' where

Ik := [--1, IJ (J {y: Vn:;;,k,ih(xn +uII) -h(x"+y)i &gt;e}. Each Ik is measurable [BaireJ, so there exists K such that IK has positive measure [is non-meagre]. Let

Zn :=un-IK={un-Y:YEld (n= 1,2, ...),

and let Z:= n.i= 1 U:=jZ.. In the measurable case, all theZII have measure iIKi, and as they are subsets of the fixed bounded interval [uo - 2, Uo+2J, Z is a subset ofthe same interval having measure

So Z is non-empty.

In the Baire case I Kcontains some set I\M, where I is an open interval oflength b&gt; 0, and M is meagre. So each ZII contains 1"\Mn, where 1" :=Un - I is an open interval of length b,and Mn:=Un - M is meagre. ChoosingJ so large that iUi- uji&lt;bfor all i,j:;;'.J, the intervals IJ,11+ 1, ... all overlap each other, and so U~j In is an open interval for all j:;;'J. Bllt then the sequence of sets U:=j1", for j = J, J +1, ..., is a decreasing sequence ofintervals, all oflength :;;, b and all contained in the interval [uo-2, Uo+2]; hence 10 := n.i= 1 U:=j1" is an interval oflength :;;, b. Since Z contains IO\U~ 1 Mil, it follows that Z is non-meagre, so non-empty.

In either case there exists z belonging to infinitely many of the Zn. Hence

ih(xn+un)- h(xn+Un - z)i &gt; e

for infinitely many n, contradicting (1.2.3). [J

10 1. Karamata Theory

We shall use the idea of the fourth proof repeatedly in proving uniform boundedness assertions in Chapter 3.

Our fifth and final proof (but see Appendix 1for slow variation in other settings) is included as apparently the first successful use ofEgorov's theorem to this end. Previous attempts to use this 'apparently natural tool' met with measure-theoretic difficulties (see Seneta (1976), p. 44 for details)*.

Fifth proof (Elliott (1979-80), Lemma 1.3). Suppose (1.2.1) fails to hold uniformly in AE[e-1,e]. So there exist xn ....oo and WnE[-1,1] such that t(x.eW')/t(x.)++1 as

n .... 00.

The functions f.: [ -1, 1] .... IR defined by f.(Y):= t(x.ey)!t(x.) are measurable and tend pointwise to 1as n .... 00. By Egorov's Theorem there is a subset E of [ -1,1], of measure at least t, such that

t(x.ey)/t(x.) .... 1 (n -&gt; 00), uniformly for YEE.

Similarly there is a subset F of [-1,1], of measure at least t, such that

t(x.ew'+Z)/t(x.eW') .... 1 (n .... 00), uniformly for ZEF. For each n the sets w.+F and E must contain a common point. Otherwise if, for example, w.~o then they are both contained in the interval [ -1,1+w.], so that

2+w.~lwn+FI+IEI~t+t

which is impossible. Similarly if w.&lt;o.

Let w.+z.=Y., with z.EF, y.EE. Then

---=-.t(x.eWn) t(x.e--.----&gt;Wn) t(x.eYn) 1 t(x.) t(x.ewn +z.) t(x.) ,

contradicting our original assumption.

Thus (1.2.1) holds uniformly in AE [e- 1, e], and it is easy to iterate to get uniformity in [e-m, em] for each positive integer m. 0

4. Pathology It is an important fact, due to Korevaar et al. (1949), that the VCT is false ifno good-behaviour condition such as measurability or the Baire property is imposed on f. We give the relatively simple counterexample - 'relatively simple' because there is no way to avoid Zorn's Lemma - due to Ash et al. (1974).

- Theorem 1.2.2 (Korevaar et al. (1949); Ash et al. (1974». There exists a real function h(x), defined for x ~ 0, which satisfies the relation


h(x+t)-h(x)~O (x~oo) (1.2.7) for every real t, without satisfying it uniformly on any interval a:::;; t:::;; b, where a&lt;b. Further, h may (if desired) be taken uniformly bounded on IR. Proof. Let B be a Hamel basis for IR as a vector space over ([) (see § 1.1). For

* Another proof of this kind has recently been given by Trautner (1987): see the additional

bibliography.

1.2. The Uniform Convergence Theorem 11

each real x let n= n(x) be the number ofsummands in the unique expression of x as a linear combination of basis elements:

n

###### x= l: rib;,

r~l

Evidently, In(x+t)-n(x)l::;:;n(t). Let h(x):=log(x+n(x» for x&gt;O, and h(x) :=0 for x::;:;O. Then for x, t&gt;O,

Ih(X+t)-h(X)I=1 rx+t+n(x+t) JU!UI

Jx+n(x)

::;:;x-lit+n(x + t) - n(x)1 ::;:;x-l(t+n(t», which, for t fixed, tends to zero as x -+ 00. But uniformity is far from present; indeed

limsup sup Ih(x+t)-h(x)l=oo.

x-+oo a:::;;t~b

For if x is fixed&gt; -a, wecan find t E [a, bJ so that h(x+t) is as large as we please. This follows because for fixed nE Nand bl , ..., bn E B, the numbers

n

l: rib; (r;EQ\{O})

are dense.

The above h is unbounded in every interval. Taking hI := sin 0 h we find Ihl(x+t)-hl(x)1 ::;:;lh(x+t)-h(x)1 so hI satisfies (1.2.7). Yet for x fixed&gt; -a wecan find t E [a, bJ so that Ihl (x +t) - hI(x)1 &gt;~, so the convergence is nonuniform. 0

5. Remarks

The VeT is the basic result of the subject, and we will avoid failure of its conclusion as in Theorem 1.2.2 above by imposing measurability or the Baire property (it is an interesting openquestion as to what other properties suffice). Often we will need to integrate the slowly varying function in question, and then measurability is appropriate.

One may also study 'very slow variation', in which the convergence in (1.1.1) takes place at least at a certain rate. Ash et al. (1974) obtain results in which, from pointwise convergence

{h(x+u)-h(x)}/g(x)-&gt;O (x-&gt;oo) VUE~,

uniformity on compact u-sets is obtained. We will give a full treatment ofquestions of this sort in Chapter 3. As a foretaste, ifg &gt; 0 is non-increasing and satisfies the stringent condition

00

I g(x+n)/g(x).::;B&lt;oo Vx~O

n=O

(such as, for instance, g(x)=e-= with 0(&gt;0), pointwise convergence implies locally uniform convergence without the assumption that h be measurable or Baire (Ash et al.

(1974), Th. 3). Results in which pointwise O-statements such as

{h(x+u)-h(x)}!g(x)=O(1) (x -&gt; 00) 'v'UEIR imply local uniformity have been obtained by Aljancic &amp; Arandelovic (1977), Bingham &amp; Goldie (1982a); see §3.1 for these, and for local uniformity in

{h(x+u)-h(x)}!g(x)-&gt;oo (x-&gt;oo) 'v'UEIR (Heiberg (1971b); Bingham &amp; Goldie (1982a), § 5). For uniformity in the alternative formulation of 'slow variation with remainder' see §3.12.

###### 1.3 The Representation Theorem

###### 1. The Theorem

We turn now to the question of exactly which functions t can satisfy (1.2.1). The basic representation below is due to Karamata (1930) in the continuous case, Korevaar et al. (1949) in the measurable case. We give the prooffrom the latter reference, as it is still the simplest known construction. Following it, we give two further results, in which components ofthe representations used have many extra properties. We will be concerned with the measurable case except where indicated.

- Theorem 1.3.1 (Representation Theorem). The function t is slowly varying if and only if it may be written in the form


t(x}=c(x)exp{f8(U)dU/U} (x~a) (1.3.1)

for some a&gt; 0, where c(") is measurable and c(x) -+ C E (0,00), 8(X) -+ 0 as x -+ 00.

Since t, c, emay be altered at will on finite intervals, the value ofa is unimportant (one may choose to takea= 1,ora=0on takinge==0ona neighbourhood of0to avoid divergence of the integral at the origin), and one may also take c eventually bounded. We may re-write (1.3.1) as

t(x)=exp{c1(X)+re(U)dU!U} (1.3.1')

where c1(x), e(x) are bounded and measurable, c1(x) -&gt;dEIR, e(x) -&gt;0 as x -&gt; 00.

As in § 1.2 we will write h(x):= log t(e"); thus we are to prove that h satisfies (1.2.3) if and only if h may be written

h(x)=d(x}+re(v)dv (x~b) (1.3.2)

on writing b=loga, d(x)=c1(eX), e(x)=8(e"), with d(x)-+dEIR, e(x)-+O as x -+ 00. By '8-function', 'e-function' below, we shall understand functions s(x),

- e(x) as in the representations (1.3.1), (1.3.2).


1.3. The Representation Theorem

13

The 'if' part of the theorem is easy: if (1.3.1) holds,

t(A.x)jt(x)={c(A.x)jc(x)}exp{fXS(U)dUjU}-

Choose any interval [a, b] with 0&lt; a&lt; b&lt; 00, and any S &gt; O. Then for all x ~ Xo, say, and all A. E [a, b], the right-hand side lies between

(1 ±s) exp{±smax(ilog ai, ilog hi)}, from which (1.2.1) follows. Indeed, (1.2.2) follows; this shows that the Representation Theorem 1.2.1 implies the UCT, Theorem 1.2.1, as well as being implied by it (see the 'only if proofs below); the two are thus equivalent.

Before proving the theorem we note an important property of functions satisfying (1.2.1).

- Lemma 1.3.2 (Seneta (1973». If t is positive, measurable, defined on some [A, (0), and


t(A.x)jt(x) - 1 (x - (0) 'V'A.&gt;O, then t is bounded on all finite intervals far enough to the right. If hex) :=log t(~), h is also bounded on finite intervals far enough to the right.

Proof By the UCT we can find X so large that

ih(x+u)-h(x)i&lt; 1 for x~X (UE[O, 1]), whence ih(x)i ~ 1+ih(X)i on [X, X +1],and by induction ih(x)i ~n+ ih(X)i on [X,X +n] for n= 1,2, ..., whence the conclusion for h, from which the conclusion for t(x)= exp h(log x) follows. 0

We shall call a function locally bounded in some set A ifit is bounded in each compact subset of A. Thus the above lemma concludes that there exists X&gt; 0 such that t is locally bounded in [X, (0). Since t is measurable, it is also locally integrable in [X, (0), t ELl~C[X, (0).

- Proof of Theorem 1.3.1 (Korevaar et al. (1949». By Lemma 1.3.2, h is integrable on finite intervals far enough to the right, being bounded and measurable thereon. For large enough X, we may thus write


iX+1 rx

h(x)= x {h(x)-h(t)}dt+ Jx {h(t+ 1)-h(t)}dt

###### rX+1

+ Jx h(t)dt (x ~ X). (1.3.3)

Thelast term on the right isa constant,c say. Ife(x):= hex+1)-h(x), e(x) - 0 as x -'00 by (1.2.3). The first term on the right is S~ {hex) -hex+u)}du, which tends to zero as x- 00 by the UCT. Thus (1.3.2) follows with

- d(x)=c+g{h(x)-h(x+u)}du. 0


2. Variants Given a representation (1.3.2), we can add any integrable, 0(1) function to e(·), and adjust d( .) accordingly, and hence obtain another representation with the required properties. Thus the Kararnata representation (1.3.1) is essentially non-unique: within limits, one may always adjust one of c( .), 8( .), making a compensating adjustment to the other. It turns out that the 8-function may be arbitrarily smooth, but the smoothness properties attainable for c(·) are limited by those present in t(·). However, replacing c(x) by its limit c E(0,00), we obtain a slowly varying function t I (x)=cexp{J:8(u)du/u} with t(x)",tI (x) as x -+ 00. Thus any slowly varying function is asymptotic to another with much enhanced properties. Our first result ofthis sort shows t1 may be taken 'smoothly slowly varying' (for more on which, see § 1.8):

- Theorem 1.3.3 (cf. de Bruijn (1959)). Let t be slowly varying. Then t(x)", tl(x) where tl ECoo[a, (0), and hl(x) :=log tI(eX) has for n= 1,2, ... the property


h~I)(X) -+ 0 (x -+ (0).

(So t 1is slowly varying with representation t 1(x) = exp(ci +S:81(t)dt/t) in which CI = hl(log a) and 81(t) = h~(log t).)

Proof. Let p(.) be a COO probability density on ~, with support [0,1]' For example, set q(x) :=exp(_x- 1 -(I_X)-I) forO&lt;x&lt; 1, q(x)=O for x ~O and x~ 1, and let p(x):= q(x)/S~ q(t)dt for all x.

With h(x)=log t(eX), let

e(x):= {h(n+ 1)-h(n)}p(x-n) (n~x&lt;n+ 1) for n large enough for [n, (0) to lie in the domain of definition of h, say, n ~ B (integer). Then e(') is Coo in each interval (n, n+1), and also at the endpoints because p and all its derivatives are zero at 0 and 1. For k=O, 1, ... write M k:= sUPxlp(k)(x)l, where p(O)=p. All Mk are finite so

le(k)(x)1= Ih([x] +1)-h([x])11 p(k)(X - [x])1 ~ Ih([x] +1)-h([x])IMk -+ 0 as x -+ 00. Set hI(x) :=h(B)+S;e(t)dt then wehave shown hI ECoo and all its derivatives are 0(1) as x -+ 00. Finally, for x~B,

h(x)-hl(x)=(h(x)-h(B»-f:e(t)dt

=h(x)-h([x])- IX e(t)dt

J[X]

IX-[x]

=h(x)-h([x])- {h([x]+1)-h([x])}Jo p(t)dt

###### -+ 0 (x -+ (0)

by the VCT. Thus t(x)",tI(x) :=exp hI(log x). D

1.3. The Representation Theorem 15

Observe that the latter proofholds equally well for Baire slowly varying functions. Thus they have the same representation (1.3.1), in which c(x) ..... cE (0, (0) and cO is Baire (as the quotient of a Baire function by a positive continuous function), while

- e(x) ..... 0 and eO is CGO[a, (0). As our next variant we show how a CGO slowly varying function to may be chosen to


interpolate t at will. In tum, to may be represented by the means given in Theorems 1.3.1 or 1.3.3.

- Proposition 1.3.4 (cf. Adamovic (1966». Let t be slowly varying and let (xn) be any sequence increasing to 00. Then there exists a CGO Junction to such that t o(x)"'" t(x) (x ..... (0) and t O(xn)= t(xn) Jor all large n. IJ t is eventually monotone, so is to.


Proof Let t be defined on [a, (0) where a&gt; O. By removing from the sequence all Xn &lt; a, and adjoining to it all pointsae"for integern;;?;0, we may assume that Xo= a, Xni 00 and Xn +l/Xn::::; e for all n. Also remove all repetitions, so Xn strictly increases. Clearly it suffices to prove the result for the sequence thus modified. For n=O, 1, ... and xn::::;x &lt;Xn+1 define

tl(x).=t(xn)+{t(Xn+l)-t(Xn)}Jo p(t)dt

rX-Xn)/(Xn+l -Xn)

where p( ')isasin the previous proof. This makes tl eCGO[a, (0) and tl is monotone on each interval [xn,xn+tJ and agrees with t at each Xn. Since by the VCT

t(x)/t(xn)..... 1 (n ..... oo) uniformly in xe[xn,xn+l], it follows that t 1(x) '"t(x) (x ..... (0). 0

From some points of view (for instance, the measuring of scales ofgrowth) slowly varying functions are ofinterest only to within asymptotic equivalence. We then lose nothing by restricting attention to the case ofconstant c-function in (1.3.1), i.e. to slowly varying functions of the form

t'(x)=cexp{fe(U)dU/U} (x~a) (1.3.4)

(0&lt;c&lt; 00, e(x) ..... 0), called normalised slowly varying functions (Kohlbecker

(1958)). For these,

e(x)=xt"(x)/t'(x) a.e. Conversely, given a function t' with e(x) t= xt"(x)/t'(x) continuous and 0(1) at infinity, we may integrate to obtain (1.3.4), showing t' to be normalised slowly varying.

It is sometimes desirable to be able to find representations in which particular properties oft are reflected in properties ofe( .), though not necessarily in c( .) as well. For instance, the proofs of the Representation Theorem given above show that nondecreasing t may be represented with non-negative eO:

- Corollary 1.3.5. IJ t is eventually non-decreasing (non-increasing), e(') in (1.3.1) may be taken eventually non-negative (non-positive).


We will show in Proposition 1.10.8 below that monotonicity oft does not, however, imply that of c(") in (1.3.1).

3. Examples and properties Using the Representation Theorem, specific examples of slowly varying functions may be constructed at will. Trivially, (positive, measurable) functions with positive limits at infinity (in particular, positive constants) are slowly varying. Of course, the simplest non-trivial example is t(x) = log x (c(x)=1,e(x)=1jlogx). The iterates loglogx (=log2x), logkX (=loglogk_l x) are also slowly varying as are powers of logkx, rational functions with positive coefficients formed from the logk x, etc. Nonlogarithmic examples are given by

t(x) = exp{ (log x)a'(log2 x)a, ... (logk x)a,} (0&lt;(Xi &lt; 1), and

t(x) = exp{(log x)jloglog x}. Note that a slowly varying function t may have

liminft(x)=O, lim sup t(x) = 00

x--&gt;oo x--&gt;oo

(that is, may exhibit 'infinite oscillation'), an example being

t(x) = exp{(log X)l cos«(log X)1)} (see § 1.11.3).

Finally, we note some elementary properties of slowly varying functions, whose proofs may De left to the reader.

Proposition 1.3.6

- (i) If t varies slowly, (log t(x))/log x -+ 0 as x -+ 00.
- (ii) If t varies slowly, so does (t(x))" for every 0( E IR.
- (iii) If t 1, t 2 vary slowly, so do tl(x)t2(X),C'I(X)+ t2(X), and (if t 2(X) -+ 00 as x -+ (0) t1(t2(X)).
- (iv) If t 1, ••• ,tk vary slowly and r(x1, ••• ,Xk) is a rational function with positive coefficients, r(tl (x), . .. , tk(x)) varies slowly.
- (v) If t varies slowly and 0(&gt;0,


###### 1.4 The Characterisation Theorem

1. The limit function Suppose now that f( .) is a positive function, defined on [X, (0) for some X&gt;0 (taking f(x) =f(X) on (0, X) we can extend the domain of definition of f to (0, (0) if desired), and let S be the set of all A.&gt; 0 such that

1.4. The Characterisation Theorem 17

fih)l.fix) -+ g(A.) E (0,00) (x -+ (0). (1.4.1) If A., J1. ES then

fi).J1.x) = f(A.J1.x) .!(j.tx) -+ g().)g(j.t) (A. -+ (0),

fix) flJ1.x) fix)

SO A.J1.ES and

g(A.J1.) = g().)g(J1.) (A.,J1.ES). From (1.4.1) we find that if A.ES then 1/A.ES and g(I/A.) = l/g(A.). Thus Sis a multiplicative subgroup of (0, (0).

As usual, we will change to additive notation for the proofs below. Write h(x)I=logf(~), k(u).=logg(e"), T.={logA.:A.ES}. Then in

h(x +u) -h(x) -+ k(u) E IR (x -+ (0) 'VUE Tc IR,

- (1.4.1')
- (1.4.2)


- T is an additive subgroup of IR, and k(u+v)=k(u)+k(v) (u, VE T).


We now show that iff is not too pathological and S is known not to be too small, (1.4.1) holds for all A. E(O, (0) withg().) ==A.Pfor some real p. Sucha result characterises the possible limits g. The result below is given in Karamata (1933), though with an incorrect proof. Use ofthe Cauchy functional equation in this context is due to Feller (1971); see also de Haan (1970) (compare Petrini (1916) for an early attempt in this direction).

- Theorem 1.4.1 (Characterisation Theorem). If f&gt;O is measurable [Baire],and (1.4.1) holds for all A. in a set of positive measure [a non-meagre Baire set], then


- (i) (1.4.1) holds for all A.&gt;O,
- (ii) there exists a real number p with g(A.) ==A.P'VA.&gt;0,
- (iii) fix)=xPt(x) with t slowly varying [Baire slowly varying].


Proof. In additive notation, (1.4.1') holds with T an additive subgroup of IR, of positive measure [a non-meagre Baire set]; by Corollary 1.1.4, T= IR, proving

(i).

Taking the limits in (1.4.1), (1.4.1') sequentially, g, k are pointwise limits of sequences ofmeasurable [Baire] functions, and are thus measurable [Baire]. But since T= IR, (1.4.2) shows that k is additive (g is multiplicative), and then Theorem 1.1.8 shows that for some pE IR we have k(u)==pu, g(A.)==A.P, proving (ii).

Now if t(x)'= fix)/xP, we have t(A.x)/t(x) -+ 1 (x -+ (0) 'VA.&gt;O,

###### o

proving (ii).

2. Regular variation In the situation of Theorem 1.4.1, we thus have

18 1. Karamata Theory

f(Ax)lf(x) -d.P (x -+ 00) VA&gt;O. (1.4.3)

Defmition. A measurable [BaireJ function f&gt;O satisfying (1.4.3) is called regularly varying [Baire regularly varyingJ of index p; we write f E Rp UEBRpJ.

We write

for the class ofall regularly varying functions; BR is defined similarly. Ro[BRoJ is the class of slowly varying [Baire slowly varyingJ functions considered earlier.

Part (iii) of the Characterisation Theorem, with Lemma 1.3.2, gives the valuable

- Corollary 1.4.2. If fER then there exists X~O such that f and Ilf are locally bounded and locally integrable on [X, 00).


The definition and principal properties of regularly varying functions are due to Karamata (1930) in the case of continuous functions, Korevaar et al. (1949) for measurable functions; use ofthe Baire property in this context is due to Matuszewska (1965). Various earlier attempts in similar directions had been made; for instance, Schmidt (1925) defined radial sequences (gestrahlte Foigen) which are related to regular variation. P6lya (1917) and Landau (1911) obtained results under monotonicity restrictions, and the work of Petrini (1916), Faber (1917), and Schur (1930) is also relevant.

It is sometimes convenient to transfer attention from infinity to the origin; thus if f is positive,

f(Ax)lf(x) -+ AP (x!O) VA&gt;O and, for instance, f is measurable, we say f is regularly varying (on the right) at the origin with index p, fERp(O+). This is equivalent to saying f(l/x)ER_p.

3. Other characterisation theorems We tum now to a different type of result in which, at the cost of imposing a side-condition on f, it suffices to assume the existence ofthe limit in (1.4.1) on an even smaller set, and we do not need to assume f measurable or Baire.

- Theorem 1.4.3. J#ite


g*(A) := lim sup f(Ax)/f(x)

X"" 00

and assume that

lim sup g*(A):::;;; 1. (1.4.4)

AU

1.4. The Characterisation Theorem

Then the following are equivalent (for a positive fitnction f):

- (i) there exists p E ~ such that f(),x)lf(x)-).,P (x-oo) '1),&gt;0,

19

- (ii) g(),).=limx.... cof(),x)lf(x) exists, finite, for all), in a set of positive measure [a non-meagre Baire set],
- (iii) g(),) exists, finite, for all ), in a dense subset of (0, (0),
- (iv) g(),) exists, finite, for), =),1,),2 with (log )'tl/log ),2 finite and irrational.


- Theorem 1.4.3 contains results of Seneta (1973), Theorem 2, Heiberg

(1971a). We prove it in a more general setting in Theorem 3.2.5: the proof of the special case here is no easier.

Inequality (1.4.4), a condition of'lim suplim sup' type, resembles but (we shall see) is strictly weaker than the corresponding 'limlimsupsup' condition of 'slow increase' type in the classical sense of R. Schmidt (1925). Slow increase (and the corresponding slow decrease) conditions play the role of Tauberian conditions in many Tauberian theorems; see § 1.7.6 below. Note also that, when (i) holds, g*(A)=g(A)= A.P trivially satisfies (1.4.4). Thus if we assume any of (iiHiv), (1.4.4) is necessary, as well as sufficient, for (i) to hold.

Alternatively, one could use 11f in the theorem in place off; then (1.4.4) becomes

lim infliminff(),x)/f(x)~ 1.

All x .... co

Thus, for Theorem 1.4.3, one needs a one-sidedcondition on f, restricting f

'above' or 'below'. We may without loss agree to restrict 'above' as in (1.4.4); we may always pass to this case by considering 11f for f if need be. The prototypeofthis situation is in Tauberian theory, when a one-sided condition suffices. Suppose (as is conventional) we work with restrictions below. Then slow decrease is necessary and sufficient for the implication from Cesaro convergence to ordinary convergence (Hardy (1949), Theorem 68).

4. Weak regular variation

There is an alternative approach in which, as in Theorem 1.4.3, the Cauchy functional equation and the assumption ofmeasurability or the Baire property are avoided, but a different side-condition is imposed on f.

- Theorem 1.4.4 (Seneta (1973». If f is positive, f and 11f are bounded on finite intervals far enough to the right, and


flAX)IftX) -+g(A)E(O, (0) (x -+ (0)

for all Ain a set ofpositive measure or non-meagre Baire set (in particular, in an interval), then there exists PE IR with

flAx)/f(x)-+AP (x-+oo) VA&gt;O. The proof depends on the following:

20 1. Karamata Theory

- Lemma 1.4.5 (Seneta (1973». If h is defined (real, finite) on some [X, 00), and h(x+l)-h(x)-+cE~ (x-+oo),


then h(x)/x -+·c (x -+ 00) if and only if h isbounded on finite intervals far enough to the right.

Proof. Fornecessity: choose 8&gt;0; then h(x) lies between x(c±e) for x~ X(8) say, so h is bounded on finite subintervals of [X(e), 00).

For sufficiency: by replacing h(x) by h(x) - ex we may assume e =0. Choose 8&gt; 0 and find X so large that \h\ is bounded (by M, say) on [X,X+1], and so that \h(x+ 1) -h(x)\ &lt;!efor all x~ X. Write n, b (= n(x), b(x» for the integer and fractional parts of x-X. Then for x&gt;X +1,

\h(x)\/x=\h(X +n+b)\/(X +n+b)

~Hen+\h(X+b)\)/n

~!e+M/n(x)

whichisless than 8for x sufficientlylarge. o

- Proof of Theorem 1.4.4. Let 8 be the subset ofAE (0,00) for which the limit as x -+ 00 of


- f(Ax)jf(x) exists. As before, 8 is a multiplicative subgroup of (0,00). As in the proofof


- Theorem 1.4.1,8=(0,00), and g(A) :=limA~oo f(Ax)/f(x) exists for all A&gt;O. Changing to additive notation as before, we thus have


h(x+u)-h(x) -+ k(u) (x -+ 00) \fuE~. First, take u&gt; O. If y:= x/u,

h(u(y+1»-h(uy)-+k(u) (y-+00). Since f is bounded on finite intervals far enough to the right, so is x H h(ux). Then using the lemma,

h(uy)/y -+ k(u) (y -+ 00), or

h(x)/x -+ k(u)/u (x -+ 00). This holds for each u&gt; 0, so the limit is independent ofu&gt; O. That is, for some constant p we have k(u)=pu for u&gt;O. For u&lt;O we have

h(x+\u\)-h(x) -+ -k(u) (x -+ 00) \fu&lt;O and by above the left tends to p\u\ = - pu. So k(u) = pu for all non-zero u, and trivially for u=O also. Thus k(u)=pu, g(A)=AP, as required. 0

The method of proof aJ?ove is based on that of Karamata (1933). However, Karamata passed from h(xA-l) - h(x) -+ e to h(x)/x -+ c without conditions. While for

- a discrete variable this is -inerely the regularity of Cesaro summability, Lemma 1.4.5 shows that further condifions are needed for a continuous variable, as was recognised by e.g. de Haan (1970), p. 3.


5. Discussion Forthe function hI constructed in the proofofTheorem 1.2.2, plainly11(x):= exp(hl(log x» satisfies the conditions of Theorem 1.4.4. Thus Theorem 1.4.4

1.5. Functions of regular variation 21

provides a non-trivial context in which the Characterisation Theorem holds but the Uniform Convergence and Representation Theorems do not. On the other hand, the Hamel pathology of § 1.1 provides multiplicative functions j(x) not of the form xP;for these,j(Ax)/f(x) :=j(A), so the UCT holds trivially, but the Characterisation Theorem does not.

To recapitulate: of the basic Uniform Convergence, Representation and Characterisation Theorems:

- (i) in the measurable and Baire cases all three hold,
- (ii) in the case of boundedness on finite intervals far enough to the right, only the third holds (the term 'weak regular variation' is sometimes used here), and so we cannot develop this case further.


Of the Baire and measurable cases, the latter is the usual one (and appears in the definition ofslowly varying function), as the relevant slowly varying function has often to appear as an integrand.

Observe also that if j(x)-g(x) as x .... 00 and the conclusion of one of the three theorems above holds for J, it holds for g. This gives a rather trite extension of these theorems in the measurable and Baire cases (though not in the case ofboundedness on finite intervals far enough to the right), and we will not pursue this here (but see §3.2 below).

Regular variation can be developed in more general settings than IR - see Appendix 1 for a survey - but the strength ofthe theory in the real-line case relies on its identification and deployment of the single real-valued index p of a regularly varying function, not present in such a simple form in most other settings. It is because ofthis that we have restricted attention to the real-line setting.

###### 1.5 Functions of regular variation

###### 1. Uniform convergence and representation

Now that we have not only slow but also regular variation at our disposal, we return to the Uniform Convergence and Representation Theorems and reexamine them in this setting.

If f varies regularly with index p, fERp, we have

j(x)=xPt(x)

=xPc(x)exp{fe(U)dU/U} (x~a)

- (1.5.1)
- (1.5.2)


for some a&gt;O, where c(x) --. CE(O, (0), e(x) --.0 as x --. 00. Thus j(x)= {c+o(1)} exp{f [P+O(1)]dU/U} (O&lt;c&lt; (0)

(re-defining f on some compact subset of (0,00) if necessary) gives a representation ofthegeneral f E Rp. The representation ofthefunction h(x) := 10gf(eX) corresponding to it as in § 1.4 is, writing d :=log C,

22 1. Karamata Theory

h(x)=d+o(l)+J:{p+o(l)}dy (dEIR). (1.5.2b)

One simple but useful consequence follows immediately from (1.5.2b) or

- Proposition 1.3.5(i).


Proposition 1.5.1. If f varies regularly with index p ioO, then as x --&gt; 00

f(x)--&gt; ° ifp&lt;0'

oo ifp&gt;O

{

In the UCT for slowly varying functions, we obtain uniformity in AE [a, b], O&lt;a~b&lt;oo. For regularly varying functions of index p&lt;O, we may take

- b= 00; for p&gt;O we may take a=O (in this last case, we are involved with fey) for arguments y right down to the origin. To obtain our conclusion we may have to modify f(x) on some interval (0, X), but this is barely a restriction as such modification does not alter regular variation). The result is due to Karamata (1930) in the continuous case; for the measurable case see Berman


(1973).

- Theorem 1.5.2 (Uniform Convergence Theorem for R). If f varies regularly with index p, then (in the case p&gt;O, assuming f bounded on each interval (0, X]),


f(h)/f(x) --&gt;,1P (x --&gt; 00) uniformly in A

on each [a,b] (O&lt;a~b&lt;oo) ifp=O, on each (0, b] (O&lt;b&lt; (0) if p&gt;O, on each [a, (0) (O&lt;a&lt; 00) if p&lt;O.

Proof The case p=0 is Theorem 1.2.1. We prove only the case p&gt; 0, the case

p&lt;°being handled similarly. In view ofTheorem 1.2.1 we may confine

attention to AE (0, 1].

Choose BE(O, 1), set i\:=(iB)l/P, then

(1.5.3) We may find Xl so that the functions in (1.5.1) satisfy

~c~c(x)~2c, B(X)~ 1 (X~Xl)' (1.5.4) Thus for 0&lt; A~A and x ~ XdA, (1.5.4) is satisfied both at x and AX, whence

- f(AX)lf(x)~4AP+l, and then (1.5.3) gives If(AX)lf(x)'-API&lt;B (O&lt;A~A,x~XdA). (1.5.5)


Set M :=suPo&lt;t&lt;;x,!(t)&lt;oo, then we may find X2 so that M/f(x)&lt;1B for all X~X2' Hence, again using (1.5.3),

If(AX)lf(x)-API&lt;€ (O&lt;A~A,X2~X~XdA). (1.5.6)

1.5. Functions of regular variation 23

For the slowly varying t(x):= f(x)/xPwe may by Theorem 1.2.1 find X 3 such that

Then

If(AX)/f(x) - APi=APlt(h)/t(x)-11

~e (A~A~ l,x~X3)'

On combining this with (1.5.5) and (1.5.6),

If(Ax)/f(x)-API ~2e (O&lt;A~ l,x~max(X2,X3»'

###### [J

yielding the desired uniformity.

2. Monotone equivalents

The next result gives a useful property of regular variation which follows easily: see Matuszewska (1962), Karamata (1930), pp. 45-6.

- Theorem 1.5.3. Let fERp, and choose a~O so that f is locally bounded on [a, 00). If p&gt;O then


- (i) lex) :=sup{f(t):a~t~x}"'f(x) (x --+ 00),
- (ii) [(x) :=inf{f(t): t~ x} '"f(x) (x --+ 00).


If p&lt;O then

sup{f(t):t~x}"'f(x) (x--+oo), inf{f(t):a~t~x}"f(x) (x--+oo).

ProofWeproveonlythep&gt;°case,thep&lt;°casebeingsimilar.

After suitable alteration of f on a finite interval (which does not affect regular variation of f, nor the desired conclusion), Theorem 1.5.2 gives uniformity on (0,1], whence

sup f(AX)/f(x) --+ sup AP (x --+ 00),

###### '&lt;E(0.1] ,(E(0,1]

that is, fix)'"f(x),giving (i); (ii) follows similarly. o

By Theorem 1.5.3, any function f varying regularly with non-zero exponent is asymptotic to a monotone function. In particular, ift is slowly varying and IX&gt;O, xat(x) is asymptotic to a non-decreasing function, x-at(x) to a nonincreasing one. Conversely, if t has this property for every IX&gt;0, it must be slowly varying (Matuszewska (1962»:

- Theorem 1.5.4. A (positive, measurable) function t is slowly varying if and only if, for everyIX&gt;0, there exists a non-decreasing function &lt;p and a non-increasing function t/J with


xat(x)-&lt;p(x), x-at(x)"'t/J(x) (x --+ 00). (1.5.7)

Proof The 'only if' part was proved above. For the 'if' part, for each 0(&gt;0 and 4J, ljJ as in (1.5.7), there exist functions C1(x),C2{X) ~ 1 as x ~ 00 with

t(x) = C1(x)x-"'4J{x) = c2(x)x"'ljJ{x).

###### For A&gt; 1,

C1(Ax) .,1-"'-t(Ax) . 4J(x)

Cl(X) - t(x) 4J(Ax) ~ t(Ax)/t(x) ~t{Ax) .ljJ(Ax)=c2(Ax) .A"'.

t(x) ljJ(x) C2{X)

Let x~ 00:

A-'" ~lim inft{Ax)/t{x) ~lim sup t{Ax)/t{x) ~A&lt;Z.

x .... 00

Now let 0( ~ 0+: t(Ax)/t{x) ~ 1, and t is slowly varying as required. D

3. The Zygmund class The following definition is sometimes useful in applications.

Defmition (after Zygmund (1968». A (positive, measurable) function f belongs to the Zygmund class Z if, for every IX&gt;O, x·fix) is ultimately increasing and x-"l(x) is ultimately decreasing.

- Theorem 1.5.5 (Bojanic &amp; Karamata (1963a». The Zygmund class coincides with that of the normalised slowly varying functions.


Proof Consider f in the Zygmund class. For each IX&gt;O let X. be such that x"l(x)j and x-"l(x)! on [X., (0). Let h(x):=logf(~), and T.:=!ogXa, then h(x)+lXx is nondecreasing, and h(x) -IXX non-increasing, on [Ta' (0).

For y&gt;x~ T1&gt;

-(y -x) :;;;;h(y) -hex) :;;;;(y -x), hence h is absolutely continuous on [Tl' (0), in the usual sense:

n

I Ih(Yk)- h(Xk)1&lt;e

k=l

for every finite family of disjoint subintervals {(Xk' Yk)} with L~ (Yk - Xk) &lt; bee). Therefore

hex)= h(Td+IX e(t)dt (T1:;;;;x&lt;(0)

###### T,

for some measurable function e( .), and e=h' almost everywhere in [Tl' (0). We may re-define e(x) :=0 where h'(x) does not exist. The defining property of T. implies that -1X:;;;;h'(x):;;;;1X for every x&gt; T. at which h'(x) exists. Thus e(x) -+ 0 as x -+ 00. So

fiX)=fiXl)exp{!:. e(lOgU)dU/U} (X~Xl)'

which expresses f as normalised slowly varying.

Conversely, it is easy to see that every normalised slowly varying function is in the Zygmund class. 0

4. Potter bounds Theorem 1.5.3 has other useful consequences. The next result (which is actually equivalent to Theorem 1.5.3) concerns global bounds for f(y)/f(x), extending Potter (1942):

- Theorem 1.5.6 (Potter's Theorem)


- (i) If t is slowly varying then for any chosen constants A&gt; 1, 15&gt;0 there exists X =X(A,!5) such that

t(y)/t(x) ~A max{(y/x)6, (Y/X)-b} (x;?; X, y;?;X).

- (ii) If, further, t is bounded away from 0 and 00 on every compact subset of [0, (0), then for every 15&gt;0 there exists A'=A'(!5)&gt; 1 such that

t(y)/t(x)~A' max{(y/x)6, (y/x)-t5} (x&gt;O, y&gt;O).

- (iii) If f is regularly varying of index p then for any chosen A&gt; 1, 15&gt;0 there exists X = X(A,!5) such that


f(y)/f(x) ~A max{(y/x)PH, (y/x)P-t5} (x;?; X, y;?;X). Proof

- (i) This follows at once from the Representation Theorem or Theorem 1.5.3.
- (ii) Pick A&gt; 1, 15&gt;0, and let X be such that (i) holds. By local boundedness there exists A*;?; 1 such that

t(y)/t(x)~A* (O~x~X,O~y~X).

Then for O&lt;x~X ~y,

t(y)= t(y) .t(X) ~A(L)t5A* ~AA*(~)t5 t(x) t(X) t(x) "" X "" x'

and similarly for O&lt;y~X&lt;x,

t(y)/t(x) ~ AA*(y/x)-15. Combining, (ii) follows with A'.= AA*.

- (iii) Immediate from (i).


###### o

5. Properties

Regularly varying functions possess a number ofclosure properties, along the lines of those in Proposition 1.3.5. The reader may readily prove

Proposition 1.5.7

- (i) If j(x)ERp, then j(x)aERw
- (ii) If fiERp, (i= 1,2), f2(x) -&gt; 00 as x -&gt; 00, then ft(f2(X»ERp,P2'
- (iii) If J; E Rp, (i= 1,2), then ft +f2 ERp where P= max(pt, P2)'
- (iv) If fiERp, (i=1 to k) and r(xt, ... ,xd is a rational function with positive coefficients then r(ft(x), ... Jk(X» E R.


6. Karamata's Theorem (direct half) The asymptotic pehaviour ofintegrals ofregularly varying functions will be of importance later.

Proposition 1.5.S. If t is slowly varying, X is so large that t(x) is locally bounded in [X, (0), and a. &gt; -1, then

# J:tat(t)dt~xa+tt(x)/(a.+1) (x~(0).

Proof Choose i5 E(0,a.+1). With X(2, (5) as in Potter's Theorem, (i), take X':=max(X,X(2,b». Write

Jx'IXtat(t)dt/{xa+ It(X)}=Joet(ux)t(x)I[X'lx,l](u)u~dx,

then the integrand on the right tends pointwise to u~, and by Potter's Theorem is dominated by 2ua- o. By dominated convergence, the integral converges to J~ uadu= 1/(a.+ 1). We thus have the result, apart from X having been increased to X'. Since, in the result, the right-hand side tends to 00, we may alter X' to X in the left. D

The result remains true for rJ.= - 1 in the sense that then

- 1 IXt(t)dtlt-&gt; 00,

(1.5.8)

t(x) x

but what is more important here is that the integral is now slowly, rather than regularly, varying. (We shall see in Chapter 3 that actually the integral is, more precisely, a de Haan function, to be defined in that chapter).

- Proposition 1.5.9a. Let t be slowly varying and choose X so that tE~~c[X, 00). Then J~ t(t)dtlt is slowly varying and (1.5.8) holds. Proof. We first prove (1.5.8). Choose CE(O, 1) arbitrarily; then


l(x):=J:t(t)dtlt

~ f~t(t)dtlt for largeenough x

=ft(xt)dtlt ~t(x)fdtlt

by the VCT. Thus

lim inf1(x)/t(x)~log(l/c), and as c is arbitrarily small, 1(x)/t(x) -+ 00 follows.

Next, by Lemma 1.3.2 we can find Y~X so that t, hence also 1, is locally bounded away from 0 on [Y, (0). Write e(x).= t(x)f1(x); then e(x) -+ 0 as x -+ 00, and

l'(x)=t(x)/x=e(x)l(x)jx a.e. on [Y, (0). So 1'(x)/1(x)= e(x)/x a.e. Now 1is (locally) absolutely continuous, hence so is log 1. Integrate:

1(x)=1(Y)exp{!:e(t)dt/t},

givingslow variationof 1bythe RepresentationTheorem. o With t slowly varying, I'" t(t)dt/t mayor may not converge. In the case of

convergence, slow variation of I~ t(t)dt/t is trivial; a more interesting result is

- Proposition 1.5.9b.If t is slowlyvaryingand I'"t(t)dt/t&lt;00, then Iit(t)dt/t is slowly


varying, and

#### 1 r'"

t(x) Jx t(t)dt/t -+ 00 (x -+ (0). (1.5.9)

This may be proved by an argument analogous to that above; cf. Potter (1942), Feller (1971), Chapter VIII, §9, Bingham &amp; Doney (1974), §2.

There is also an analogue of Proposition 1.5.8 in which we integrate up to infinity:

Proposition1.5.10.1f t is slowlyvaryinganda&lt; - 1thenf'0 t"t(t)dt converges

and

xd1t(X)

J;'t"t(t)dt -+ -a -1 (x -+ 00).

J:t"t(t)dt+_1_=f00{f(UX)-UP}UP-1dU.

Proof. Let P'=1(a+ 1)&lt;0, then f(x) '=X1(dl)t(X) eRp• Now

xd1t(X) a+ 1 1 f(x)

On the right, as x -+ 00 the bracketed term tends to zero uniformly in u, by Theorem 1.5.2. Since UP-I is integrable over (1, 00), the integral tends to

O. 0

The way to remember Proposition 1.5.8 is that t(t) can be taken outofthe integral as if it were t(x): thus

J:t«/'(t)dt-t(x)J:t«dt (x-+(0);

similarly for Proposition 1.5.10.

Forlater use, it is convenient to summarise Propositions 1.5.8-tO in slightly different form.

- Theorem 1.5.11 (Karamata's Theorem; direct half). Let f vary regularly with index p, and be locally bounded in [X, (0). Then

- (i) for any a~ -(p+ 1),

XU+If(x)IJ:tUf(t)dt-+a+p+1 (x-+(0);

- (ii) for any a&lt; - (p +1) (and for a= - (p+1) if fro t-(P+l&gt;J(t)dt&lt; (0) xU+1f(X)/£ro tUf(t)dt-+ -(a+p+l) (x-+ (0).


7. Asymptotic inversion and conjugacy Iff is defined and locally bounded on [X, (0), and tends to 00 as x -+ 00, the generalised inverse

f+-(x) :=inf{YE [X, oo):f(y»x} is defined on [f(X), (0) and is monotone increasing to 00.

- Theorem 1.5.12. If fERa with 0(&gt;0, there exists gER1/awith f(g(x»~g(f(x»"'x (x -+ (0).


- (1.5.10)
- (1.5.11)


Here 9 (an 'asymptotic inverse' off) is determined uniquely to within asymptotic equivalence, and one version of 9 is f+-·

Proof By (1.5.1),f(x)~fl (x):= x"t1(x) where tl is as in Theorem 1.3.3. Thus h(x):=logfl(eX) has h'(x) -+ 0(&gt;0 as x -+ 00.. So h on some [X, (0) has inverse h+-, with h+-'(x) -+ 1/0( as x -+ 00. Define g(x) :=exph+-(log x) (on [d'(X), 00», then gER1/aand

fl (g(x»=g(fl (x»=x for large x. From this, f(g(x»~x immediately, and g(f(x»"'x by the VCT, yielding (1.5.11). Ifgo is anotherfunction with go(x)-+ 00 andf(go(x» '"x then

- g(f(go(x)))"'g(x) since gER1/a, hence go"'g by (1.5.11). Thus 9 is asymptotically unique.


To see that f+- may be used for 9 it suffices by the last remarks above to show f(f+-(x»"'x.

Choose A&gt; 1, A&gt; 1, t5 E(0,00), then by Potter's Theorem there exists Uo such that

A -1A-a-~f(v) ~j(u) ~AAaHf(v) "tv E [A -lU, AU], u~ Uo. Choose x so large that f+-(x) ~ uo, then by definition of f+- there exists yE [!+-(x), Af+-(x)] such that f(y) &gt; x, and there exists y' E[A -If+-(x),f+-(x)] such that f(y')~x. Taking u above to be f+-(x), and v to be y and then y', we get

So the lim sup and liminf as x --+ 00 of f(f+-(x))/x lie between AJ..~H and its reciprocal. Let A, J..!1, hence f(f+-(x))/x --+ 1. D

- Theorem 1.5.13 (de Bruijn (1959)). If t varies slowly, there exists a slowly varying function t#, unique up to asymptotic equivalence, with


t(x)t#(xt(x)) --+ 1, t#(x)t(xt#(x)) --+ 1 (x --+ 00); then t# # '" t.

(1.5.12)

Proof. Existence and asymptotic uniqueness of t# follow from Theorem 1.5.12 on taking 0(= l,f(x) = xt(x), g(x)=xt#(x). That t# # '" tfollows by the symmetry between f and g. D

The slowly varying function t# is the de Bruijn conjugate of t; (t, t#) is a conjugate pair. Such pairs are of common occurrence in problems connected with asymptotic inversion. Two typical areas ofapplication, considered later, involve Laplace's method for the asymptotics of Laplace transforms, and domain-of-attraction problems in probability theory.

The reader may readily verify the following

Proposition 1.5.14. If (t, t#) is a pair of conjugate slowly varying functions, A, B, 0( &gt;0, each of the following is also such a pair:

(t(Ax), t#(Bx)), (At(x), A -It#(X)),

({t(x~W/~, {t#(x~W/~).

We have seen above that the conjugacy relation between t and t# is essentially what is involved in the asymptotic inversion offunctions in Ri . The analogous result for an arbitrary positive index is:

Proposition1.5.15. Leta, b&gt;O, let fix)'" xabta(xb)where t is slowly varying,and let g be an asymptotic inverse of f as in Theorem 1.5.12. Then

g(x) '"x.Tt#i(x;) (x --+ 00).

Note. The converse also holds, by the symmetry of asymptotic inversion and conjugacy.

Proof. If F has asymptotic inverse G as in Theorem 1.5.12 then immediately Fae) has asymptotic inverse (Gilbe1a). Take F(x)=xt(x), G(x)=xt#(x). D

Methods of calculating t# are in §5.2 and Appendix 5.

30 1. Karamata Theory

1.6 Karamata's Theorem

1. Converse half

- Theorem 1.5.11 tells us in detail how slowly varying functions behave when multiplied by powers and integrated. It is a remarkable fact that such behaviourcan only arise in the case of regular variation - that is, in the context ofTheorem 1.5.11. This is of fundamental importance; the continuous case is due to Karamata (1930), the measurable case to de Haan (1970).
- Theorem 1.6.1 (Karamata's Theorem; converse half). Let f be positive and locally integrable in [X, os).


(0 If for some a&gt; - (p + 1),

X&lt;J+lj(X)/Ifxxt"f(t)dt4 a+p+l (x--&gt;Xl),

then f varies regularly with index p. (ii) If for some a&lt; _. (p + 1)

x"+If(x)If)t"f(t)dt-+--(CT+P+1) (x--&gt;Xl),

then again f varies regularly with index p. Proof

(i) Write g(x) :=xa+lf(x)/S~ t~f(t)dt. Pick Y&gt;X, then

J:g(t)dt/t=IOg{f:t~f(t)dt/C} (x&gt;Y),

where C:= S~ t"f(t)dt. This is from both sides being absolutely continuous, with the same derivative. Then

j(x)=x--a-1g(x)J:t"f(t)dt

=Cx-a --lg(X) exp{f g(t)dt/t}

=Cy-,,-lg(X) exp{f: [g(t)--a-lJdt/t}.

But we are given g(x)-CT--l--&gt; p, so regular variation of f with index p follows by the Representation Theorem; see (1.5.2).

(ii) Defining g(x) :=x,,+lf(x)/S: t"f(t)dt this time, we find for x&gt;X that

J:g(t)dt/t=lOg{f)t(Jf(t)dtIloot"f(t)dt}

whence, by an argument like that above,

