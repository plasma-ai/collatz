# Decision Algorithms

for Ostrowski-Automatic Sequences


Aseem Baranwal


Supervised by Jefrey Shallit


School of Computer Science
University of Waterloo


Acknowledgements


This work would not have been possible without


      - Jeffrey Shallit,

      - Luke Schaeffer,

      - Hamoon Mousavi,

      - Narad Rampersad, and

      - many others for discussions, feedback and reviews.



1/47


What is this about?


      - We extend the notion of _k_ -automatic sequences (Schaeffer,
Shallit, Mousavi, Du, Allouche, Rowland) to Ostrowski-automatic
sequences

      - We develop a procedure to computationally decide certain
combinatorial and enumeration questions about these
sequences that can be expressed as predicates in first-order
logic.



2/47


Preliminaries


Numeration system


A numeration system is a triple _N_ = (Σ _, L, fN_ )


      - a finite alphabet Σ



3/47


Preliminaries


Numeration system


A numeration system is a triple _N_ = (Σ _, L, fN_ )


      - a finite alphabet Σ

      - a language _L ⊆_ Σ _[∗]_



3/47


Preliminaries


Numeration system


A numeration system is a triple _N_ = (Σ _, L, fN_ )


      - a finite alphabet Σ

      - a language _L ⊆_ Σ _[∗]_

      - an onto function _fN_ : Σ _[∗]_ _→_ N



3/47


Preliminaries


Numeration system


A numeration system is a triple _N_ = (Σ _, L, fN_ )


      - a finite alphabet Σ

      - a language _L ⊆_ Σ _[∗]_

      - an onto function _fN_ : Σ _[∗]_ _→_ N



3/47


Preliminaries


Numeration system


A numeration system is a triple _N_ = (Σ _, L, fN_ )


      - a finite alphabet Σ

      - a language _L ⊆_ Σ _[∗]_

      - an onto function _fN_ : Σ _[∗]_ _→_ N


_w_ _∈_ _L_ is a representation for _N ≥_ 0 if _fN_ ( _w_ ) = _N_ .

Notation: [ _w_ ] _N_ = _fN_ ( _w_ ).



3/47


Preliminaries


Numeration system


A numeration system is a triple _N_ = (Σ _, L, fN_ )


      - a finite alphabet Σ

      - a language _L ⊆_ Σ _[∗]_

      - an onto function _fN_ : Σ _[∗]_ _→_ N


_w_ _∈_ _L_ is a representation for _N ≥_ 0 if _fN_ ( _w_ ) = _N_ .

Notation: [ _w_ ] _N_ = _fN_ ( _w_ ).

Example

Standard base- _b_ number system: (Σ _b,_ Σ _[∗]_ _b_ _[,][ f][b]_ [)][.]



_fb_ = [ _an−_ 1 _an−_ 2 _· · · a_ 0] _b_ =


e.g.: [31]8 = [25]10.




- _aib_ _[i]_ _._

0 _≤i<n_



3/47


Preliminaries















4/47


Preliminaries



















4/47


Preliminaries



















4/47


Preliminaries

























4/47


Preliminaries


Convergents

For a real _α_ = [ _d_ 0; _d_ 1 _, d_ 2 _, . . ._ ],



5/47


Preliminaries













5/47


Preliminaries













5/47


Preliminaries















Ostrowski numeration system


Named after Alexander Markowich Ostrowski (1922).


Use continued fraction of an irrational _α_ to represent integers.



5/47


Preliminaries













6/47


Preliminaries













6/47


Preliminaries













Unique representation

A representation [ _ak−_ 1 _ak−_ 2 _· · · a_ 0] _α_ = [�] _i_ _[a][i][q][i]_ [is][ canonical][ if]


  - 0 _≤_ _a_ 0 _< d_ 1,

  - 0 _≤_ _ai_ _≤_ _di_ +1, for _i ≥_ 1, and

  - for all _i ≥_ 1, if _ai_ = _di_ +1 then _ai−_ 1 = 0.



6/47


Automatic sequences


Automatic sequence

A sequence a = ( _an_ ) _n≥_ 0 is automatic if there exists a DFAO _M_ and a
number system _N_, such that _M_ ([ _n_ ] _N_ ) = a[ _n_ ].



7/47


Automatic sequences


Automatic sequence

A sequence a = ( _an_ ) _n≥_ 0 is automatic if there exists a DFAO _M_ and a
number system _N_, such that _M_ ([ _n_ ] _N_ ) = a[ _n_ ].


The Thue-Morse sequence t = _t_ 0 _t_ 1 _t_ 2 _· · ·_ = `01101001` _· · ·_ is given by
the DFAO below, where _tn_ is the output associated with the state
reached on completely reading _n_ in base 2.


Figure 1: DFAO computing the Thue-Morse sequence t.



7/47


Decidability


      - The logical theory Th(N _,_ +) is decidable.

      - Büchi showed that adding _Vk_ ( _n_ ) = _k_ _[e]_, where _e_ = max _{i_ : _k_ _[i]_ _|n}_
maintains decidability.


Theorem 1

There exists an algorithm that, given a proposition _P_ phrased using
only _∀, ∃,_ + _, −_, comparisons, logical operations, and indexing into
one or more automatic sequences, will decide the truth of _P_ .



8/47


Decidability


      - The logical theory Th(N _,_ +) is decidable.

      - Büchi showed that adding _Vk_ ( _n_ ) = _k_ _[e]_, where _e_ = max _{i_ : _k_ _[i]_ _|n}_
maintains decidability.


Theorem 1

There exists an algorithm that, given a proposition _P_ phrased using
only _∀, ∃,_ + _, −_, comparisons, logical operations, and indexing into
one or more automatic sequences, will decide the truth of _P_ .


      - Schaeffer and Shallit (2012) showed that this is possible for
_k_ -automatic sequences.

      - Hamoon Mousavi implemented the decision procedures in
`Walnut` (2016).



8/47


Example for the standard case


Goal

We need an automaton that reads in 3 inputs _x, y, z_ in parallel, and
accepts if and only if _x_ + _y_ = _z_ .



9/47


Example for the standard case


Goal

We need an automaton that reads in 3 inputs _x, y, z_ in parallel, and
accepts if and only if _x_ + _y_ = _z_ .


Define:


_x_ = _xb−_ 1 _· · · x_ 0 _,_

_y_ = _yb−_ 1 _· · · y_ 0 _,_

_z_ = _zb−_ 1 _· · · z_ 0 _,_

_wi_ = _zi −_ ( _xi_ + _yi_ ) for 0 _≤_ _i < b._


Figure 2: Base- _k_ adder automaton.



9/47


Example for the standard case


Goal

We need an automaton that reads in 3 inputs _x, y, z_ in parallel, and
accepts if and only if _x_ + _y_ = _z_ .


Define:


_x_ = _xb−_ 1 _· · · x_ 0 _,_

_y_ = _yb−_ 1 _· · · y_ 0 _,_

_z_ = _zb−_ 1 _· · · z_ 0 _,_

_wi_ = _zi −_ ( _xi_ + _yi_ ) for 0 _≤_ _i < b._




- Transition _r_ _→_ _s_
is of the form _−rk_ + _s_ .



Figure 2: Base- _k_ adder automaton.



9/47


Example for the standard case


Goal

We need an automaton that reads in 3 inputs _x, y, z_ in parallel, and
accepts if and only if _x_ + _y_ = _z_ .


Define:


_x_ = _xb−_ 1 _· · · x_ 0 _,_

_y_ = _yb−_ 1 _· · · y_ 0 _,_

_z_ = _zb−_ 1 _· · · z_ 0 _,_

_wi_ = _zi −_ ( _xi_ + _yi_ ) for 0 _≤_ _i < b._




- Transition _r_ _→_ _s_
is of the form _−rk_ + _s_ .

- Example:

[0100]2 + [0110]2 = [1010]2.



Figure 2: Base- _k_ adder automaton.



9/47


Example for the standard case


      - Define state _r_ such that reading _wi−_ 1 _· · · w_ 0 while in state _r_ leads
to an accepting state iff [�] 0 _≤j<i_ _[w][j][k][j]_ [=] _[ −][rk][i]_ [.]



10/47


Example for the standard case


      - Define state _r_ such that reading _wi−_ 1 _· · · w_ 0 while in state _r_ leads
to an accepting state iff [�] 0 _≤j<i_ _[w][j][k][j]_ [=] _[ −][rk][i]_ [.]

      - Separate out the first transition:



_wi−_ 1 _k_ _[i][−]_ [1] +


= _⇒_




 - _wjk_ _[j]_ = _−rk_ _[i]_

0 _≤j<i−_ 1

 - _wjk_ _[j]_ = ( _rk −_ _s_ ) _k_ _[i][−]_ [1] _−_ _rk_ _[i]_

0 _≤j<i−_ 1

= _−sk_ _[i][−]_ [1] _._



10/47


Core Framework


|Given:|Goal: recognize (x, y, z) s.t. x + y = z.|
|---|---|
|_α_<br>= [0;_ d_1_, d_2_, . . ._ ],<br>_x_<br>=_ xk−_1_ · · · x_0,<br>_y_<br>=_ yk−_1_ · · · y_0, and<br>_z_<br>=_ zk−_1_ · · · z_0.|• _w_ =_ wk−_1_ · · · w_0,<br>_wi_ =_ zi −_(_xi_ +_ yi_) for 0_ ≤i < k_.<br>• Automaton reads the pair (_d, w_).<br>• States are labelled (_r, s_).|



11/47


Core Framework

|Given:|Goal: recognize (x, y, z) s.t. x + y = z.|
|---|---|
|_α_<br>= [0;_ d_1_, d_2_, . . ._ ],<br>_x_<br>=_ xk−_1_ · · · x_0,<br>_y_<br>=_ yk−_1_ · · · y_0, and<br>_z_<br>=_ zk−_1_ · · · z_0.|• _w_ =_ wk−_1_ · · · w_0,<br>_wi_ =_ zi −_(_xi_ +_ yi_) for 0_ ≤i < k_.<br>• Automaton reads the pair (_d, w_).<br>• States are labelled (_r, s_).|



The adder automaton accepts the input _wi−_ 1 _wi−_ 2 _· · · w_ 0, starting from
state ( _r, s_ ), if and only if


     - _qjwj_ = _rqi−_ 1 + _sqi._

0 _≤j<i_



11/47


Core Framework

|Given:|Goal: recognize (x, y, z) s.t. x + y = z.|
|---|---|
|_α_<br>= [0;_ d_1_, d_2_, . . ._ ],<br>_x_<br>=_ xk−_1_ · · · x_0,<br>_y_<br>=_ yk−_1_ · · · y_0, and<br>_z_<br>=_ zk−_1_ · · · z_0.|• _w_ =_ wk−_1_ · · · w_0,<br>_wi_ =_ zi −_(_xi_ +_ yi_) for 0_ ≤i < k_.<br>• Automaton reads the pair (_d, w_).<br>• States are labelled (_r, s_).|



The adder automaton accepts the input _wi−_ 1 _wi−_ 2 _· · · w_ 0, starting from
state ( _r, s_ ), if and only if


     - _qjwj_ = _rqi−_ 1 + _sqi._

0 _≤j<i_


Naturally, the initial state must be (0 _,_ 0) to accept a valid addition.



11/47


The Adder



Figure 3: Ostrowski adder automaton.
12/47


Main Result


Main Theorem

If the automaton is to process an input of length _i_ : _wi−_ 1 _· · · w_ 0,
starting in the state ( _r, s_ ), then meaningful transitions from ( _r, s_ )
are of the form _wi−_ 1 = _r_ + _sdi −_ _t_, and the destination state is ( _s, t_ ).
Here, _r, s, t ∈{−_ 1 _,_ 0 _,_ 1 _}_ .



13/47


Main Result


Main Theorem

If the automaton is to process an input of length _i_ : _wi−_ 1 _· · · w_ 0,
starting in the state ( _r, s_ ), then meaningful transitions from ( _r, s_ )
are of the form _wi−_ 1 = _r_ + _sdi −_ _t_, and the destination state is ( _s, t_ ).
Here, _r, s, t ∈{−_ 1 _,_ 0 _,_ 1 _}_ .


Proof sketch:


      - Similar construction to the standard base- _k_ number system.

      - Look at how transitions change the required sum from the
remaining input.

      - Create corresponding destination states.



13/47


Proof: main result


After reading _wi−_ 1, the sum of the remaining input is bounded:




_−_ 2 _qi−_ 1 + 2 _≤_




 - _qjwj_ _≤_ _qi−_ 1 _−_ 1 _._

0 _≤j<i−_ 1



14/47


Proof: main result


After reading _wi−_ 1, the sum of the remaining input is bounded:




_−_ 2 _qi−_ 1 + 2 _≤_


- Upper bound:

    - _xj, yj_ = 0 for _j < i −_ 1,

    - [ _zi−_ 2 _· · · z_ 0] _α_ = _qi−_ 1 _−_ 1.

- Lower bound:




 - _qjwj_ _≤_ _qi−_ 1 _−_ 1 _._

0 _≤j<i−_ 1




- _zj_ = 0 for _j < i −_ 1,

- [ _xi−_ 2 _· · · x_ 0] _α_ = [ _yi−_ 2 _· · · y_ 0] _α_ = _qi−_ 1 _−_ 1.



14/47


Proof: main result


Separate out the immediate next transition:


_−_ 2 _qi−_ 1 + 2 _≤_ ( _rqi−_ 1 + _sqi_ ) _−_ _wi−_ 1 _qi−_ 1 _≤_ _qi−_ 1 _−_ 1 _._



15/47


Proof: main result


Separate out the immediate next transition:


_−_ 2 _qi−_ 1 + 2 _≤_ ( _rqi−_ 1 + _sqi_ ) _−_ _wi−_ 1 _qi−_ 1 _≤_ _qi−_ 1 _−_ 1 _._


For the upper bound on _wi−_ 1 we have


_wi−_ 1 _qi−_ 1 _≤_ _rqi−_ 1 + _sqi_ + 2 _qi−_ 1 _−_ 2

_≤_ _rqi−_ 1 + _s_ ( _diqi−_ 1 + _qi−_ 2) + 2 _qi−_ 1 _−_ 2

_≤_ ( _r_ + _sdi_ + 2) _qi−_ 1 + _sqi−_ 2 _−_ 2 _._



15/47


Proof: main result


Separate out the immediate next transition:


_−_ 2 _qi−_ 1 + 2 _≤_ ( _rqi−_ 1 + _sqi_ ) _−_ _wi−_ 1 _qi−_ 1 _≤_ _qi−_ 1 _−_ 1 _._


For the upper bound on _wi−_ 1 we have


_wi−_ 1 _qi−_ 1 _≤_ _rqi−_ 1 + _sqi_ + 2 _qi−_ 1 _−_ 2

_≤_ _rqi−_ 1 + _s_ ( _diqi−_ 1 + _qi−_ 2) + 2 _qi−_ 1 _−_ 2

_≤_ ( _r_ + _sdi_ + 2) _qi−_ 1 + _sqi−_ 2 _−_ 2 _._


We analyze this in two cases:


      - _s_ = 1, and

      - _s ∈{−_ 1 _,_ 0 _}_ .



15/47


Proof: main result


      - For _s_ = 1, we have


_wi−_ 1 _qi−_ 1 _≤_ ( _r_ + _di_ + 2) _qi−_ 1 + _qi−_ 2 _−_ 2 _._



16/47


Proof: main result


      - For _s_ = 1, we have


_wi−_ 1 _qi−_ 1 _≤_ ( _r_ + _di_ + 2) _qi−_ 1 + _qi−_ 2 _−_ 2 _._


Since _wi−_ 1 = _zi−_ 1 _−_ ( _xi−_ 1 + _yi−_ 1), we have that _wi−_ 1 _≤_ _di_ .



16/47


Proof: main result


      - For _s_ = 1, we have


_wi−_ 1 _qi−_ 1 _≤_ ( _r_ + _di_ + 2) _qi−_ 1 + _qi−_ 2 _−_ 2 _._


Since _wi−_ 1 = _zi−_ 1 _−_ ( _xi−_ 1 + _yi−_ 1), we have that _wi−_ 1 _≤_ _di_ .
Hence, for _r_ _∈{−_ 1 _,_ 0 _,_ 1 _}_, we have


_wi−_ 1 _≤_ _r_ + _di_ + 1 _._



16/47


Proof: main result


      - For _s_ = 1, we have


_wi−_ 1 _qi−_ 1 _≤_ ( _r_ + _di_ + 2) _qi−_ 1 + _qi−_ 2 _−_ 2 _._


Since _wi−_ 1 = _zi−_ 1 _−_ ( _xi−_ 1 + _yi−_ 1), we have that _wi−_ 1 _≤_ _di_ .
Hence, for _r_ _∈{−_ 1 _,_ 0 _,_ 1 _}_, we have


_wi−_ 1 _≤_ _r_ + _di_ + 1 _._


      - For _s ∈{−_ 1 _,_ 0 _}_, we have


_wi−_ 1 _qi−_ 1 _≤_ ( _r_ + _sdi_ + 2) _qi−_ 1 + _sqi−_ 2 _−_ 2

_<_ ( _r_ + _sdi_ + 2) _qi−_ 1
= _⇒_ _wi−_ 1 _≤_ _r_ + _sdi_ + 1 _._



16/47


Proof: main result


For the lower bound:


_wi−_ 1 _qi−_ 1 _≥_ _rqi−_ 1 + _sqi −_ _qi−_ 1 + 1

_≥_ _rqi−_ 1 + _sdiqi−_ 1 + _sqi−_ 2 _−_ _qi−_ 1 + 1

_≥_ ( _r_ + _sdi −_ 1) _qi−_ 1 + _sqi−_ 2 + 1

= _⇒_ _wi−_ 1 _≥_ _r_ + _sdi −_ 1 _._



17/47


Proof: main result


For the lower bound:


_wi−_ 1 _qi−_ 1 _≥_ _rqi−_ 1 + _sqi −_ _qi−_ 1 + 1

_≥_ _rqi−_ 1 + _sdiqi−_ 1 + _sqi−_ 2 _−_ _qi−_ 1 + 1

_≥_ ( _r_ + _sdi −_ 1) _qi−_ 1 + _sqi−_ 2 + 1

= _⇒_ _wi−_ 1 _≥_ _r_ + _sdi −_ 1 _._


Therefore, we have the following bounds on _wi−_ 1.


_r_ + _sdi −_ 1 _≤_ _wi−_ 1 _≤_ _r_ + _sdi_ + 1 _._



17/47


Proof: main result


For the lower bound:


_wi−_ 1 _qi−_ 1 _≥_ _rqi−_ 1 + _sqi −_ _qi−_ 1 + 1

_≥_ _rqi−_ 1 + _sdiqi−_ 1 + _sqi−_ 2 _−_ _qi−_ 1 + 1

_≥_ ( _r_ + _sdi −_ 1) _qi−_ 1 + _sqi−_ 2 + 1

= _⇒_ _wi−_ 1 _≥_ _r_ + _sdi −_ 1 _._


Therefore, we have the following bounds on _wi−_ 1.


_r_ + _sdi −_ 1 _≤_ _wi−_ 1 _≤_ _r_ + _sdi_ + 1 _._


Hence, all transitions are of the form _r_ + _sdi −_ _t_ for _t ∈{−_ 1 _,_ 0 _,_ 1 _}_ .



17/47


Proof: main result


Consider transition _r_ + _sdi −_ _t_ from state ( _r, s_ ). Separate out the
immediate next transition, we have that


   - _qjwj_ + _wi−_ 1 _qi−_ 1 = _rqi−_ 1 + _sqi_

0 _≤j<i−_ 1

   - _qjwj_ = _rqi−_ 1 + _sqi −_ ( _r_ + _sdi −_ _t_ ) _qi−_ 1

0 _≤j<i−_ 1

= _s_ ( _diqi−_ 1 + _qi−_ 2) _−_ ( _sdi −_ _t_ ) _qi−_ 1
= _sqi−_ 2 + _tqi−_ 1 _._



18/47


Proof: main result


Consider transition _r_ + _sdi −_ _t_ from state ( _r, s_ ). Separate out the
immediate next transition, we have that


   - _qjwj_ + _wi−_ 1 _qi−_ 1 = _rqi−_ 1 + _sqi_

0 _≤j<i−_ 1

   - _qjwj_ = _rqi−_ 1 + _sqi −_ ( _r_ + _sdi −_ _t_ ) _qi−_ 1

0 _≤j<i−_ 1

= _s_ ( _diqi−_ 1 + _qi−_ 2) _−_ ( _sdi −_ _t_ ) _qi−_ 1
= _sqi−_ 2 + _tqi−_ 1 _._


This gives us the transition function,


_δ_ (( _r, s_ ) _, r_ + _sdi −_ _t_ ) = ( _s, t_ ), for all _r, s, t ∈{−_ 1 _,_ 0 _,_ 1 _}._



18/47


Walnut implementation


We implement the adder for the case where _α_ is a quadratic
irrational.



19/47


Walnut implementation


We implement the adder for the case where _α_ is a quadratic
irrational.


Why not for all _α_ ?



19/47


Walnut implementation


We implement the adder for the case where _α_ is a quadratic
irrational.


Why not for all _α_ ?


      - An adder in Walnut reads 3 inputs.



19/47


Walnut implementation


We implement the adder for the case where _α_ is a quadratic
irrational.


Why not for all _α_ ?


      - An adder in Walnut reads 3 inputs.

      - For quadratic irrational _α_, the c.f. is ultimately periodic.



19/47


Walnut implementation


We implement the adder for the case where _α_ is a quadratic
irrational.


Why not for all _α_ ?


      - An adder in Walnut reads 3 inputs.

      - For quadratic irrational _α_, the c.f. is ultimately periodic.









19/47


Applications


We apply the developed procedures to several problems in
combinatorics on words.


1. Repetition threshold for balanced words.

2. Critical exponent of rich words.

3. Avoiding antisquares in binary words.

4. Deciding properties of Lucas words.



20/47


Balanced words


Balanced word

A word _w_ over Σ is balanced if, for all equal-length pair of factors
_u, v_ of _w_, we have _||u|a −|v|a| ≤_ 1 for all letters _a_ .



21/47


Balanced words


Balanced word

A word _w_ over Σ is balanced if, for all equal-length pair of factors
_u, v_ of _w_, we have _||u|a −|v|a| ≤_ 1 for all letters _a_ .


Period

The word _w_ = `alfalfa` has three periods: 3 _,_ 6, and 7. The
corresponding exponents are 7 _/_ 3 _,_ 7 _/_ 6, and 1.



21/47


Balanced words


Balanced word

A word _w_ over Σ is balanced if, for all equal-length pair of factors
_u, v_ of _w_, we have _||u|a −|v|a| ≤_ 1 for all letters _a_ .


Period

The word _w_ = `alfalfa` has three periods: 3 _,_ 6, and 7. The
corresponding exponents are 7 _/_ 3 _,_ 7 _/_ 6, and 1.


Critical exponent

The critical exponent of an infinite word _w_, denoted _E_ ( _w_ ), is the
supremum of the set of all _e_ such that there exists a nonempty
factor of _w_ with exponent _e_ .



21/47


Balanced words


Sturmian words

A Sturmian word, denoted by c _α_ is produced as the limit of the
sequence of _standard words sn_ defined as follows:


_s_ 0 = 0 _,_ _s_ 1 = 0 _[d]_ [1] _[−]_ [1] 1 _,_ _sn_ = _s_ _[d]_ _n_ _[n]_ _−_ 1 _[s][n][−]_ [2] [for] _[ n][ ≥]_ [2] _[,]_


where [ _d_ 0 _, d_ 1 _, d_ 2 _, . . ._ ] is the continued fraction expansion of _α_ .



22/47


Balanced words


Sturmian words

A Sturmian word, denoted by c _α_ is produced as the limit of the
sequence of _standard words sn_ defined as follows:


_s_ 0 = 0 _,_ _s_ 1 = 0 _[d]_ [1] _[−]_ [1] 1 _,_ _sn_ = _s_ _[d]_ _n_ _[n]_ _−_ 1 _[s][n][−]_ [2] [for] _[ n][ ≥]_ [2] _[,]_


where [ _d_ 0 _, d_ 1 _, d_ 2 _, . . ._ ] is the continued fraction expansion of _α_ .


Previous work

Rampersad et al. (2018).


      - Constructed infinite balanced words x _k_ over Σ _k_ for 3 _≤_ _k ≤_ 10
using c _α_ and a characterization by Hubert.

      - Computed _E_ (x3) and _E_ (x4).

      - Proved that x3 _,_ x4 achieve the minimum possible repetition.



22/47


Balanced words
























|k|α<br>√|c.f.|
|---|---|---|
|3<br>4<br>5<br>6<br>7<br>8<br>9<br>10|2_ −_1<br>1_/ϕ_2<br>_√_<br>2_ −_1<br>(78_ −_2<br>_√_<br>6)_/_101<br>(63_ −_<br>_√_<br>10)_/_107<br>(23 +<br>_√_<br>2)_/_31<br>(23_ −_<br>_√_<br>2)_/_31<br>(109 +<br>_√_<br>13)_/_138|[0; 2]<br>[0; 2_,_ 1]<br>[0; 2]<br>[0; 1_,_ 2_,_ 1_,_ 1_,_ 1_,_ 1_,_ 1_,_ 2]<br>[0; 1_,_ 1_,_ 3_,_ 1_,_ 2_,_ 1]<br>[0; 1_,_ 3_,_ 1_,_ 2]<br>[0; 1_,_ 2_,_ 3_,_ 2]<br>[0; 1_,_ 4_,_ 2_,_ 3]|



23/47


Balanced words
























|k|α<br>√|c.f.|
|---|---|---|
|3<br>4<br>5<br>6<br>7<br>8<br>9<br>10|2_ −_1<br>1_/ϕ_2<br>_√_<br>2_ −_1<br>(78_ −_2<br>_√_<br>6)_/_101<br>(63_ −_<br>_√_<br>10)_/_107<br>(23 +<br>_√_<br>2)_/_31<br>(23_ −_<br>_√_<br>2)_/_31<br>(109 +<br>_√_<br>13)_/_138|[0; 2]<br>[0; 2_,_ 1]<br>[0; 2]<br>[0; 1_,_ 2_,_ 1_,_ 1_,_ 1_,_ 1_,_ 1_,_ 2]<br>[0; 1_,_ 1_,_ 3_,_ 1_,_ 2_,_ 1]<br>[0; 1_,_ 3_,_ 1_,_ 2]<br>[0; 1_,_ 2_,_ 3_,_ 2]<br>[0; 1_,_ 4_,_ 2_,_ 3]|









23/47


Balanced words


The words x _k_ are Ostrowski-automatic. To determine the critical
exponent:


      - Construct a DFAO producing x _k_ .

      - Assert with first-order predicates that the maximum possible
exponent of a factor in x _k_ is ( _k −_ 2) _/_ ( _k −_ 3).



24/47


Balanced words


The words x _k_ are Ostrowski-automatic. To determine the critical
exponent:


      - Construct a DFAO producing x _k_ .

      - Assert with first-order predicates that the maximum possible
exponent of a factor in x _k_ is ( _k −_ 2) _/_ ( _k −_ 3).


Observation

The DFAO are small in size if we do everything in LSD-first notation.



24/47


Commands


We create the numeration system and assert two first-order
statements. Example for x6:



25/47


Commands


We create the numeration system and assert two first-order
statements. Example for x6:


1. `ost` `ns6` `[0` `1` `2` `1` `1]` `[1` `1` `1` `2];`



25/47


Commands


We create the numeration system and assert two first-order
statements. Example for x6:


1. `ost` `ns6` `[0` `1` `2` `1` `1]` `[1` `1` `1` `2];`

2. There exists a factor that has exponent 4 _/_ 3.
```
     eval CritExp "?lsd_ns6 Ei,p
      (i>=1) & (p>=1) & (Aj (3*j<p) =>
      X6[i+j] = X6[i+j+p])";

```


25/47


Commands


We create the numeration system and assert two first-order
statements. Example for x6:


1. `ost` `ns6` `[0` `1` `2` `1` `1]` `[1` `1` `1` `2];`

2. There exists a factor that has exponent 4 _/_ 3.
```
     eval CritExp "?lsd_ns6 Ei,p
      (i>=1) & (p>=1) & (Aj (3*j<p) =>
      X6[i+j] = X6[i+j+p])";
```

3. There does not exist a factor that has exponent greater than 4 _/_ 3.
```
     eval CritExp "?lsd_ns6 Ẽ i,p
      (i>=1) & (p>=1) &
      (Aj (3*j<=p) => X6[i+j] = X6[i+j+p])";

```


25/47


Commands


Both predicates produce the `true` automaton for all 5 _≤_ _k ≤_ 8,
proving the result.

|k|States|Memory|Time|
|---|---|---|---|
|5<br>6<br>7<br>8<br>9<br>10|24<br>210<br>591<br>781<br>780<br>1458|2 GB<br>40 GB<br>150 GB<br>360 GB<br>—<br>—|30 seconds<br>5 minutes<br>45 minutes<br>2 hours<br>—<br>—|



Table 1: Computational statistics.



26/47


Factors: balanced words


Factors achieving the critical exponent.


      - The factor of x6 = 1203410530214 _· · ·_, x6[7 _.._ 10] = 0530, has
exponent 4/3.

      - The factor of x7 = 2031405216041 _· · ·_, x7[2 _.._ 6] = 03140, has
exponent 5/4.

      - The factor of x8 = 2340526713254 _· · ·_, x8[1 _.._ 6] = 234052, has
exponent 6/5.



27/47


Repetitions in infinite rich words


Rich words


      - A finite word _w_ is palindrome-rich, or simply _rich_ if it contains
_|w|_ nonempty distinct palindromic factors.

      - An infinite word is _rich_ if all of its factors are rich.



28/47


Repetitions in infinite rich words


Rich words


      - A finite word _w_ is palindrome-rich, or simply _rich_ if it contains
_|w|_ nonempty distinct palindromic factors.

      - An infinite word is _rich_ if all of its factors are rich.


Examples


      - The word 00010110 is rich – contains 8 distinct nonempty
palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.

      - The word 00101100 is not rich – only 7 distinct palindromes.



28/47


Repetitions in infinite rich words


Rich words


      - A finite word _w_ is palindrome-rich, or simply _rich_ if it contains
_|w|_ nonempty distinct palindromic factors.

      - An infinite word is _rich_ if all of its factors are rich.


Examples


      - The word 00010110 is rich – contains 8 distinct nonempty
palindromes: 0, 00, 000, 1, 010, 101, 11, 0110.

      - The word 00101100 is not rich – only 7 distinct palindromes.


Problem

What is the repetition threshold for infinite rich words over a
_k_ -letter alphabet?



28/47


Rich words


Known results



29/47


Rich words


Known results


      - Pelantová and Starosta (2013) showed that every infinite rich
word contains a square, implying that the repetition threshold is
greater than 2.



29/47


Rich words


Known results


      - Pelantová and Starosta (2013) showed that every infinite rich
word contains a square, implying that the repetition threshold is
greater than 2.

      - Vesti gave upper and lower bounds on the length of the longest
square-free rich words (2017). He also proposed the open
problem of determining the repetition threshold.



29/47


Rich words


Known results


      - Pelantová and Starosta (2013) showed that every infinite rich
word contains a square, implying that the repetition threshold is
greater than 2.

      - Vesti gave upper and lower bounds on the length of the longest
square-free rich words (2017). He also proposed the open
problem of determining the repetition threshold.


Our contributions


      - We make the first progress on Vesti’s problem by constructing a
binary word that achieves the repetition threshold.

      - Our approach is computation-based and utilizes the decision
procedures we implemented in `Walnut` .



29/47


Constructing the word


Morphisms

_φ_ : 0 _�→_ 01 _τ_ : 0 _�→_ 0
1 _�→_ 02 1 _�→_ 01
2 _�→_ 022 2 _�→_ 011



30/47


Constructing the word


Morphisms

_φ_ : 0 _�→_ 01 _τ_ : 0 _�→_ 0
1 _�→_ 02 1 _�→_ 01
2 _�→_ 022 2 _�→_ 011











30/47


Constructing the word


Morphisms

_φ_ : 0 _�→_ 01 _τ_ : 0 _�→_ 0
1 _�→_ 02 1 _�→_ 01
2 _�→_ 022 2 _�→_ 011











Remark: Currie et al. have proved that our word achieves the
repetition threshold.



30/47


Constructing The Automaton


Observation

The lengths _Li_ = _|τ_ ( _φ_ _[i]_ (0)) _|_ follow the recurrence relation:
_L_ 0 = 1 _, L_ 1 = 3 _,_ and _Li_ = 2 _Li−_ 1 + _Li−_ 2 for all _i ≥_ 2.



31/47


Constructing The Automaton


Observation

The lengths _Li_ = _|τ_ ( _φ_ _[i]_ (0)) _|_ follow the recurrence relation:
_L_ 0 = 1 _, L_ 1 = 3 _,_ and _Li_ = 2 _Li−_ 1 + _Li−_ 2 for all _i ≥_ 2.


The word r might be Pell-automatic.



31/47


Constructing The Automaton


Observation

The lengths _Li_ = _|τ_ ( _φ_ _[i]_ (0)) _|_ follow the recurrence relation:
_L_ 0 = 1 _, L_ 1 = 3 _,_ and _Li_ = 2 _Li−_ 1 + _Li−_ 2 for all _i ≥_ 2.


The word r might be Pell-automatic.


      - We require an automaton producing the word r for `Walnut` to
understand predicates involving r.

      - We create the adder automaton using the following command:
```
    ost pell [0] [2];

```


31/47


Constructing the DFAO


      - We construct the DFAO producing the word r using the L*
algorithm by Dana Angluin (1987).



32/47


Constructing the DFAO


      - We construct the DFAO producing the word r using the L*
algorithm by Dana Angluin (1987).

      - An induction based proof verifies that this DFAO produces the
same word as _τ_ ( _φ_ _[ω]_ (0)).



32/47


Constructing the DFAO


      - We construct the DFAO producing the word r using the L*
algorithm by Dana Angluin (1987).

      - An induction based proof verifies that this DFAO produces the
same word as _τ_ ( _φ_ _[ω]_ (0)).


Figure 4: Automaton for the infinite word r.



32/47


Fundamental predicates


Length- _n_ factors of `R` starting at indices _i_ and _j_ are equal.


`FactorEq` ( _i, j, n_ )

_∀k_ ( _k < n_ ) = _⇒_ `R` [ _i_ + _k_ ] = `R` [ _j_ + _k_ ]


Length- _n_ factor of `R` starting at index _i_ is a palindrome.


`Palindrome` ( _i, n_ )

_∀j ∀k_ ( _k < n_ ) = _⇒_ `R` [ _i_ + _k_ ] = `R` [ _n −_ 1 _−_ _k_ ]


The word `R` [ _i..i_ + _m −_ 1] occurs in the word `R` [ _j..j_ + _n −_ 1].


`Occurs` ( _i, j, m, n_ )

( _m ≤_ _n_ ) _∧_ ( _∃k_ ( _k_ + _m ≤_ _n_ ) _∧_ `FactorEq` ( _i, j_ + _k, m_ ))



33/47


Fundamental predicates


Length- _n_ factors of `R` starting at indices _i_ and _j_ are equal.


`FactorEq` ( _i, j, n_ ) 67 states

_∀k_ ( _k < n_ ) = _⇒_ `R` [ _i_ + _k_ ] = `R` [ _j_ + _k_ ]


Length- _n_ factor of `R` starting at index _i_ is a palindrome.


`Palindrome` ( _i, n_ ) 27 states

_∀j ∀k_ ( _k < n_ ) = _⇒_ `R` [ _i_ + _k_ ] = `R` [ _n −_ 1 _−_ _k_ ]


The word `R` [ _i..i_ + _m −_ 1] occurs in the word `R` [ _j..j_ + _n −_ 1].


`Occurs` ( _i, j, m, n_ ) 1715 states

( _m ≤_ _n_ ) _∧_ ( _∃k_ ( _k_ + _m ≤_ _n_ ) _∧_ `FactorEq` ( _i, j_ + _k, m_ ))



33/47


Verifying richness


Fact

An infinite word is rich if and only if all its factors are rich.
We could also look at only the prefixes instead of all factors.



34/47


Verifying richness


Fact

An infinite word is rich if and only if all its factors are rich.
We could also look at only the prefixes instead of all factors.


Theorem

(Glen et al.) A finite word _w_ is rich if and only if every prefix of _w_
has a unioccurrent palindromic suffix.



34/47


Verifying richness


Figure 5: Constructing the predicate `RichFactor` ( _i, n_ ).


`RichFactor` ( _i, n_ ):



35/47


Verifying richness


Figure 5: Constructing the predicate `RichFactor` ( _i, n_ ).


`RichFactor` ( _i, n_ ): _∀m,_ (1 _≤_ _m < n_ ) = _⇒_ ( _∃j,_ ( _i ≤_ _j < i_ + _m_ ) _∧_



35/47


Verifying richness


Figure 5: Constructing the predicate `RichFactor` ( _i, n_ ).


`RichFactor` ( _i, n_ ): _∀m,_ (1 _≤_ _m < n_ ) = _⇒_ ( _∃j,_ ( _i ≤_ _j < i_ + _m_ ) _∧_

`Palindrome` ( _j, i_ + _m −_ _j_ )



35/47


Verifying richness


Figure 5: Constructing the predicate `RichFactor` ( _i, n_ ).


`RichFactor` ( _i, n_ ): _∀m,_ (1 _≤_ _m < n_ ) = _⇒_ ( _∃j,_ ( _i ≤_ _j < i_ + _m_ ) _∧_

`Palindrome` ( _j, i_ + _m −_ _j_ ) _∧¬_ `Occurs` ( _j, i, i_ + _m −_ _j, m −_ 1))



35/47


Verifying richness


To determine if r is rich, we check if all its prefixes are rich.

```
  R_is_Rich
```

_∀n_ `RichFactor` (0 _, n_ ).


      - In `Walnut`, this predicate evaluates to true.

      - Conclusion – The infinite word r is rich.



36/47


Critical exponent


Problem

It is difficult to write a first-order predicate to determine the critical
exponent because it is an irrational number.



37/47


Critical exponent


Problem

It is difficult to write a first-order predicate to determine the critical
exponent because it is an irrational number.


Solution

Compute the critical exponent as the limit of a monotonic
expression for exponents.



37/47


Critical exponent


Problem

It is difficult to write a first-order predicate to determine the critical
exponent because it is an irrational number.


Solution

Compute the critical exponent as the limit of a monotonic
expression for exponents.


Overview


      - Compute periods of high powers ( _≥_ 5 _/_ 2).

      - Compute the maximal lengths associated with the high-power
periods above.



37/47


Critical exponent


Computing the critical exponent


First, compute periods _p_ such that the word r has factors with period
_p_ and exponent _>_ 5 _/_ 2.


`HighPowerPeriods` ( _p_ )

( _p ≥_ 1) _∧_ ( _∃i∀j_ (2 _j ≤_ 3 _p_ ) = _⇒_ `R` [ _i_ + _j_ ] = `R` [ _i_ + _j_ + _p_ ]).


Figure 6: Automaton for the predicate `HighPowerPeriods` .



38/47


Critical exponent


Compute pairs ( _n, p_ ) such that r has a factor of length _n_ + _p_ with
period _p_, which cannot be extended with the same period.


`MaximalReps` ( _n, p_ ) 17 states

_∃i_ ( _∀j_ ( _j < n_ ) = _⇒_ `R` [ _i_ + _j_ ] = `R` [ _i_ + _j_ + _p_ ]) _∧_ ( `R` [ _i_ + _n_ ] = `R` [ _i_ + _n_ + _p_ ]).



39/47


Critical exponent


Compute pairs ( _n, p_ ) such that r has a factor of length _n_ + _p_ with
period _p_, which cannot be extended with the same period.


`MaximalReps` ( _n, p_ ) 17 states

_∃i_ ( _∀j_ ( _j < n_ ) = _⇒_ `R` [ _i_ + _j_ ] = `R` [ _i_ + _j_ + _p_ ]) _∧_ ( `R` [ _i_ + _n_ ] = `R` [ _i_ + _n_ + _p_ ]).


Compute pairs ( _n, p_ ) where _p_ satisfies `HighPowerPeriods` and
_n_ + _p_ is the longest length of any factor with period _p_ .


`HighestPowers` ( _n, p_ )

`HighPowerPeriods` ( _p_ ) _∧_
`MaximalReps` ( _n, p_ ) _∧_
( _∀m_ `MaximalReps` ( _m, p_ ) = _⇒_ _m ≤_ _n_ ).



39/47


Critical exponent


Figure 7: Automaton for the predicate `HighestPowers` .



40/47


Critical exponent


Figure 7: Automaton for the predicate `HighestPowers` .


This automaton accepts pairs ( _n, p_ ) of the following formats:


1. �00� _∗_ �21��01��02��00���02��00�� _∗_,

2. �00� _∗_ �21��01��02��00���02��00�� _∗_ �01�.



40/47


Critical exponent


      - Case 1: �00� _∗_ �21��01��02��00���02��00�� _∗_, corresponds to:



_n_ = 2




- _P_ 2 _i_ = _P_ 2 _k_ +1 _−_ 1 _,_ _p_ = _P_ 2 _k_ + _P_ 2 _k−_ 1

1 _≤i≤k_




- Case 2: �00� _∗_ �21��01��02��00���02��00�� _∗_ �01�, corresponds to:



_n_ = 1 + 2




- _P_ 2 _i_ +1 = _P_ 2 _k_ +2 _−_ 1 _,_ _p_ = _P_ 2 _k_ +1 + _P_ 2 _k_

1 _≤i≤k_



41/47


Critical exponent


Substituting _m_ = 2 _k −_ 1 in case 1, and _m_ = 2 _k_ in case 2, we notice
that the expressions for the exponent coincide:



42/47


Critical exponent


Substituting _m_ = 2 _k −_ 1 in case 1, and _m_ = 2 _k_ in case 2, we notice
that the expressions for the exponent coincide:


_e_ = _[P][m]_ [+][2][ +] _[ P][m]_ [+][1][ +] _[ P][m][ −]_ [1]

_Pm_ +1 + _Pm_



= 2 + _[P][m]_ [+][1] _[ −]_ [1]

_Pm_ +1 + _Pm_



_._



42/47


Critical exponent


Substituting _m_ = 2 _k −_ 1 in case 1, and _m_ = 2 _k_ in case 2, we notice
that the expressions for the exponent coincide:


_e_ = _[P][m]_ [+][2][ +] _[ P][m]_ [+][1][ +] _[ P][m][ −]_ [1]

_Pm_ +1 + _Pm_



= 2 + _[P][m]_ [+][1] _[ −]_ [1]

_Pm_ +1 + _Pm_



_._



This expression is increasing with _m_, and tends to 2 +



This expression is increasing with _m_, and tends to 2 + 2 _/_ 2 as

_m →∞_ . Thus, the critical exponent,



_√_



_E_ (r) = 2 +



_√_

2
2 _[.]_



42/47


Antisquare avoidance


Definition

Antisquare: a finite word _xx_ _[′]_ where _x_ _[′]_ is the binary complement of _x_ .



43/47


Antisquare avoidance


Definition

Antisquare: a finite word _xx_ _[′]_ where _x_ _[′]_ is the binary complement of _x_ .


      - Example: 00101101.



43/47


Antisquare avoidance


Definition

Antisquare: a finite word _xx_ _[′]_ where _x_ _[′]_ is the binary complement of _x_ .


      - Example: 00101101.

      - Meaningful only for the binary alphabet.


Contribution

We construct an infinite binary word that avoids as many
antisquares as possible and has a small critical exponent.



43/47


Construction


Morphisms

_ϕ_ : 0 _�→_ 001 _τ_ : 0 _�→_ 0001
1 _�→_ 01, 1 _�→_ 01.



44/47


Construction


Morphisms

_ϕ_ : 0 _�→_ 001 _τ_ : 0 _�→_ 0001
1 _�→_ 01, 1 _�→_ 01.


Claim

The infinite word w = _τ_ ( _ϕ_ _[ω]_ (0)) does not have antisquares other
than 01 and 10, and has a small critical exponent.



44/47


Construction


Fibonacci automaton producing the word.


Figure 8: DFAO computing the infinite word w avoiding antisquares.



45/47


Absence of antisquares


The word w does not contain antisquares other than 01 and 10.


`AntisqLengths` ( _p_ )

( _p >_ = 1) _∧_ ( _∀_ ( _j < p_ ) _W_ [ _i_ + _j_ ] = _W_ [ _i_ + _j_ + _p_ ]).



46/47


Absence of antisquares


The word w does not contain antisquares other than 01 and 10.


`AntisqLengths` ( _p_ )

( _p >_ = 1) _∧_ ( _∀_ ( _j < p_ ) _W_ [ _i_ + _j_ ] = _W_ [ _i_ + _j_ + _p_ ]).


      - `AntisqLengths` accepts only 1 as the input



46/47


Absence of antisquares


The word w does not contain antisquares other than 01 and 10.


`AntisqLengths` ( _p_ )

( _p >_ = 1) _∧_ ( _∀_ ( _j < p_ ) _W_ [ _i_ + _j_ ] = _W_ [ _i_ + _j_ + _p_ ]).


      - `AntisqLengths` accepts only 1 as the input
_⇒_ only antisquares: 01 and 10.



46/47


Absence of antisquares


The word w does not contain antisquares other than 01 and 10.


`AntisqLengths` ( _p_ )

( _p >_ = 1) _∧_ ( _∀_ ( _j < p_ ) _W_ [ _i_ + _j_ ] = _W_ [ _i_ + _j_ + _p_ ]).


      - `AntisqLengths` accepts only 1 as the input
_⇒_ only antisquares: 01 and 10.

      - _E_ (w) = 2 + _φ_ . Computed using Walnut.
We claim that this is the repetition threshold for infinite binary
words avoiding antisquares of length _>_ 2.



46/47


Further directions



47/47


Further directions


1. Implementing the 4-input adder that also reads the partial
quotients in parallel.



47/47


Further directions


1. Implementing the 4-input adder that also reads the partial
quotients in parallel.

2. Generalizing the procedures to higher-order numeration
systems.


_qi_ = _qi−_ 1 + _qi−_ 2 (Fibonacci)

_qi_ = _aqi−_ 1 + _qi−_ 2 (Ostrowski)



_qi_ =






_i−n≤j<i_



_ajqj_ (Higher-order generalized)



47/47


Further directions


1. Implementing the 4-input adder that also reads the partial
quotients in parallel.

2. Generalizing the procedures to higher-order numeration
systems.


_qi_ = _qi−_ 1 + _qi−_ 2 (Fibonacci)

_qi_ = _aqi−_ 1 + _qi−_ 2 (Ostrowski)



_qi_ =






_i−n≤j<i_



_ajqj_ (Higher-order generalized)



3. An easier way to resolve the repetition threshold conjecture for
balanced words. New ideas by Pelantová et al. regarding
complementary symmetric Rote words.



47/47


Further directions


1. Implementing the 4-input adder that also reads the partial
quotients in parallel.

2. Generalizing the procedures to higher-order numeration
systems.


_qi_ = _qi−_ 1 + _qi−_ 2 (Fibonacci)

_qi_ = _aqi−_ 1 + _qi−_ 2 (Ostrowski)



_qi_ =






_i−n≤j<i_



_ajqj_ (Higher-order generalized)



3. An easier way to resolve the repetition threshold conjecture for
balanced words. New ideas by Pelantová et al. regarding
complementary symmetric Rote words.

4. Construct infinite rich words over larger alphabets that achieve
the repetition threshold.



47/47


