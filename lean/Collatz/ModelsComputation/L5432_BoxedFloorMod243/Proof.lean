/-
Collatz/ModelsComputation/L5432_BoxedFloorMod243/Proof.lean -- proof of claim
L5432.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Consumed substrate (claim L149's induction skeleton and claim L5428's odd-edge
  bookkeeping, with claims L52 and L40 beneath them): the child
  `L52.kid w e = (2^e w - 1)/3` of a branch node, the disjoint-cone lemma
  (`L52.kid_orbit_disjoint`), children of non-cycle points are non-cycle, the
  retarded child ratio `L149.childRatio` with `L149.childRatio_bounds`, the
  designated fertile non-cycle seed `L5428.exists_seed'`, and `L5428.oddEdges`
  with `oddEdges_add` and `oddEdges_kid`.
* Certificate (kernel evaluation): the class vector `cvQ` modulo 243 (the
  retained asset `boxed_243_21_32.json`), its lift minima `cminQ` over the
  three mod-243 lifts of the child's mod-81 residue, the weights `wtQ` (largest
  multiples of `2^(-48)` below `lambda^(-t(e))`), the 162 row inequalities
  (`cert_b`), `c_max = c_107`, `c_min = 1` (`cvQ_bounds`, `cminQ_le`), weight
  soundness through the 32nd power `w(e)^32 2^(21 e) ≤ 3^21` (`wtQ_bounds`) and
  through the 1024th for `e = 1` (`wtQ_one_bound`); the time potential `hQ` and
  the upper weights `uQ` (the asset `clocked_floor_9_4.json`), the 486 time rows
  modulo 729 (`cert_h`), `1 ≤ H` and `(2 H)^64 ≤ 2^67` (`hQ_bounds`), and the
  integer-power majorants `3^9 ≤ U_e^256 2^(5 e)` and `2^119 ≤ U_1^8192`.
* Constructive induction with time: `fSet` is the finset of fertile odd starts
  whose charter path to `w` stays in the box with at most `d` odd edges and at
  most `τ` shortcut steps (`lemmaF''`: the children's sets, with the allowance
  reduced by the exponent, inject disjointly into the parent's). The class bound
  with the Markov slow mass `TBound`, `c r^(21/32) max (0, 1 - S) ≤ K G` with
  `S = H 2^(-τ/64) r^(9/256)`, is carried by `step_bound` (certificate rows, the
  weights `wt_mul_le`, and the time majorants `uu_mul_le`) over `r ≤ 2^54 rho^N`
  (`lemmaH_range`); the auxiliary probabilities of the card are eliminated by
  using the unnormalized row sum `D_m ≥ c_m`.
* The uniform arbitrary root (`fast_floor`): the seed `u` of `b` with `s ≤ 6`,
  the time allowance `(9/4) log_2 (X/b) + 77 - s` at `u` makes the slow mass at
  most `1/2` (`(2 H)^64 ≤ 2^67`, `3^9 < 2^16`), the extra edge adds one odd edge
  and `s` shortcut steps (`fPath_extend`), and `2 K (64/3)^(21/32) ≤ 2^46`
  (`cert_large`) gives the constant. The fast subset lies in the first
  sentence's set, so both floors follow.
* The ceiling (`ceiling_claim`): for each exponent, `m ↦ r_e(m)` is injective
  on the eligible residues (`childRes_inj`), the minimum of the three lifts is
  at most their mean and the lifts of the fertile residues below `q` partition
  the fertile residues below `3 q` (`slice_le`, `sum_fertile`), so one
  exponent's contribution to `sum_m (F c)_m` is at most its weight over `3`
  times `sum_m c_m`; the weights are majorized by `B_e` (`weight_le_ceilB`)
  with total `< 3` (`ceilB_total_lt`, from `3^(3/4) < 57/25` and
  `2^(3/4) > 1681/1000`), and summing over the exponents contradicts
  positivity.
-/
import Collatz.ModelsComputation.L5432_BoxedFloorMod243.Statement
import Collatz.G2Divergence.L149_KlLadderRung4.Proof
import Collatz.ModelsComputation.L5428_ShortFertileBoxedFloor.Proof

namespace Collatz.L5432

open Collatz Collatz.L5428

set_option maxRecDepth 10000 in
/-- The class vector `c_m` on the fertile residues `m (mod 243)`: the exact rationals of the retained asset `boxed_243_21_32.json` (minimum `1`, maximum `c_107`; `0` off the fertile classes). -/
def cvQ (m : ℕ) : ℚ :=
  if m = 1 then 130851336023 / 34359738368 else
  if m = 2 then 338884183771 / 68719476736 else
  if m = 4 then 175775883893 / 68719476736 else
  if m = 5 then 95655453463 / 34359738368 else
  if m = 7 then 108774862685 / 68719476736 else
  if m = 8 then 56074754511 / 17179869184 else
  if m = 10 then 37687790597 / 8589934592 else
  if m = 11 then 134442625793 / 34359738368 else
  if m = 13 then 131997802921 / 34359738368 else
  if m = 14 then 171427100021 / 68719476736 else
  if m = 16 then 24169502015 / 17179869184 else
  if m = 17 then 313991393063 / 68719476736 else
  if m = 19 then 195377599583 / 68719476736 else
  if m = 20 then 391921049891 / 68719476736 else
  if m = 22 then 256752365831 / 68719476736 else
  if m = 23 then 61851245657 / 34359738368 else
  if m = 25 then 38215425043 / 34359738368 else
  if m = 26 then 326701176637 / 68719476736 else
  if m = 28 then 135082912983 / 34359738368 else
  if m = 29 then 263148101141 / 68719476736 else
  if m = 31 then 85012906083 / 34359738368 else
  if m = 32 then 76181344423 / 34359738368 else
  if m = 34 then 40924667391 / 34359738368 else
  if m = 35 then 184724719453 / 68719476736 else
  if m = 37 then 32176490105 / 8589934592 else
  if m = 38 then 142433869447 / 34359738368 else
  if m = 40 then 212175246845 / 68719476736 else
  if m = 41 then 182026057673 / 68719476736 else
  if m = 43 then 3315416545 / 2147483648 else
  if m = 44 then 161295290315 / 34359738368 else
  if m = 46 then 97476378401 / 34359738368 else
  if m = 47 then 165782784121 / 34359738368 else
  if m = 49 then 227530351677 / 68719476736 else
  if m = 50 then 60226777855 / 34359738368 else
  if m = 52 then 19906695177 / 17179869184 else
  if m = 53 then 221854587085 / 68719476736 else
  if m = 55 then 99628174059 / 34359738368 else
  if m = 56 then 344611239313 / 68719476736 else
  if m = 58 then 135917730583 / 68719476736 else
  if m = 59 then 105012077751 / 34359738368 else
  if m = 61 then 52683702897 / 34359738368 else
  if m = 62 then 110642699999 / 34359738368 else
  if m = 64 then 120060339565 / 34359738368 else
  if m = 65 then 32994263447 / 8589934592 else
  if m = 67 then 101197103119 / 34359738368 else
  if m = 68 then 64496491901 / 34359738368 else
  if m = 70 then 25909963115 / 17179869184 else
  if m = 71 then 195927374467 / 34359738368 else
  if m = 73 then 42669909513 / 17179869184 else
  if m = 74 then 41741666275 / 8589934592 else
  if m = 76 then 336695472829 / 68719476736 else
  if m = 77 then 29935648309 / 17179869184 else
  if m = 79 then 1 else
  if m = 80 then 264430832081 / 68719476736 else
  if m = 82 then 286869580203 / 68719476736 else
  if m = 83 then 304808796209 / 68719476736 else
  if m = 85 then 163510019171 / 68719476736 else
  if m = 86 then 167201054991 / 68719476736 else
  if m = 88 then 54365481673 / 34359738368 else
  if m = 89 then 223230788049 / 68719476736 else
  if m = 91 then 136469428093 / 34359738368 else
  if m = 92 then 277627222595 / 68719476736 else
  if m = 94 then 73909386265 / 17179869184 else
  if m = 95 then 45072089433 / 17179869184 else
  if m = 97 then 48303281891 / 34359738368 else
  if m = 98 then 283373280031 / 68719476736 else
  if m = 100 then 189832496525 / 68719476736 else
  if m = 101 then 359533871561 / 68719476736 else
  if m = 103 then 164058651167 / 34359738368 else
  if m = 104 then 125490281153 / 68719476736 else
  if m = 106 then 73082075561 / 68719476736 else
  if m = 107 then 424413086215 / 68719476736 else
  if m = 109 then 135028396245 / 34359738368 else
  if m = 110 then 130103471405 / 34359738368 else
  if m = 112 then 73864060883 / 34359738368 else
  if m = 113 then 159069205669 / 68719476736 else
  if m = 115 then 43176332739 / 34359738368 else
  if m = 116 then 22506915839 / 8589934592 else
  if m = 118 then 330994046081 / 68719476736 else
  if m = 119 then 264396271305 / 68719476736 else
  if m = 121 then 7705505231 / 2147483648 else
  if m = 122 then 83028506615 / 34359738368 else
  if m = 124 then 60695822389 / 34359738368 else
  if m = 125 then 366087458363 / 68719476736 else
  if m = 127 then 96184344763 / 34359738368 else
  if m = 128 then 163434504349 / 34359738368 else
  if m = 130 then 253032258817 / 68719476736 else
  if m = 131 then 123972064883 / 68719476736 else
  if m = 133 then 9811547813 / 8589934592 else
  if m = 134 then 126427055359 / 34359738368 else
  if m = 136 then 203290471625 / 68719476736 else
  if m = 137 then 356151033 / 67108864 else
  if m = 139 then 141634037139 / 68719476736 else
  if m = 140 then 163334422267 / 68719476736 else
  if m = 142 then 57750085681 / 34359738368 else
  if m = 143 then 117162280419 / 34359738368 else
  if m = 145 then 119971615931 / 34359738368 else
  if m = 146 then 59631670997 / 17179869184 else
  if m = 148 then 88398312415 / 34359738368 else
  if m = 149 then 126433229653 / 68719476736 else
  if m = 151 then 66632838893 / 34359738368 else
  if m = 152 then 417260467487 / 68719476736 else
  if m = 154 then 188712033283 / 68719476736 else
  if m = 155 then 1479122889 / 268435456 else
  if m = 157 then 314039535027 / 68719476736 else
  if m = 158 then 54150289511 / 34359738368 else
  if m = 160 then 75979726281 / 68719476736 else
  if m = 161 then 362007636953 / 68719476736 else
  if m = 163 then 116637396477 / 34359738368 else
  if m = 164 then 183474481575 / 34359738368 else
  if m = 166 then 87162227673 / 34359738368 else
  if m = 167 then 173186658349 / 68719476736 else
  if m = 169 then 114397556475 / 68719476736 else
  if m = 170 then 209682459455 / 68719476736 else
  if m = 172 then 65876414987 / 17179869184 else
  if m = 173 then 286386277181 / 68719476736 else
  if m = 175 then 86584648705 / 17179869184 else
  if m = 176 then 171357915503 / 68719476736 else
  if m = 178 then 100933463857 / 68719476736 else
  if m = 179 then 312473905295 / 68719476736 else
  if m = 181 then 181515092915 / 68719476736 else
  if m = 182 then 363245123341 / 68719476736 else
  if m = 184 then 293275876395 / 68719476736 else
  if m = 185 then 30515708697 / 17179869184 else
  if m = 187 then 39331716901 / 34359738368 else
  if m = 188 then 364202602615 / 68719476736 else
  if m = 190 then 284130998381 / 68719476736 else
  if m = 191 then 34669146527 / 8589934592 else
  if m = 193 then 91484511209 / 34359738368 else
  if m = 194 then 152250094033 / 68719476736 else
  if m = 196 then 20056276389 / 17179869184 else
  if m = 197 then 196811095035 / 68719476736 else
  if m = 199 then 72908947969 / 17179869184 else
  if m = 200 then 137375441091 / 34359738368 else
  if m = 202 then 295067203323 / 68719476736 else
  if m = 203 then 37004699911 / 17179869184 else
  if m = 205 then 109891347275 / 68719476736 else
  if m = 206 then 204223355997 / 34359738368 else
  if m = 208 then 12360642459 / 4294967296 else
  if m = 209 then 88056563497 / 17179869184 else
  if m = 211 then 125585624865 / 34359738368 else
  if m = 212 then 28793987801 / 17179869184 else
  if m = 214 then 77451978663 / 68719476736 else
  if m = 215 then 118982044497 / 34359738368 else
  if m = 217 then 107237732217 / 34359738368 else
  if m = 218 then 43743435299 / 8589934592 else
  if m = 220 then 147925269883 / 68719476736 else
  if m = 221 then 2891411569 / 1073741824 else
  if m = 223 then 93921699685 / 68719476736 else
  if m = 224 then 12059427783 / 4294967296 else
  if m = 226 then 62672505295 / 17179869184 else
  if m = 227 then 260382088141 / 68719476736 else
  if m = 229 then 94799280569 / 34359738368 else
  if m = 230 then 136090146717 / 68719476736 else
  if m = 232 then 117419155817 / 68719476736 else
  if m = 233 then 48130944437 / 8589934592 else
  if m = 235 then 46488655267 / 17179869184 else
  if m = 236 then 423536295015 / 68719476736 else
  if m = 238 then 38891697303 / 8589934592 else
  if m = 239 then 117992944931 / 68719476736 else
  if m = 241 then 74869529853 / 68719476736 else
  if m = 242 then 76305311535 / 17179869184 else
  0

/-- The weights `w(e)`, the largest multiples of `2^(-48)` below `lambda^(-t(e))` (`wtQ_bounds`, `wtQ_one_le`; `0` off the exponents `1..54`). -/
def wtQ (m : ℕ) : ℚ :=
  if m = 1 then 138751066346203 / 140737488355328 else
  if m = 2 then 116524903060981 / 140737488355328 else
  if m = 3 then 36969009941553 / 70368744177664 else
  if m = 4 then 93831114905517 / 281474976710656 else
  if m = 5 then 59538233092607 / 281474976710656 else
  if m = 6 then 18889262923919 / 140737488355328 else
  if m = 7 then 11985718597123 / 140737488355328 else
  if m = 8 then 15210487658309 / 281474976710656 else
  if m = 9 then 9651441961065 / 281474976710656 else
  if m = 10 then 6124085829485 / 281474976710656 else
  if m = 11 then 971472122979 / 70368744177664 else
  if m = 12 then 2465695255103 / 281474976710656 else
  if m = 13 then 195568307727 / 35184372088832 else
  if m = 14 then 992744592469 / 281474976710656 else
  if m = 15 then 157480434415 / 70368744177664 else
  if m = 16 then 199850696033 / 140737488355328 else
  if m = 17 then 31702589637 / 35184372088832 else
  if m = 18 then 160928806897 / 281474976710656 else
  if m = 19 then 12764178527 / 35184372088832 else
  if m = 20 then 32396785955 / 140737488355328 else
  if m = 21 then 20556586113 / 140737488355328 else
  if m = 22 then 26087355283 / 281474976710656 else
  if m = 23 then 4138272899 / 70368744177664 else
  if m = 24 then 10503358367 / 281474976710656 else
  if m = 25 then 6664648495 / 281474976710656 else
  if m = 26 then 4228889275 / 281474976710656 else
  if m = 27 then 2683337991 / 281474976710656 else
  if m = 28 then 1702646323 / 281474976710656 else
  if m = 29 then 1080372473 / 281474976710656 else
  if m = 30 then 171380965 / 70368744177664 else
  if m = 31 then 434982355 / 281474976710656 else
  if m = 32 then 276007387 / 281474976710656 else
  if m = 33 then 175133719 / 281474976710656 else
  if m = 34 then 111126807 / 281474976710656 else
  if m = 35 then 35256395 / 140737488355328 else
  if m = 36 then 22371081 / 140737488355328 else
  if m = 37 then 28390041 / 281474976710656 else
  if m = 38 then 4503551 / 70368744177664 else
  if m = 39 then 11430471 / 281474976710656 else
  if m = 40 then 7252925 / 281474976710656 else
  if m = 41 then 2301083 / 140737488355328 else
  if m = 42 then 2920191 / 281474976710656 else
  if m = 43 then 231617 / 35184372088832 else
  if m = 44 then 1175735 / 281474976710656 else
  if m = 45 then 746033 / 281474976710656 else
  if m = 46 then 473377 / 281474976710656 else
  if m = 47 then 150185 / 140737488355328 else
  if m = 48 then 1489 / 2199023255552 else
  if m = 49 then 120935 / 281474976710656 else
  if m = 50 then 1199 / 4398046511104 else
  if m = 51 then 48691 / 281474976710656 else
  if m = 52 then 30895 / 281474976710656 else
  if m = 53 then 4901 / 70368744177664 else
  if m = 54 then 12439 / 281474976710656 else
  0

/-- The upper weights `U_e` majorizing `2^((e - (9/4) t(e))/64)`, exact rationals of the asset `clocked_floor_9_4.json` (`uQ_bounds`; `0` off the exponents `1..54`). -/
def uQ (m : ℕ) : ℚ :=
  if m = 1 then 1110638435315 / 1099511627776 else
  if m = 2 then 69517581357 / 68719476736 else
  if m = 3 then 1097324673197 / 1099511627776 else
  if m = 4 then 270642290883 / 274877906944 else
  if m = 5 then 133501508539 / 137438953472 else
  if m = 6 then 131706339937 / 137438953472 else
  if m = 7 then 1039482484921 / 1099511627776 else
  if m = 8 then 1025504767817 / 1099511627776 else
  if m = 9 then 505857503167 / 549755813888 else
  if m = 10 then 998110673069 / 1099511627776 else
  if m = 11 then 492344637303 / 549755813888 else
  if m = 12 then 971448351055 / 1099511627776 else
  if m = 13 then 479192737803 / 549755813888 else
  if m = 14 then 472749127041 / 549755813888 else
  if m = 15 then 932784324497 / 1099511627776 else
  if m = 16 then 460120678315 / 549755813888 else
  if m = 17 then 907867051593 / 1099511627776 else
  if m = 18 then 27989348169 / 34359738368 else
  if m = 19 then 883615388597 / 1099511627776 else
  if m = 20 then 108966698221 / 137438953472 else
  if m = 21 then 860011555211 / 1099511627776 else
  if m = 22 then 212111787125 / 274877906944 else
  if m = 23 then 418519123049 / 549755813888 else
  if m = 24 then 825782756969 / 1099511627776 else
  if m = 25 then 814678618195 / 1099511627776 else
  if m = 26 then 803723794597 / 1099511627776 else
  if m = 27 then 792916278363 / 1099511627776 else
  if m = 28 then 782254088681 / 1099511627776 else
  if m = 29 then 192933817843 / 274877906944 else
  if m = 30 then 761357898537 / 1099511627776 else
  if m = 31 then 375560034099 / 549755813888 else
  if m = 32 then 741019903957 / 1099511627776 else
  if m = 33 then 731055554643 / 1099511627776 else
  if m = 34 then 180306298495 / 274877906944 else
  if m = 35 then 88940877531 / 137438953472 else
  if m = 36 then 701959255957 / 1099511627776 else
  if m = 37 then 173130036879 / 274877906944 else
  if m = 38 then 683207964915 / 1099511627776 else
  if m = 39 then 337010500703 / 549755813888 else
  if m = 40 then 664957573195 / 1099511627776 else
  if m = 41 then 164004004781 / 274877906944 else
  if m = 42 then 323597350189 / 549755813888 else
  if m = 43 then 638492000175 / 1099511627776 else
  if m = 44 then 314953161737 / 549755813888 else
  if m = 45 then 621436096685 / 1099511627776 else
  if m = 46 then 613079767373 / 1099511627776 else
  if m = 47 then 604835803983 / 1099511627776 else
  if m = 48 then 4661739809 / 8589934592 else
  if m = 49 then 588678951435 / 1099511627776 else
  if m = 50 then 580763101031 / 1099511627776 else
  if m = 51 then 572953693515 / 1099511627776 else
  if m = 52 then 565249297571 / 1099511627776 else
  if m = 53 then 557648501127 / 1099511627776 else
  if m = 54 then 550149911103 / 1099511627776 else
  0

set_option maxRecDepth 10000 in
/-- The time potential `H_m` on the fertile residues `m (mod 243)`: the exact rationals of the asset `clocked_floor_9_4.json` (`0` off the fertile classes). -/
def hQ (m : ℕ) : ℚ :=
  if m = 1 then 4367015579 / 4294967296 else
  if m = 2 then 2182971763 / 2147483648 else
  if m = 4 then 2166489111 / 2147483648 else
  if m = 5 then 2173668001 / 2147483648 else
  if m = 7 then 1 else
  if m = 8 then 4327441681 / 4294967296 else
  if m = 10 then 2203295251 / 2147483648 else
  if m = 11 then 1 else
  if m = 13 then 4366492835 / 4294967296 else
  if m = 14 then 2170708423 / 2147483648 else
  if m = 16 then 1 else
  if m = 17 then 2172639647 / 2147483648 else
  if m = 19 then 1080129097 / 1073741824 else
  if m = 20 then 4405480797 / 4294967296 else
  if m = 22 then 4316858965 / 4294967296 else
  if m = 23 then 1 else
  if m = 25 then 1 else
  if m = 26 then 4358594837 / 4294967296 else
  if m = 28 then 1100147667 / 1073741824 else
  if m = 29 then 4312416135 / 4294967296 else
  if m = 31 then 2159836993 / 2147483648 else
  if m = 32 then 1 else
  if m = 34 then 1 else
  if m = 35 then 1 else
  if m = 37 then 4351100457 / 4294967296 else
  if m = 38 then 2180499129 / 2147483648 else
  if m = 40 then 4326641381 / 4294967296 else
  if m = 41 then 2164023473 / 2147483648 else
  if m = 43 then 1 else
  if m = 44 then 539015103 / 536870912 else
  if m = 46 then 268872059 / 268435456 else
  if m = 47 then 2174367433 / 2147483648 else
  if m = 49 then 4325559787 / 4294967296 else
  if m = 50 then 1 else
  if m = 52 then 1 else
  if m = 53 then 4298604289 / 4294967296 else
  if m = 55 then 1 else
  if m = 56 then 4395475765 / 4294967296 else
  if m = 58 then 1 else
  if m = 59 then 4356778419 / 4294967296 else
  if m = 61 then 1 else
  if m = 62 then 2161447119 / 2147483648 else
  if m = 64 then 4325742733 / 4294967296 else
  if m = 65 then 134740037 / 134217728 else
  if m = 67 then 4329883635 / 4294967296 else
  if m = 68 then 1 else
  if m = 70 then 1 else
  if m = 71 then 4367826417 / 4294967296 else
  if m = 73 then 1 else
  if m = 74 then 1088048081 / 1073741824 else
  if m = 76 then 2214031811 / 2147483648 else
  if m = 77 then 1 else
  if m = 79 then 1 else
  if m = 80 then 4319411917 / 4294967296 else
  if m = 82 then 4387038535 / 4294967296 else
  if m = 83 then 2162979125 / 2147483648 else
  if m = 85 then 1 else
  if m = 86 then 1 else
  if m = 88 then 1 else
  if m = 89 then 4330500885 / 4294967296 else
  if m = 91 then 4410114887 / 4294967296 else
  if m = 92 then 2167154421 / 2147483648 else
  if m = 94 then 4408947173 / 4294967296 else
  if m = 95 then 4337577593 / 4294967296 else
  if m = 97 then 1 else
  if m = 98 then 1079704349 / 1073741824 else
  if m = 100 then 1 else
  if m = 101 then 4360724733 / 4294967296 else
  if m = 103 then 4406675089 / 4294967296 else
  if m = 104 then 1 else
  if m = 106 then 1 else
  if m = 107 then 276386459 / 268435456 else
  if m = 109 then 270677757 / 268435456 else
  if m = 110 then 1074707985 / 1073741824 else
  if m = 112 then 1 else
  if m = 113 then 1 else
  if m = 115 then 1 else
  if m = 116 then 1 else
  if m = 118 then 4416161621 / 4294967296 else
  if m = 119 then 4354100977 / 4294967296 else
  if m = 121 then 1106008865 / 1073741824 else
  if m = 122 then 4308293235 / 4294967296 else
  if m = 124 then 1 else
  if m = 125 then 1096346925 / 1073741824 else
  if m = 127 then 1 else
  if m = 128 then 271422683 / 268435456 else
  if m = 130 then 136030775 / 134217728 else
  if m = 131 then 1 else
  if m = 133 then 1 else
  if m = 134 then 4321917915 / 4294967296 else
  if m = 136 then 4310020239 / 4294967296 else
  if m = 137 then 274693791 / 268435456 else
  if m = 139 then 1 else
  if m = 140 then 1 else
  if m = 142 then 1 else
  if m = 143 then 540295631 / 536870912 else
  if m = 145 then 4324859071 / 4294967296 else
  if m = 146 then 4295436593 / 4294967296 else
  if m = 148 then 4303077109 / 4294967296 else
  if m = 149 then 1 else
  if m = 151 then 1074548433 / 1073741824 else
  if m = 152 then 4419908345 / 4294967296 else
  if m = 154 then 1 else
  if m = 155 then 547606767 / 536870912 else
  if m = 157 then 4372562553 / 4294967296 else
  if m = 158 then 1 else
  if m = 160 then 1 else
  if m = 161 then 4422691539 / 4294967296 else
  if m = 163 then 4317885991 / 4294967296 else
  if m = 164 then 136980831 / 134217728 else
  if m = 166 then 1083914625 / 1073741824 else
  if m = 167 then 4350812995 / 4294967296 else
  if m = 169 then 1 else
  if m = 170 then 1 else
  if m = 172 then 1084695789 / 1073741824 else
  if m = 173 then 4344966753 / 4294967296 else
  if m = 175 then 4432675361 / 4294967296 else
  if m = 176 then 1 else
  if m = 178 then 1 else
  if m = 179 then 272254479 / 268435456 else
  if m = 181 then 4314447317 / 4294967296 else
  if m = 182 then 4419544403 / 4294967296 else
  if m = 184 then 4391328169 / 4294967296 else
  if m = 185 then 1 else
  if m = 187 then 1 else
  if m = 188 then 549850089 / 536870912 else
  if m = 190 then 2198349543 / 2147483648 else
  if m = 191 then 2154570591 / 2147483648 else
  if m = 193 then 540757741 / 536870912 else
  if m = 194 then 1 else
  if m = 196 then 1 else
  if m = 197 then 4296312997 / 4294967296 else
  if m = 199 then 4382057993 / 4294967296 else
  if m = 200 then 4320543449 / 4294967296 else
  if m = 202 then 2216656115 / 2147483648 else
  if m = 203 then 1 else
  if m = 205 then 1 else
  if m = 206 then 4400862421 / 4294967296 else
  if m = 208 then 1076879451 / 1073741824 else
  if m = 209 then 4360044753 / 4294967296 else
  if m = 211 then 4364340291 / 4294967296 else
  if m = 212 then 1 else
  if m = 214 then 1 else
  if m = 215 then 4320478179 / 4294967296 else
  if m = 217 then 4306304809 / 4294967296 else
  if m = 218 then 4335805055 / 4294967296 else
  if m = 220 then 1 else
  if m = 221 then 4323133377 / 4294967296 else
  if m = 223 then 1 else
  if m = 224 then 4300908049 / 4294967296 else
  if m = 226 then 4327839543 / 4294967296 else
  if m = 227 then 539796329 / 536870912 else
  if m = 229 then 4325830357 / 4294967296 else
  if m = 230 then 1 else
  if m = 232 then 1 else
  if m = 233 then 275591225 / 268435456 else
  if m = 235 then 1 else
  if m = 236 then 2206517161 / 2147483648 else
  if m = 238 then 4418834461 / 4294967296 else
  if m = 239 then 1 else
  if m = 241 then 1 else
  if m = 242 then 2206706839 / 2147483648 else
  0

/-! ## The certificate -/

/-- `k0`: the first branch exponent on the ray of a fertile residue
`m (mod 243)`, `2` for `m ≡ 1 (mod 3)` and `1` for `m ≡ 2 (mod 3)`. -/
def k0 (m : ℕ) : ℕ :=
  if m % 3 = 1 then 2 else 1

/-- The child's exact mod-81 residue `r81 = ((2^e m mod 243) - 1)/3` at
exponent `e`; it depends only on `m = w mod 243`. -/
def r81 (m e : ℕ) : ℕ :=
  (2 ^ e * m % 243 - 1) / 3

/-- The child's exact mod-243 residue `((2^e v mod 729) - 1)/3` at exponent
`e`; it depends only on `v = w mod 729`. -/
def r243 (v e : ℕ) : ℕ :=
  (2 ^ e * v % 729 - 1) / 3

/-- The term table of class `m`: the exponents `e = k0 + 2i`, `i < 27`, of
one ray block whose child is fertile (`r81 ≢ 0 (mod 3)`). -/
def shifts (m : ℕ) : Finset ℕ :=
  ((Finset.range 27).image (fun i => k0 m + 2 * i)).filter (fun e => r81 m e % 3 ≠ 0)

/-- `cmin_r`, the least `c_m'` over the three mod-243 lifts
`m' ∈ {r, r + 81, r + 162}` of the child's mod-81 residue. -/
def cminQ (r : ℕ) : ℚ :=
  min (min (cvQ r) (cvQ (r + 81))) (cvQ (r + 162))

/-- The row sum `D_m = sum_e w(e) cmin_{r_e}` of the class `m`. -/
def rowQ (m : ℕ) : ℚ :=
  ∑ e ∈ shifts m, cminQ (r81 m e) * wtQ e

/-- (Row inequalities) For every fertile class `m (mod 243)`,
`c_m ≤ sum over the eighteen terms (e, r) of cmin_r w(e)`, an exact rational
comparison. -/
theorem cert_b : ∀ m < 243, m % 3 ≠ 0 → cvQ m ≤ rowQ m := by
  decide +kernel

set_option maxHeartbeats 20000000 in
/-- (Time rows) For every fertile residue `v (mod 729)`, with `m = v mod 243`,
`sum_e (w(e) cmin_{r_e}) U_e H_{child} ≤ D_m H_m`, where the child's class
modulo 243 is read from `v` modulo 729. -/
theorem cert_h : ∀ v < 729, v % 3 ≠ 0 →
    ∑ e ∈ shifts (v % 243), cminQ (r81 (v % 243) e) * wtQ e * uQ e * hQ (r243 v e) ≤
      rowQ (v % 243) * hQ (v % 243) := by
  decide +kernel

/-- The class vector is nonnegative with maximum `c_107` on the residues
`m < 243`, and min-normalized (`c_m ≥ 1`) on the fertile ones. -/
theorem cvQ_bounds : ∀ m < 243, 0 ≤ cvQ m ∧ cvQ m ≤ cvQ 107 ∧ (m % 3 ≠ 0 → 1 ≤ cvQ m) := by
  decide +kernel

/-- `c_m ≥ cmin_{m mod 81}` on the fertile residues: `m` is one of the
three lifts of `m mod 81`. -/
theorem cminQ_le : ∀ m < 243, m % 3 ≠ 0 → cminQ (m % 81) ≤ cvQ m := by
  decide +kernel

/-- The potential is at least `1` on the fertile residues, and `(2 H_m)^64 ≤ 2^67`
(`H_m ≤ 2^(3/64)`). -/
theorem hQ_bounds : ∀ m < 243, m % 3 ≠ 0 → 1 ≤ hQ m ∧ (2 * hQ m) ^ 64 ≤ 2 ^ 67 := by
  decide +kernel

/-- Hypothesis (a), integer form, `e ≥ 2`: `w(e)^32 2^(21 e) ≤ 3^21`, and the
weights are nonnegative. -/
theorem wtQ_bounds : ∀ e < 55, 0 ≤ wtQ e ∧ (2 ≤ e → wtQ e ^ 32 * 2 ^ (21 * e) ≤ 3 ^ 21) := by
  decide +kernel

/-- Hypothesis (a), integer form, `e = 1`: `w(1)^1024 2^21 ≤ 1`. -/
theorem wtQ_one_bound : wtQ 1 ^ 1024 * 2 ^ 21 ≤ 1 := by
  decide +kernel

/-- The upper weights are nonnegative, and for `e ≥ 2` majorize the time
exponential: `3^9 ≤ U_e^256 2^(5 e)`. -/
theorem uQ_bounds : ∀ e < 55, 0 ≤ uQ e ∧ (2 ≤ e → 3 ^ 9 ≤ uQ e ^ 256 * 2 ^ (5 * e)) := by
  decide +kernel

/-- For `e = 1`: `2^119 ≤ U_1^8192`. -/
theorem uQ_one_bound : 2 ^ 119 ≤ uQ 1 ^ 8192 := by
  decide +kernel

/-! ## The certificate in the reals -/

/-- The class vector in `ℝ`. -/
noncomputable def cv (m : ℕ) : ℝ :=
  cvQ m

/-- The lift minima in `ℝ`. -/
noncomputable def cmin (r : ℕ) : ℝ :=
  cminQ r

/-- The weights in `ℝ`. -/
noncomputable def wt (e : ℕ) : ℝ :=
  wtQ e

/-- The upper weights in `ℝ`. -/
noncomputable def uu (e : ℕ) : ℝ :=
  uQ e

/-- The time potential in `ℝ`. -/
noncomputable def hh (m : ℕ) : ℝ :=
  hQ m

/-- The constant `K = c_max * lambda^smax = c_107 * (2^54)^(21/32)`. -/
noncomputable def bigK : ℝ :=
  cv 107 * ((2 : ℝ) ^ 54) ^ ((21 : ℝ) / 32)

/-- The class vector is nonnegative on the residues `m < 243`. -/
theorem cv_nonneg {m : ℕ} (hm : m < 243) : 0 ≤ cv m := by
  unfold cv
  exact_mod_cast (cvQ_bounds m hm).1

/-- `c_max = c_107`. -/
theorem cv_le_max {m : ℕ} (hm : m < 243) : cv m ≤ cv 107 := by
  unfold cv
  exact_mod_cast (cvQ_bounds m hm).2.1

/-- The class vector is min-normalized: `c_{u mod 243} ≥ 1` for fertile `u`. -/
theorem one_le_cv {u : ℕ} (hu : u % 3 ≠ 0) : 1 ≤ cv (u % 243) := by
  have h3 : u % 243 % 3 ≠ 0 := by omega
  unfold cv
  exact_mod_cast (cvQ_bounds (u % 243) (Nat.mod_lt u (by norm_num))).2.2 h3

/-- `c_{u mod 243} ≥ cmin_{u mod 81}` for fertile `u`: `u mod 243` is a lift
of `u mod 81`. -/
theorem cmin_le_cv {u : ℕ} (hu : u % 3 ≠ 0) : cmin (u % 81) ≤ cv (u % 243) := by
  have h3 : u % 243 % 3 ≠ 0 := by omega
  have h81 : u % 243 % 81 = u % 81 := Nat.mod_mod_of_dvd u (by norm_num)
  have h := cminQ_le (u % 243) (Nat.mod_lt u (by norm_num)) h3
  rw [h81] at h
  unfold cmin cv
  exact_mod_cast h

/-- The lift minima are nonnegative. -/
theorem cmin_nonneg (r : ℕ) (hr : r < 81) : 0 ≤ cmin r := by
  unfold cmin cminQ
  have h1 := (cvQ_bounds r (by omega)).1
  have h2 := (cvQ_bounds (r + 81) (by omega)).1
  have h3 := (cvQ_bounds (r + 162) (by omega)).1
  exact_mod_cast le_min (le_min h1 h2) h3

/-- The weights are nonnegative. -/
theorem wt_nonneg (e : ℕ) (h2 : e ≤ 54) : 0 ≤ wt e := by
  unfold wt
  exact_mod_cast (wtQ_bounds e (by omega)).1

/-- The upper weights are nonnegative. -/
theorem uu_nonneg (e : ℕ) (h2 : e ≤ 54) : 0 ≤ uu e := by
  unfold uu
  exact_mod_cast (uQ_bounds e (by omega)).1

/-- The potential is at least `1` on the fertile residues. -/
theorem one_le_hh {u : ℕ} (hu : u % 3 ≠ 0) : 1 ≤ hh (u % 243) := by
  have h3 : u % 243 % 3 ≠ 0 := by omega
  unfold hh
  exact_mod_cast (hQ_bounds (u % 243) (Nat.mod_lt u (by norm_num)) h3).1

/-- `(2 H_m)^64 ≤ 2^67` on the fertile residues, in `ℝ`. -/
theorem hh_pow_le {u : ℕ} (hu : u % 3 ≠ 0) : (2 * hh (u % 243)) ^ 64 ≤ 2 ^ 67 := by
  have h3 : u % 243 % 3 ≠ 0 := by omega
  unfold hh
  exact_mod_cast (hQ_bounds (u % 243) (Nat.mod_lt u (by norm_num)) h3).2

/-- A `21/32` power is bounded through the 32nd power:
`a^32 ≤ b^21` gives `a ≤ b^(21/32)`. -/
theorem le_rpow_of_pow_le {a b : ℝ} (hb : 0 ≤ b) (h : a ^ 32 ≤ b ^ 21) :
    a ≤ b ^ ((21 : ℝ) / 32) := by
  have hpow : (b ^ ((21 : ℝ) / 32)) ^ (32 : ℕ) = b ^ 21 := by
    rw [← Real.rpow_mul_natCast hb]
    norm_num
  refine le_of_pow_le_pow_left₀ (n := 32) (by norm_num) (Real.rpow_nonneg hb _) ?_
  rw [hpow]
  exact h

/-- (Weight soundness, `e ≥ 2`) `w(e) ≤ (3/2^e)^(21/32) = lambda^(-t(e))`. -/
theorem wt_le (e : ℕ) (h1 : 2 ≤ e) (h2 : e ≤ 54) :
    wt e ≤ (3 / 2 ^ e : ℝ) ^ ((21 : ℝ) / 32) := by
  refine le_rpow_of_pow_le (by positivity) ?_
  have hQ := (wtQ_bounds e (by omega)).2 h1
  have hR : (wt e) ^ 32 * (2 : ℝ) ^ (21 * e) ≤ 3 ^ 21 := by
    unfold wt
    exact_mod_cast hQ
  rw [div_pow, ← pow_mul, le_div_iff₀ (by positivity), mul_comm e 21]
  exact hR

/-- (Weight soundness, `e = 1`) `w(1)^1024 2^21 ≤ 1`, so
`w(1) rho^(21/32) ≤ 1`. -/
theorem wt_one_le : wt 1 * L149.rho ^ ((21 : ℝ) / 32) ≤ 1 := by
  have hr : L149.rho ^ ((21 : ℝ) / 32) = (2 : ℝ) ^ ((21 : ℝ) / 1024) := by
    rw [L149.rho, ← Real.rpow_mul (by norm_num)]
    norm_num
  have hpow : ((2 : ℝ) ^ ((21 : ℝ) / 1024)) ^ (1024 : ℕ) = 2 ^ 21 := by
    rw [← Real.rpow_mul_natCast (by norm_num)]
    norm_num
  have hw : (wt 1) ^ 1024 * 2 ^ 21 ≤ 1 := by
    unfold wt
    exact_mod_cast wtQ_one_bound
  rw [hr]
  refine le_of_pow_le_pow_left₀ (n := 1024) (by norm_num) (by norm_num) ?_
  rw [mul_pow, hpow, one_pow]
  exact hw

/-- The weights bound the child ratios: `w(e) r^(21/32) ≤ (r_e')^(21/32)`. -/
theorem wt_mul_le (e : ℕ) (h1 : 1 ≤ e) (h2 : e ≤ 54) {r : ℝ} (hr : 0 ≤ r) :
    wt e * r ^ ((21 : ℝ) / 32) ≤ L149.childRatio r e ^ ((21 : ℝ) / 32) := by
  have hrho : 0 < L149.rho := lt_trans one_pos L149.one_lt_rho
  rcases h1.lt_or_eq with h | h
  · have hs : e ≠ 1 := by omega
    simp only [L149.childRatio, hs, ↓reduceIte]
    rw [mul_div_right_comm, Real.mul_rpow (by positivity) hr]
    exact mul_le_mul_of_nonneg_right (wt_le e h h2) (Real.rpow_nonneg hr _)
  · subst h
    simp only [L149.childRatio, ↓reduceIte]
    rw [Real.div_rpow hr hrho.le, le_div_iff₀ (Real.rpow_pos_of_pos hrho _)]
    have := wt_one_le
    have h0 := Real.rpow_nonneg hr ((21 : ℝ) / 32)
    nlinarith

/-- The upper weights bound the time exponential of a child:
`2^(e/64) (r_e')^(9/256) ≤ U_e r^(9/256)`. -/
theorem uu_mul_le (e : ℕ) (h1 : 1 ≤ e) (h2 : e ≤ 54) {r : ℝ} (hr : 0 ≤ r) :
    (2 : ℝ) ^ ((e : ℝ) / 64) * L149.childRatio r e ^ ((9 : ℝ) / 256) ≤
      uu e * r ^ ((9 : ℝ) / 256) := by
  have hrho : 0 < L149.rho := lt_trans one_pos L149.one_lt_rho
  have hra : 0 ≤ r ^ ((9 : ℝ) / 256) := Real.rpow_nonneg hr _
  rcases h1.lt_or_eq with h | h
  · have hs : e ≠ 1 := by omega
    simp only [L149.childRatio, hs, ↓reduceIte]
    rw [mul_div_right_comm, Real.mul_rpow (by positivity) hr, ← mul_assoc]
    refine mul_le_mul_of_nonneg_right ?_ hra
    refine le_of_pow_le_pow_left₀ (n := 256) (by norm_num) (uu_nonneg e h2) ?_
    have hQ := (uQ_bounds e (by omega)).2 h
    have hR : 3 ^ 9 ≤ (uu e) ^ 256 * (2 : ℝ) ^ (5 * e) := by
      unfold uu
      exact_mod_cast hQ
    have hA : ((2 : ℝ) ^ ((e : ℝ) / 64) * (3 / 2 ^ e : ℝ) ^ ((9 : ℝ) / 256)) ^ 256 =
        2 ^ (4 * e) * (3 / 2 ^ e) ^ 9 := by
      rw [mul_pow, ← Real.rpow_mul_natCast (by norm_num), ← Real.rpow_mul_natCast (by positivity)]
      have e1 : (e : ℝ) / 64 * ((256 : ℕ) : ℝ) = ((4 * e : ℕ) : ℝ) := by push_cast; ring
      have e2 : (9 : ℝ) / 256 * ((256 : ℕ) : ℝ) = ((9 : ℕ) : ℝ) := by push_cast; ring
      rw [e1, e2, Real.rpow_natCast, Real.rpow_natCast]
    rw [hA, div_pow, ← pow_mul]
    have hp : (0 : ℝ) < 2 ^ (e * 9) := by positivity
    have : (2 : ℝ) ^ (e * 9) = 2 ^ (4 * e) * 2 ^ (5 * e) := by
      rw [← pow_add]; congr 1; ring
    rw [mul_div_assoc', div_le_iff₀ hp, this]
    nlinarith [pow_pos (show (0:ℝ) < 2 by norm_num) (4 * e)]
  · subst h
    simp only [L149.childRatio, ↓reduceIte]
    have hr' : L149.rho ^ ((9 : ℝ) / 256) = (2 : ℝ) ^ ((9 : ℝ) / 8192) := by
      rw [L149.rho, ← Real.rpow_mul (by norm_num)]
      norm_num
    have hq : (2 : ℝ) ^ (((1 : ℕ) : ℝ) / 64) * (r / L149.rho) ^ ((9 : ℝ) / 256) =
        (2 : ℝ) ^ ((119 : ℝ) / 8192) * r ^ ((9 : ℝ) / 256) := by
      have h2' : (2 : ℝ) ^ ((119 : ℝ) / 8192) * 2 ^ ((9 : ℝ) / 8192) =
          2 ^ (((1 : ℕ) : ℝ) / 64) := by
        rw [← Real.rpow_add (by norm_num)]
        norm_num
      rw [Real.div_rpow hr hrho.le, hr', ← h2']
      have h3 : (0 : ℝ) < 2 ^ ((9 : ℝ) / 8192) := by positivity
      field_simp
    rw [hq]
    refine mul_le_mul_of_nonneg_right ?_ hra
    refine le_of_pow_le_pow_left₀ (n := 8192) (by norm_num) (uu_nonneg 1 h2) ?_
    have hR : (2 : ℝ) ^ 119 ≤ (uu 1) ^ 8192 := by
      unfold uu
      exact_mod_cast uQ_one_bound
    rw [← Real.rpow_mul_natCast (by norm_num)]
    have e1 : (119 : ℝ) / 8192 * ((8192 : ℕ) : ℝ) = ((119 : ℕ) : ℝ) := by push_cast; ring
    rw [e1, Real.rpow_natCast]
    exact hR

/-! ## The constructed subset with depth and shortcut time -/

theorem oddEdges_le (n k : ℕ) : oddEdges n k ≤ k := by
  unfold oddEdges
  calc ((Finset.range k).filter (fun j => collatzC^[j] n % 2 = 1)).card
      ≤ (Finset.range k).card := Finset.card_filter_le _ _
    _ = k := Finset.card_range k

/-- A fertile odd start `n` whose `collatzC` path to `w` stays in `[1, X]`
with at most `d` odd edges and at most `τ` shortcut steps. -/
def FPath (X : ℝ) (d : ℕ) (τ : ℝ) (w n : ℕ) : Prop :=
  n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = w ∧
    (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧ oddEdges n k ≤ d ∧ (shortcutTime n k : ℝ) ≤ τ

/-- The finset of such starts (all lie in `[1, ⌊X⌋]`). -/
noncomputable def fSet (w d : ℕ) (τ X : ℝ) : Finset ℕ :=
  @Finset.filter ℕ (FPath X d τ w) (Classical.decPred _) (Finset.range (⌊X⌋₊ + 1))

theorem mem_fSet {w d n : ℕ} {τ X : ℝ} : n ∈ fSet w d τ X ↔ FPath X d τ w n := by
  simp only [fSet, Finset.mem_filter, Finset.mem_range]
  constructor
  · exact fun h => h.2
  · intro h
    obtain ⟨-, -, k, -, hX, -⟩ := id h
    refine ⟨Nat.lt_succ_of_le (Nat.le_floor ?_), h⟩
    simpa using hX 0 (Nat.zero_le _)

/-- The trivial path: `w ∈ fSet w d τ X` for fertile odd `w ≤ X` and `τ ≥ 0`. -/
theorem self_mem_fSet {w d : ℕ} {τ X : ℝ} (hw : w % 2 = 1) (hw3 : ¬ 3 ∣ w) (hX : (w : ℝ) ≤ X)
    (hτ : 0 ≤ τ) : w ∈ fSet w d τ X :=
  mem_fSet.mpr ⟨hw, hw3, 0, rfl, fun j hj => by
    rw [Nat.le_zero.mp hj]
    simpa using hX, by simp [oddEdges], by simpa [shortcutTime, oddEdges] using hτ⟩

/-- (Lemma F with depth and time) For a non-cycle odd `w` and a finite set `S`
of branch-node shifts `s` with `2^s w ≤ X`, the depth-`d` sets of the children
`kid w s` with time `τ - s` in boxes `Y s ≤ X` are disjoint subsets of the
depth-`(d + 1)` time-`τ` set of `w`. -/
theorem lemmaF'' {w : ℕ} (hw : w % 2 = 1) (hnc : ¬ L52.OnCycle w) {X : ℝ} {d : ℕ} {τ : ℝ}
    (S : Finset ℕ) (Y : ℕ → ℝ)
    (hS : ∀ s ∈ S,
      1 ≤ s ∧ 2 ^ s * w % 3 = 1 ∧ ((2 ^ s * w : ℕ) : ℝ) ≤ X ∧ Y s ≤ X) :
    ∑ s ∈ S, (fSet (L52.kid w s) d (τ - s) (Y s)).card ≤ (fSet w (d + 1) τ X).card := by
  classical
  have hw1 : 1 ≤ w := by omega
  rw [← Finset.card_biUnion]
  · refine Finset.card_le_card fun n hn => ?_
    rw [Finset.mem_biUnion] at hn
    obtain ⟨s, hsS, hn⟩ := hn
    obtain ⟨hs1, hs3, hsX, hYX⟩ := hS s hsS
    obtain ⟨hus, husodd⟩ := L52.kid_spec hs1 hs3
    rw [mem_fSet] at hn ⊢
    obtain ⟨hn2, hn3, k, hk, hkY, hke, hkt⟩ := hn
    have hoe : oddEdges n ((s + 1) + k) = oddEdges n k + 1 := by
      rw [add_comm (s + 1) k, oddEdges_add, hk, oddEdges_kid husodd hus]
    refine ⟨hn2, hn3, (s + 1) + k, ?_, fun j hj => ?_, ?_, ?_⟩
    · have hd := L52.iterate_kid_add husodd hus 0
      rw [add_zero, Function.iterate_zero, id] at hd
      rw [Function.iterate_add_apply, hk, hd]
    · rcases le_or_gt j k with hjk | hjk
      · exact (hkY j hjk).trans hYX
      · have hsplit : collatzC^[j] n = collatzC^[j - k] (L52.kid w s) := by
          rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel hjk.le]
        have hle := L52.iterate_kid_le husodd hus (i := j - k) (by omega) (by omega)
        rw [hsplit]
        exact le_trans (by exact_mod_cast hle) hsX
    · rw [hoe]
      omega
    · have hle := oddEdges_le n k
      have hsc : shortcutTime n ((s + 1) + k) = s + shortcutTime n k := by
        unfold shortcutTime
        rw [hoe]
        omega
      rw [hsc]
      push_cast
      linarith
  · intro s hs t ht hst
    simp only [Function.onFun]
    rw [Finset.disjoint_left]
    intro n hns hnt
    obtain ⟨hs1, hs3, -, -⟩ := hS s hs
    obtain ⟨ht1, ht3, -, -⟩ := hS t ht
    obtain ⟨-, -, a, ha, -⟩ := mem_fSet.mp hns
    obtain ⟨-, -, b, hb, -⟩ := mem_fSet.mp hnt
    rcases le_total a b with hab | hab
    · exact L52.kid_orbit_disjoint hnc hw1 hs1 hs3 ht1 ht3 hst ha hb hab
    · exact L52.kid_orbit_disjoint hnc hw1 ht1 ht3 hs1 hs3 (Ne.symm hst) hb ha hab

/-! ## The term table of a class -/

/-- Consecutive branch nodes `2^(k0 + 2i) w` of a fertile `w` are
`≡ 1 (mod 3)`. -/
theorem branch_mod_three {w : ℕ} (hw : w % 3 ≠ 0) (i : ℕ) :
    2 ^ (k0 (w % 243) + 2 * i) * w % 3 = 1 := by
  have h4 : (2 ^ 2) ^ i % 3 = 1 := by
    rw [Nat.pow_mod]
    norm_num
  have hk : (w % 243) % 3 = w % 3 := Nat.mod_mod_of_dvd w (by norm_num)
  rw [pow_add, pow_mul, Nat.mul_mod, Nat.mul_mod (2 ^ k0 (w % 243)), h4]
  unfold k0
  rw [hk]
  have h : w % 3 = 1 ∨ w % 3 = 2 := by omega
  rcases h with h | h <;> simp [h]

/-- The child `u = (z - 1)/3` of a branch node `z = 2^s w` has
`u mod 81 = ((z mod 243) - 1)/3` and `u mod 243 = ((z mod 729) - 1)/3`. -/
theorem kid_mod {w s : ℕ} (hs : 1 ≤ s) (h3 : 2 ^ s * w % 3 = 1) :
    L52.kid w s % 81 = r81 (w % 243) s ∧ L52.kid w s % 243 = r243 (w % 729) s := by
  obtain ⟨hk, -⟩ := L52.kid_spec hs h3
  unfold r81 r243
  rw [Nat.mul_mod_mod, Nat.mul_mod_mod]
  generalize 2 ^ s * w = N at *
  omega

/-- (Lemma D) The term table of `w mod 243` is a valid shift set for `w`:
each exponent `e = k0 + 2i ≤ 54` is a branch node of `w` with a fertile child
whose residues modulo 81 and 243 are read from `w`. -/
theorem shifts_mem {w s : ℕ} (hw : w % 3 ≠ 0) (hs : s ∈ shifts (w % 243)) :
    1 ≤ s ∧ s ≤ 54 ∧ 2 ^ s * w % 3 = 1 ∧ L52.kid w s % 3 ≠ 0 ∧
      L52.kid w s % 81 = r81 (w % 243) s ∧ L52.kid w s % 243 = r243 (w % 729) s := by
  have hk0 : 1 ≤ k0 (w % 243) ∧ k0 (w % 243) ≤ 2 := by
    unfold k0
    split_ifs <;> omega
  simp only [shifts, Finset.mem_filter, Finset.mem_image, Finset.mem_range] at hs
  obtain ⟨⟨i, hi, rfl⟩, hr⟩ := hs
  have h3 := branch_mod_three hw i
  obtain ⟨hm81, hm243⟩ := kid_mod (by omega) h3
  refine ⟨by omega, by omega, h3, ?_, hm81, hm243⟩
  rw [← Nat.mod_mod_of_dvd (L52.kid _ _) (by norm_num : 3 ∣ 81), hm81]
  exact hr

/-! ## The class bound with time -/

/-- The slow-mass bound `S = H_{w mod 243} 2^(-τ/64) r^(9/256)`: the Markov
bound of the auxiliary law on the leaves slower than `τ` at renormalized
ratio `r`. -/
noncomputable def slow (w : ℕ) (r τ : ℝ) : ℝ :=
  hh (w % 243) * (2 : ℝ) ^ (-τ / 64) * r ^ ((9 : ℝ) / 256)

/-- The class bound with time at renormalized ratio `r = 2^y` and depth `N`:
`c_{w mod 243} r^(21/32) max (0, 1 - S) ≤ K G`, where `G` counts the starts of
the time-`τ` set. -/
def TBound (w : ℕ) (r : ℝ) (N : ℕ) (τ : ℝ) : Prop :=
  cv (w % 243) * r ^ ((21 : ℝ) / 32) * max 0 (1 - slow w r τ) ≤
    bigK * (fSet w N τ (r * w)).card

/-- `K ≥ 0`. -/
theorem bigK_nonneg : 0 ≤ bigK :=
  mul_nonneg (cv_nonneg (by norm_num)) (Real.rpow_nonneg (by norm_num) _)

/-- The row inequality `c_m ≤ D_m` in `ℝ`, for the actual class of `w`. -/
theorem cert_b_real {w : ℕ} (hw : w % 3 ≠ 0) :
    cv (w % 243) ≤ ∑ e ∈ shifts (w % 243), cmin (r81 (w % 243) e) * wt e := by
  have h := cert_b (w % 243) (Nat.mod_lt w (by norm_num)) (by omega)
  unfold rowQ at h
  unfold cv cmin wt
  exact_mod_cast h

/-- The time row `sum_e d_e U_e H_child ≤ D H_w` in `ℝ`, for the actual class
of `w` modulo 729. -/
theorem cert_h_real {w : ℕ} (hw : w % 3 ≠ 0) :
    ∑ e ∈ shifts (w % 243), cmin (r81 (w % 243) e) * wt e * uu e * hh (r243 (w % 729) e) ≤
      (∑ e ∈ shifts (w % 243), cmin (r81 (w % 243) e) * wt e) * hh (w % 243) := by
  have h := cert_h (w % 729) (Nat.mod_lt w (by norm_num)) (by omega)
  have h243 : w % 729 % 243 = w % 243 := Nat.mod_mod_of_dvd w (by norm_num)
  rw [h243] at h
  unfold rowQ at h
  unfold cmin wt uu hh
  exact_mod_cast h

/-- (Base) For `1 ≤ r ≤ 2^54`, the root alone gives `G ≥ 1` when `τ ≥ 0`, and
`S ≥ 1` when `τ < 0`. -/
theorem bound_base {w : ℕ} (hw : w % 2 = 1) (hw3 : ¬ 3 ∣ w) {r : ℝ} (hr1 : 1 ≤ r)
    (hr : r ≤ 2 ^ 54) (N : ℕ) (τ : ℝ) : TBound w r N τ := by
  have hw3' : w % 3 ≠ 0 := fun h => hw3 (Nat.dvd_of_mod_eq_zero h)
  have hw1 : 1 ≤ w := by omega
  have hw243 : w % 243 < 243 := Nat.mod_lt w (by norm_num)
  have hr0 : (0 : ℝ) ≤ r := by linarith
  have hH := one_le_hh hw3'
  have hrpow : 1 ≤ r ^ ((9 : ℝ) / 256) := Real.one_le_rpow hr1 (by norm_num)
  have hpow0 : 0 ≤ r ^ ((21 : ℝ) / 32) := Real.rpow_nonneg hr0 _
  unfold TBound
  rcases le_or_gt 0 τ with hτ | hτ
  · have hS0 : 0 ≤ slow w r τ :=
      mul_nonneg (mul_nonneg (by linarith) (Real.rpow_nonneg (by norm_num) _))
        (Real.rpow_nonneg hr0 _)
    have hmem : w ∈ fSet w N τ (r * w) := by
      refine self_mem_fSet hw hw3 ?_ hτ
      have : (0 : ℝ) ≤ w := Nat.cast_nonneg w
      nlinarith
    have hcard : (1 : ℝ) ≤ (fSet w N τ (r * w)).card := by
      exact_mod_cast Finset.card_pos.mpr ⟨w, hmem⟩
    have hmax : max 0 (1 - slow w r τ) ≤ 1 := max_le zero_le_one (by linarith)
    have hpow : r ^ ((21 : ℝ) / 32) ≤ ((2 : ℝ) ^ 54) ^ ((21 : ℝ) / 32) :=
      Real.rpow_le_rpow (by linarith) hr (by norm_num)
    have hcv0 := cv_nonneg hw243
    calc cv (w % 243) * r ^ ((21 : ℝ) / 32) * max 0 (1 - slow w r τ)
        ≤ cv (w % 243) * r ^ ((21 : ℝ) / 32) * 1 :=
          mul_le_mul_of_nonneg_left hmax (mul_nonneg hcv0 hpow0)
      _ ≤ cv 107 * ((2 : ℝ) ^ 54) ^ ((21 : ℝ) / 32) := by
          rw [mul_one]
          exact mul_le_mul (cv_le_max hw243) hpow hpow0 (cv_nonneg (by norm_num))
      _ = bigK * 1 := by rw [bigK, mul_one]
      _ ≤ bigK * (fSet w N τ (r * w)).card := mul_le_mul_of_nonneg_left hcard bigK_nonneg
  · have hexp : (1 : ℝ) ≤ (2 : ℝ) ^ (-τ / 64) :=
      Real.one_le_rpow (by norm_num) (by linarith)
    have hS1 : 1 ≤ slow w r τ := by
      unfold slow
      exact one_le_mul_of_one_le_of_one_le (one_le_mul_of_one_le_of_one_le hH hexp) hrpow
    rw [max_eq_left (by linarith), mul_zero]
    exact mul_nonneg bigK_nonneg (Nat.cast_nonneg _)

/-- (Lemmas F, G and the time potential) One induction step: for a fertile
non-cycle `w` and the induction hypothesis on the range `[1, 2^54 rho^N]` at
every time allowance, the children's certified contributions bound `K` times
the depth-`(N + 1)` count of `w`. -/
theorem step_bound {w : ℕ} (hw : L52.Fertile w) {r : ℝ} (hr : 2 ^ 54 < r) {N : ℕ}
    (hrN : r ≤ 2 ^ 54 * L149.rho ^ (N + 1)) (τ : ℝ)
    (ih : ∀ v, L52.Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 2 ^ 54 * L149.rho ^ N →
      ∀ τ' : ℝ, TBound v r' N τ') :
    TBound w r (N + 1) τ := by
  obtain ⟨hwodd, hw3, hnc⟩ := hw
  have hr0 : (0 : ℝ) ≤ r := by linarith
  have hw243 : w % 243 < 243 := Nat.mod_lt w (by norm_num)
  have hS := fun e (he : e ∈ shifts (w % 243)) => shifts_mem hw3 he
  -- Lemma F with the child boxes `r_e' * kid w e` and times `τ - e`.
  have hF := lemmaF'' (d := N) (τ := τ) hwodd hnc (X := r * w) (shifts (w % 243))
    (fun e => L149.childRatio r e * L52.kid w e) (by
    intro e he
    obtain ⟨he1, he54, he3, -⟩ := hS e he
    obtain ⟨hk, -⟩ := L52.kid_spec he1 he3
    obtain ⟨-, -, hle⟩ := L149.childRatio_bounds he1 he54 hr hrN
    have hp54 : (2 : ℝ) ^ e ≤ 2 ^ 54 := pow_le_pow_right₀ (by norm_num) he54
    have hp0 : (0 : ℝ) < 2 ^ e := by positivity
    have hkR : (3 : ℝ) * L52.kid w e + 1 = 2 ^ e * w := by exact_mod_cast hk
    have hw0 : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    have hk0 : (0 : ℝ) ≤ L52.kid w e := Nat.cast_nonneg _
    refine ⟨he1, he3, ?_, ?_⟩
    · push_cast
      nlinarith
    · calc L149.childRatio r e * L52.kid w e ≤ 3 * r / 2 ^ e * L52.kid w e :=
            mul_le_mul_of_nonneg_right hle hk0
        _ = r * (3 * L52.kid w e) / 2 ^ e := by ring
        _ ≤ r * (2 ^ e * w) / 2 ^ e := by gcongr r * ?_ / _; linarith
        _ = r * w := by field_simp)
  -- the term bound from the induction hypothesis
  have hterm : ∀ e ∈ shifts (w % 243),
      cmin (L52.kid w e % 81) * wt e * r ^ ((21 : ℝ) / 32) *
          (1 - slow (L52.kid w e) (L149.childRatio r e) (τ - e)) ≤
        bigK * ((fSet (L52.kid w e) N (τ - e) (L149.childRatio r e * L52.kid w e)).card : ℝ) := by
    intro e he
    obtain ⟨he1, he54, he3, hk3, -⟩ := hS e he
    obtain ⟨hk, hkodd⟩ := L52.kid_spec he1 he3
    obtain ⟨hlo, hhi, -⟩ := L149.childRatio_bounds he1 he54 hr hrN
    have hkf : L52.Fertile (L52.kid w e) :=
      ⟨hkodd, hk3, fun hc => hnc (L52.OnCycle.of_kid hkodd hk hc)⟩
    have hb := ih (L52.kid w e) hkf (L149.childRatio r e) hlo hhi (τ - e)
    unfold TBound at hb
    have hwt := wt_mul_le e he1 he54 hr0
    have hwt0 : 0 ≤ wt e * r ^ ((21 : ℝ) / 32) :=
      mul_nonneg (wt_nonneg e he54) (Real.rpow_nonneg hr0 _)
    have hcm0 := cmin_nonneg (L52.kid w e % 81) (Nat.mod_lt _ (by norm_num))
    have hcvk := cv_nonneg (Nat.mod_lt (L52.kid w e) (by norm_num : 0 < 243))
    have hlead : cmin (L52.kid w e % 81) * wt e * r ^ ((21 : ℝ) / 32) ≤
        cv (L52.kid w e % 243) * L149.childRatio r e ^ ((21 : ℝ) / 32) := by
      calc cmin (L52.kid w e % 81) * wt e * r ^ ((21 : ℝ) / 32)
          = cmin (L52.kid w e % 81) * (wt e * r ^ ((21 : ℝ) / 32)) := by ring
        _ ≤ cv (L52.kid w e % 243) * (wt e * r ^ ((21 : ℝ) / 32)) :=
          mul_le_mul_of_nonneg_right (cmin_le_cv hk3) hwt0
        _ ≤ cv (L52.kid w e % 243) * L149.childRatio r e ^ ((21 : ℝ) / 32) :=
          mul_le_mul_of_nonneg_left hwt hcvk
    calc cmin (L52.kid w e % 81) * wt e * r ^ ((21 : ℝ) / 32) *
          (1 - slow (L52.kid w e) (L149.childRatio r e) (τ - e))
        ≤ cmin (L52.kid w e % 81) * wt e * r ^ ((21 : ℝ) / 32) *
          max 0 (1 - slow (L52.kid w e) (L149.childRatio r e) (τ - e)) :=
          mul_le_mul_of_nonneg_left (le_max_right _ _)
            (mul_nonneg (mul_nonneg hcm0 (wt_nonneg e he54)) (Real.rpow_nonneg hr0 _))
      _ ≤ cv (L52.kid w e % 243) * L149.childRatio r e ^ ((21 : ℝ) / 32) *
          max 0 (1 - slow (L52.kid w e) (L149.childRatio r e) (τ - e)) :=
          mul_le_mul_of_nonneg_right hlead (le_max_left _ _)
      _ ≤ _ := hb
  -- the sum of the children's counts
  have hsum : ∑ e ∈ shifts (w % 243), cmin (L52.kid w e % 81) * wt e * r ^ ((21 : ℝ) / 32) *
      (1 - slow (L52.kid w e) (L149.childRatio r e) (τ - e)) ≤
        bigK * (fSet w (N + 1) τ (r * w)).card := by
    calc _ ≤ ∑ e ∈ shifts (w % 243), bigK *
            ((fSet (L52.kid w e) N (τ - e) (L149.childRatio r e * L52.kid w e)).card : ℝ) :=
          Finset.sum_le_sum hterm
      _ = bigK * ((∑ e ∈ shifts (w % 243),
            (fSet (L52.kid w e) N (τ - e) (L149.childRatio r e * L52.kid w e)).card : ℕ) : ℝ) := by
          rw [Nat.cast_sum, Finset.mul_sum]
      _ ≤ bigK * (fSet w (N + 1) τ (r * w)).card := by
          refine mul_le_mul_of_nonneg_left ?_ bigK_nonneg
          exact_mod_cast hF
  -- the slow masses of the children against the potential row
  have hslow : ∀ e ∈ shifts (w % 243),
      cmin (L52.kid w e % 81) * wt e *
          slow (L52.kid w e) (L149.childRatio r e) (τ - e) ≤
        (2 : ℝ) ^ (-τ / 64) * r ^ ((9 : ℝ) / 256) *
          (cmin (r81 (w % 243) e) * wt e * uu e * hh (r243 (w % 729) e)) := by
    intro e he
    obtain ⟨he1, he54, he3, hk3, hm81, hm243⟩ := hS e he
    have hpow : (2 : ℝ) ^ (-(τ - e) / 64) = (2 : ℝ) ^ (-τ / 64) * (2 : ℝ) ^ ((e : ℝ) / 64) := by
      rw [← Real.rpow_add (by norm_num)]
      congr 1
      ring
    have hdn : 0 ≤ cmin (r81 (w % 243) e) * wt e * hh (r243 (w % 729) e) *
        (2 : ℝ) ^ (-τ / 64) := by
      have h0 : 0 ≤ cmin (L52.kid w e % 81) :=
        cmin_nonneg _ (Nat.mod_lt _ (by norm_num))
      have h1 : 1 ≤ hh (L52.kid w e % 243) := one_le_hh hk3
      rw [hm81] at h0
      rw [hm243] at h1
      exact mul_nonneg (mul_nonneg (mul_nonneg h0 (wt_nonneg e he54)) (by linarith))
        (Real.rpow_nonneg (by norm_num) _)
    have hU := uu_mul_le e he1 he54 hr0
    unfold slow
    rw [hm81, hm243, hpow]
    calc cmin (r81 (w % 243) e) * wt e *
          (hh (r243 (w % 729) e) * ((2 : ℝ) ^ (-τ / 64) * (2 : ℝ) ^ ((e : ℝ) / 64)) *
            L149.childRatio r e ^ ((9 : ℝ) / 256))
        = (cmin (r81 (w % 243) e) * wt e * hh (r243 (w % 729) e) * (2 : ℝ) ^ (-τ / 64)) *
          ((2 : ℝ) ^ ((e : ℝ) / 64) * L149.childRatio r e ^ ((9 : ℝ) / 256)) := by ring
      _ ≤ (cmin (r81 (w % 243) e) * wt e * hh (r243 (w % 729) e) * (2 : ℝ) ^ (-τ / 64)) *
          (uu e * r ^ ((9 : ℝ) / 256)) := mul_le_mul_of_nonneg_left hU hdn
      _ = _ := by ring
  have hrow := cert_h_real hw3
  have hcert := cert_b_real hw3
  -- the children's slow masses against the root's
  have hslowsum : ∑ e ∈ shifts (w % 243), cmin (L52.kid w e % 81) * wt e *
      slow (L52.kid w e) (L149.childRatio r e) (τ - e) ≤
        (∑ e ∈ shifts (w % 243), cmin (r81 (w % 243) e) * wt e) * slow w r τ := by
    calc _ ≤ ∑ e ∈ shifts (w % 243), (2 : ℝ) ^ (-τ / 64) * r ^ ((9 : ℝ) / 256) *
            (cmin (r81 (w % 243) e) * wt e * uu e * hh (r243 (w % 729) e)) :=
          Finset.sum_le_sum hslow
      _ = (2 : ℝ) ^ (-τ / 64) * r ^ ((9 : ℝ) / 256) *
            ∑ e ∈ shifts (w % 243),
              cmin (r81 (w % 243) e) * wt e * uu e * hh (r243 (w % 729) e) :=
          (Finset.mul_sum _ _ _).symm
      _ ≤ (2 : ℝ) ^ (-τ / 64) * r ^ ((9 : ℝ) / 256) *
            ((∑ e ∈ shifts (w % 243), cmin (r81 (w % 243) e) * wt e) * hh (w % 243)) :=
          mul_le_mul_of_nonneg_left hrow
            (mul_nonneg (Real.rpow_nonneg (by norm_num) _) (Real.rpow_nonneg hr0 _))
      _ = _ := by unfold slow; ring
  -- rewrite the residues of the children in the first sums
  have hrw : ∀ e ∈ shifts (w % 243), cmin (L52.kid w e % 81) = cmin (r81 (w % 243) e) := by
    intro e he
    rw [(hS e he).2.2.2.2.1]
  have hsum_eq : ∑ e ∈ shifts (w % 243), cmin (L52.kid w e % 81) * wt e =
      ∑ e ∈ shifts (w % 243), cmin (r81 (w % 243) e) * wt e :=
    Finset.sum_congr rfl fun e he => by rw [hrw e he]
  obtain ⟨D, hD⟩ : ∃ D : ℝ, D = ∑ e ∈ shifts (w % 243), cmin (L52.kid w e % 81) * wt e :=
    ⟨_, rfl⟩
  have hslowsum' : ∑ e ∈ shifts (w % 243), cmin (L52.kid w e % 81) * wt e *
      slow (L52.kid w e) (L149.childRatio r e) (τ - e) ≤ D * slow w r τ := by
    rw [hD, hsum_eq]
    exact hslowsum
  have hlow : D * r ^ ((21 : ℝ) / 32) * (1 - slow w r τ) ≤
      ∑ e ∈ shifts (w % 243), cmin (L52.kid w e % 81) * wt e * r ^ ((21 : ℝ) / 32) *
        (1 - slow (L52.kid w e) (L149.childRatio r e) (τ - e)) := by
    have hid : ∑ e ∈ shifts (w % 243), cmin (L52.kid w e % 81) * wt e * r ^ ((21 : ℝ) / 32) *
        (1 - slow (L52.kid w e) (L149.childRatio r e) (τ - e)) =
        r ^ ((21 : ℝ) / 32) * D - r ^ ((21 : ℝ) / 32) * ∑ e ∈ shifts (w % 243),
          cmin (L52.kid w e % 81) * wt e *
            slow (L52.kid w e) (L149.childRatio r e) (τ - e) := by
      rw [hD, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun e _ => by ring
    rw [hid]
    have hpow0 : 0 ≤ r ^ ((21 : ℝ) / 32) := Real.rpow_nonneg hr0 _
    have := mul_le_mul_of_nonneg_left hslowsum' hpow0
    linarith
  have hcertD : cv (w % 243) ≤ D := by rw [hD, hsum_eq]; exact hcert
  unfold TBound
  have hpow0 : 0 ≤ r ^ ((21 : ℝ) / 32) := Real.rpow_nonneg hr0 _
  rcases le_or_gt 1 (slow w r τ) with h1 | h1
  · rw [max_eq_left (by linarith), mul_zero]
    exact mul_nonneg bigK_nonneg (Nat.cast_nonneg _)
  · rw [max_eq_right (by linarith)]
    calc cv (w % 243) * r ^ ((21 : ℝ) / 32) * (1 - slow w r τ)
        ≤ D * r ^ ((21 : ℝ) / 32) * (1 - slow w r τ) :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hcertD hpow0) (by linarith)
      _ ≤ _ := hlow.trans hsum

/-- (Lemma H with time, the induction over `y ∈ [0, smax + N delta]`) The class
bound with time holds at depth `N` for every fertile non-cycle root on the
range `1 ≤ r ≤ 2^54 rho^N`, at every time allowance. -/
theorem lemmaH_range (N : ℕ) :
    ∀ w, L52.Fertile w → ∀ r : ℝ, 1 ≤ r → r ≤ 2 ^ 54 * L149.rho ^ N → ∀ τ : ℝ,
      TBound w r N τ := by
  induction N with
  | zero =>
    intro w hw r hr1 hr τ
    exact bound_base hw.1 (fun h => hw.2.1 (Nat.mod_eq_zero_of_dvd h)) hr1 (by simpa using hr) 0 τ
  | succ N ih =>
    intro w hw r hr1 hrN τ
    rcases le_or_gt r (2 ^ 54) with hr | hr
    · exact bound_base hw.1 (fun h => hw.2.1 (Nat.mod_eq_zero_of_dvd h)) hr1 hr (N + 1) τ
    · exact step_bound hw hr hrN τ ih

/-! ## The uniform arbitrary fertile root -/

/-- The set of fertile odd integers reaching `b` with the whole path at most
`X`, at most `1 + ⌈32 log_2 X⌉` odd edges and at most
`(9/4) log_2 (X/b) + 77` shortcut steps, as in the statement. -/
def fastSet (b : ℕ) (X : ℝ) : Set ℕ :=
  {n : ℕ | n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = b ∧
    (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧
    oddEdges n k ≤ 1 + ⌈32 * Real.logb 2 X⌉₊ ∧
    (shortcutTime n k : ℝ) ≤ 9 / 4 * Real.logb 2 (X / b) + 77}

theorem fastSet_subset (b : ℕ) (X : ℝ) : fastSet b X ⊆ floorSet b X := fun n hn => by
  obtain ⟨h1, h2, k, hk, hX, hd, -⟩ := hn
  exact ⟨h1, h2, k, hk, hX, hd⟩

theorem fastSet_finite (b : ℕ) (X : ℝ) : (fastSet b X).Finite :=
  (floorSet_finite b X).subset (fastSet_subset b X)

/-- Appending the edge `u → w` of the branch node `2^s w` to a fertile odd
path to `u` with at most `τ` shortcut steps stays in the box, adds one odd
edge and `s` shortcut steps. -/
theorem fPath_extend {X : ℝ} {d : ℕ} {τ : ℝ} {u w s n : ℕ} (hu : u % 2 = 1)
    (hus : 3 * u + 1 = 2 ^ s * w) (hsX : ((2 ^ s * w : ℕ) : ℝ) ≤ X) (h : FPath X d τ u n) :
    n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = w ∧
      (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧ oddEdges n k ≤ d + 1 ∧
      (shortcutTime n k : ℝ) ≤ τ + s := by
  obtain ⟨hn2, hn3, k, hk, hkX, hke, hkt⟩ := h
  have hoe : oddEdges n ((s + 1) + k) = oddEdges n k + 1 := by
    rw [add_comm (s + 1) k, oddEdges_add, hk, oddEdges_kid hu hus]
  refine ⟨hn2, hn3, (s + 1) + k, ?_, fun j hj => ?_, ?_, ?_⟩
  · have hd := L52.iterate_kid_add hu hus 0
    rw [add_zero, Function.iterate_zero, id] at hd
    rw [Function.iterate_add_apply, hk, hd]
  · rcases le_or_gt j k with hjk | hjk
    · exact hkX j hjk
    · have hsplit : collatzC^[j] n = collatzC^[j - k] u := by
        rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel hjk.le]
      have hle := L52.iterate_kid_le hu hus (i := j - k) (by omega) (by omega)
      rw [hsplit]
      exact le_trans (by exact_mod_cast hle) hsX
  · rw [hoe]
    omega
  · have hle := oddEdges_le n k
    have hsc : shortcutTime n ((s + 1) + k) = s + shortcutTime n k := by
      unfold shortcutTime
      rw [hoe]
      omega
    rw [hsc]
    push_cast
    linarith

/-- (The constant) `2 K (64/3)^(21/32) ≤ 2^46`, from
`(2 c_107)^32 (2^60/3)^21 ≤ 2^(46 * 32)`. -/
theorem cert_large : bigK * (64 / 3 : ℝ) ^ ((21 : ℝ) / 32) * 2 ≤ 2 ^ 46 := by
  have hc : cv 107 = 424413086215 / 68719476736 := by
    norm_num [cv, cvQ]
  have hP : bigK * (64 / 3 : ℝ) ^ ((21 : ℝ) / 32) =
      cv 107 * ((2 ^ 60 / 3 : ℝ)) ^ ((21 : ℝ) / 32) := by
    rw [bigK, mul_assoc, mul_comm (((2 : ℝ) ^ 54) ^ ((21 : ℝ) / 32)),
      ← mul_assoc, mul_assoc, ← Real.mul_rpow (by norm_num) (by norm_num)]
    norm_num
  rw [hP]
  refine le_of_pow_le_pow_left₀ (n := 32) (by norm_num) (by norm_num) ?_
  have hpow : (((2 ^ 60 / 3 : ℝ)) ^ ((21 : ℝ) / 32)) ^ (32 : ℕ) = (2 ^ 60 / 3 : ℝ) ^ 21 := by
    rw [← Real.rpow_mul_natCast (by norm_num)]
    norm_num
  rw [mul_pow, mul_pow, hpow, hc]
  norm_num

/-- `(9/4) log_2 3 < 4`, from `3^9 < 2^16`. -/
theorem logb_three_lt : 9 / 4 * Real.logb 2 3 < 4 := by
  have h : Real.logb 2 3 < 16 / 9 := by
    rw [Real.logb_lt_iff_lt_rpow (by norm_num) (by norm_num)]
    refine lt_of_pow_lt_pow_left₀ 9 (by positivity) ?_
    rw [← Real.rpow_mul_natCast (by norm_num)]
    norm_num
  linarith

/-- The fast subset: for a fertile odd root `b` and real `X ≥ 64 b`, at least
`2^(-46) (X/b)^(21/32)` fertile odd integers reach `b` within the box, the
depth and the shortcut time of the statement. -/
theorem fast_floor {b : ℕ} (hb : b % 2 = 1) (hb3 : ¬ 3 ∣ b) {X : ℝ} (hX : 64 * (b : ℝ) ≤ X) :
    (1 / 2 ^ 46 : ℝ) * (X / b) ^ ((21 : ℝ) / 32) ≤ ((fastSet b X).ncard : ℝ) := by
  have hb3' : b % 3 ≠ 0 := fun h => hb3 (Nat.dvd_of_mod_eq_zero h)
  obtain ⟨u, s, hu, hs1, hs6, hus⟩ := exists_seed' hb3'
  have hu1 : 1 ≤ u := by have := hu.1; omega
  have hb1 : 1 ≤ b := by omega
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb1
  have huR : (0 : ℝ) < u := by exact_mod_cast hu1
  have hp6 : (2 : ℝ) ^ s ≤ 64 := by
    calc (2 : ℝ) ^ s ≤ 2 ^ 6 := pow_le_pow_right₀ (by norm_num) hs6
      _ = 64 := by norm_num
  have hp2 : (2 : ℝ) ≤ 2 ^ s := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ s := pow_le_pow_right₀ (by norm_num) hs1
  have hkR : (3 : ℝ) * u + 1 = 2 ^ s * b := by exact_mod_cast hus
  have hultR : (3 : ℝ) * u < 64 * b := by nlinarith
  have hb1R : (1 : ℝ) ≤ b := by exact_mod_cast hb1
  have hbu : (b : ℝ) ≤ 3 * u := by nlinarith [mul_le_mul_of_nonneg_right hp2 hbR.le]
  have hsX : ((2 ^ s * b : ℕ) : ℝ) ≤ X := by push_cast; nlinarith
  have hX0 : 0 < X := by linarith
  have hux : (u : ℝ) ≤ X := by linarith
  have hr1 : 1 ≤ X / u := by rw [le_div_iff₀ huR]; linarith
  have hr0 : 0 < X / u := by linarith
  have hrho : X / u ≤ 2 ^ 54 * L149.rho ^ ⌈32 * Real.logb 2 X⌉₊ := by
    have h1 : X / u ≤ X := div_le_self hX0.le (by exact_mod_cast hu1)
    have h2 := le_rho_pow hX0
    have h3 : 0 ≤ L149.rho ^ ⌈32 * Real.logb 2 X⌉₊ :=
      pow_nonneg (lt_trans one_pos L149.one_lt_rho).le _
    nlinarith
  -- the time allowance at `u`
  set τ : ℝ := 9 / 4 * Real.logb 2 (X / b) + 77 - s with hτ
  have hH := lemmaH_range ⌈32 * Real.logb 2 X⌉₊ u hu (X / u) hr1 hrho τ
  unfold TBound at hH
  rw [div_mul_cancel₀ X huR.ne'] at hH
  -- the slow mass is at most 1/2
  have hslow : slow u (X / u) τ ≤ 1 / 2 := by
    have hL : Real.logb 2 (X / u) ≤ Real.logb 2 (X / b) + Real.logb 2 3 := by
      rw [← Real.logb_mul (by positivity) (by norm_num)]
      refine Real.logb_le_logb_of_le (by norm_num) hr0 ?_
      rw [div_le_iff₀ huR]
      calc X = X / b * b := (div_mul_cancel₀ X hbR.ne').symm
        _ ≤ X / b * (3 * u) := mul_le_mul_of_nonneg_left hbu (div_nonneg hX0.le hbR.le)
        _ = X / b * 3 * u := by ring
    have h3 := logb_three_lt
    have hexp : -τ / 64 + Real.logb 2 (X / u) * (9 / 256) ≤ -(67 : ℝ) / 64 := by
      have hs6' : (s : ℝ) ≤ 6 := by exact_mod_cast hs6
      rw [hτ]
      nlinarith
    have hrpow : (X / u) ^ ((9 : ℝ) / 256) = (2 : ℝ) ^ (Real.logb 2 (X / u) * (9 / 256)) := by
      conv_lhs => rw [← Real.rpow_logb (b := 2) (by norm_num) (by norm_num) hr0]
      rw [← Real.rpow_mul (by norm_num)]
    have hu3 : u % 3 ≠ 0 := hu.2.1
    have hh2 : 2 * hh (u % 243) ≤ (2 : ℝ) ^ ((67 : ℝ) / 64) := by
      refine le_of_pow_le_pow_left₀ (n := 64) (by norm_num) (by positivity) ?_
      rw [← Real.rpow_mul_natCast (by norm_num)]
      have e1 : (67 : ℝ) / 64 * ((64 : ℕ) : ℝ) = ((67 : ℕ) : ℝ) := by push_cast; ring
      rw [e1, Real.rpow_natCast]
      exact hh_pow_le hu3
    have hH1 := one_le_hh hu3
    unfold slow
    rw [hrpow, mul_assoc, ← Real.rpow_add (by norm_num)]
    calc hh (u % 243) * (2 : ℝ) ^ (-τ / 64 + Real.logb 2 (X / u) * (9 / 256))
        ≤ hh (u % 243) * (2 : ℝ) ^ (-(67 : ℝ) / 64) :=
          mul_le_mul_of_nonneg_left
            (Real.rpow_le_rpow_of_exponent_le (by norm_num) hexp) (by linarith)
      _ = (2 * hh (u % 243)) * (2 : ℝ) ^ (-(67 : ℝ) / 64) / 2 := by ring
      _ ≤ (2 : ℝ) ^ ((67 : ℝ) / 64) * (2 : ℝ) ^ (-(67 : ℝ) / 64) / 2 := by
          gcongr
      _ = 1 / 2 := by
          rw [← Real.rpow_add (by norm_num)]
          norm_num
  -- the count of the constructed subset
  have hmax : 1 / 2 ≤ max 0 (1 - slow u (X / u) τ) := le_max_of_le_right (by linarith)
  have hr0' : 0 ≤ (X / u) ^ ((21 : ℝ) / 32) := Real.rpow_nonneg hr0.le _
  have hcv := one_le_cv hu.2.1
  have hmain : (X / u) ^ ((21 : ℝ) / 32) / 2 ≤ bigK * (fSet u ⌈32 * Real.logb 2 X⌉₊ τ X).card := by
    calc (X / u) ^ ((21 : ℝ) / 32) / 2
        ≤ cv (u % 243) * (X / u) ^ ((21 : ℝ) / 32) * max 0 (1 - slow u (X / u) τ) := by
          have h1 : (X / u) ^ ((21 : ℝ) / 32) ≤ cv (u % 243) * (X / u) ^ ((21 : ℝ) / 32) :=
            le_mul_of_one_le_left hr0' hcv
          nlinarith [mul_le_mul h1 hmax (by norm_num) (by positivity)]
      _ ≤ _ := hH
  have hsub : (fSet u ⌈32 * Real.logb 2 X⌉₊ τ X : Set ℕ) ⊆ fastSet b X := by
    intro n hn
    obtain ⟨h1, h2, k, hk, hkX, hke, hkt⟩ := fPath_extend hu.1 hus hsX
      (mem_fSet.mp (Finset.mem_coe.mp hn))
    refine ⟨h1, h2, k, hk, hkX, by omega, ?_⟩
    rw [hτ] at hkt
    linarith
  have hcount : ((fSet u ⌈32 * Real.logb 2 X⌉₊ τ X).card : ℝ) ≤ (fastSet b X).ncard := by
    have := Set.ncard_le_ncard hsub (fastSet_finite b X)
    rw [Set.ncard_coe_finset] at this
    exact_mod_cast this
  have hexp : (0 : ℝ) ≤ 21 / 32 := by norm_num
  have hxm0 : 0 ≤ X / b := div_nonneg hX0.le hbR.le
  have hxmu : X / b ≤ 64 / 3 * (X / u) := by
    rw [div_le_iff₀ hbR, mul_div_assoc', div_mul_eq_mul_div, le_div_iff₀ huR]
    nlinarith
  have hpow : (X / b) ^ ((21 : ℝ) / 32) ≤
      (64 / 3 : ℝ) ^ ((21 : ℝ) / 32) * (X / u) ^ ((21 : ℝ) / 32) := by
    rw [← Real.mul_rpow (by norm_num) hr0.le]
    exact Real.rpow_le_rpow hxm0 hxmu hexp
  have hcert := cert_large
  have h64 : 0 ≤ (64 / 3 : ℝ) ^ ((21 : ℝ) / 32) := Real.rpow_nonneg (by norm_num) _
  have hP0 : (0 : ℝ) ≤ (fastSet b X).ncard := Nat.cast_nonneg _
  have hK : (X / u) ^ ((21 : ℝ) / 32) ≤ 2 * (bigK * (fastSet b X).ncard) := by
    have := mul_le_mul_of_nonneg_left hcount bigK_nonneg
    linarith
  calc (1 / 2 ^ 46 : ℝ) * (X / b) ^ ((21 : ℝ) / 32)
      ≤ (1 / 2 ^ 46 : ℝ) * ((64 / 3 : ℝ) ^ ((21 : ℝ) / 32) *
          (2 * (bigK * (fastSet b X).ncard))) := by
        refine mul_le_mul_of_nonneg_left (hpow.trans ?_) (by norm_num)
        exact mul_le_mul_of_nonneg_left hK h64
    _ = (bigK * (64 / 3 : ℝ) ^ ((21 : ℝ) / 32) * 2) / 2 ^ 46 * (fastSet b X).ncard := by ring
    _ ≤ 1 * (fastSet b X).ncard := by
        refine mul_le_mul_of_nonneg_right ?_ hP0
        rw [div_le_one (by positivity)]
        exact hcert
    _ = (fastSet b X).ncard := one_mul _

/-! ## The three-quarter ceiling of the minimum-of-lifts kernel -/

/-- `a = 2^(3/4)`. -/
noncomputable def ceilA : ℝ :=
  (2 : ℝ) ^ ((3 : ℝ) / 4)

/-- `K = 3^(3/4)`. -/
noncomputable def ceilK : ℝ :=
  (3 : ℝ) ^ ((3 : ℝ) / 4)

/-- The majorant `B_e` of the weights `2^(-theta t(e))`, `theta ≥ 3/4`:
`B_0 = 0`, `B_1 = 1` (`t(1) ≥ 0`), and `B_e = 3^(3/4) 2^(-3e/4)` for
`e ≥ 2`. -/
noncomputable def ceilB (e : ℕ) : ℝ :=
  if e = 0 then 0 else if e = 1 then 1 else ceilK * (ceilA⁻¹) ^ e

theorem ceilA_pow : ceilA ^ 4 = 8 := by
  rw [ceilA, ← Real.rpow_mul_natCast (by norm_num)]
  norm_num

theorem ceilK_pow : ceilK ^ 4 = 27 := by
  rw [ceilK, ← Real.rpow_mul_natCast (by norm_num)]
  norm_num

theorem ceilA_pos : 0 < ceilA :=
  Real.rpow_pos_of_pos (by norm_num) _

theorem ceilK_pos : 0 < ceilK :=
  Real.rpow_pos_of_pos (by norm_num) _

/-- `2^(3/4) > 1681/1000`, by fourth powers. -/
theorem ceilA_gt : 1681 / 1000 < ceilA := by
  by_contra h
  replace h := not_lt.mp h
  have := pow_le_pow_left₀ ceilA_pos.le h 4
  rw [ceilA_pow] at this
  norm_num at this

/-- `3^(3/4) < 57/25`, by fourth powers. -/
theorem ceilK_lt : ceilK < 57 / 25 := by
  by_contra h
  replace h := not_lt.mp h
  have := pow_le_pow_left₀ (by norm_num) h 4
  rw [ceilK_pow] at this
  norm_num at this

/-- The majorant is summable with total `1 + K a^(-2) / (1 - a^(-1))`. -/
theorem ceilB_hasSum :
    HasSum ceilB (ceilK * (ceilA⁻¹) ^ 2 / (1 - ceilA⁻¹) + 1) := by
  have hA := ceilA_gt
  have hapos := ceilA_pos
  have hinv0 : 0 ≤ ceilA⁻¹ := inv_nonneg.mpr hapos.le
  have hinv1 : ceilA⁻¹ < 1 := inv_lt_one_of_one_lt₀ (by linarith)
  have hg := (hasSum_geometric_of_lt_one hinv0 hinv1).mul_left (ceilK * (ceilA⁻¹) ^ 2)
  rw [← hasSum_nat_add_iff' 2]
  convert hg using 1
  · funext n
    simp only [ceilB, show n + 2 ≠ 0 by omega, show n + 2 ≠ 1 by omega, ↓reduceIte]
    rw [pow_add]
    ring_nf
  · simp [Finset.sum_range_succ, ceilB, div_eq_mul_inv]

/-- The total of the majorant is below `3`: `3^(3/4) / (2^(3/4)(2^(3/4) - 1)) < 2`. -/
theorem ceilB_total_lt : ceilK * (ceilA⁻¹) ^ 2 / (1 - ceilA⁻¹) + 1 < 3 := by
  have hA := ceilA_gt
  have hK := ceilK_lt
  have hapos := ceilA_pos
  have hKpos := ceilK_pos
  have hid : ceilK * (ceilA⁻¹) ^ 2 / (1 - ceilA⁻¹) = ceilK / (ceilA * (ceilA - 1)) := by
    have : ceilA - 1 ≠ 0 := by linarith
    field_simp
  rw [hid]
  have hden : 1681 / 1000 * (681 / 1000) < ceilA * (ceilA - 1) := by nlinarith
  have hden0 : 0 < ceilA * (ceilA - 1) := by nlinarith
  have : ceilK / (ceilA * (ceilA - 1)) < 2 := by
    rw [div_lt_iff₀ hden0]
    nlinarith
  linarith

/-- The weights of the kernel are at most the majorant, for `e ≥ 1`, `theta ≥ 3/4`
and `0 ≤ t(1)`. -/
theorem weight_le_ceilB {θ t1 : ℝ} (hθ : 3 / 4 ≤ θ) (ht0 : 0 ≤ t1) {e : ℕ} (he : 1 ≤ e) :
    (2 : ℝ) ^ (-θ * tExp t1 e) ≤ ceilB e := by
  rcases he.lt_or_eq with h | h
  · have hne : e ≠ 1 := by omega
    have h0 : e ≠ 0 := by omega
    simp only [ceilB, tExp, h0, hne, ↓reduceIte]
    have he2 : (2 : ℝ) ≤ e := by exact_mod_cast h
    -- `2^(-theta (e - log_2 3)) = (3/2^e)^theta`
    have h3 : (3 : ℝ) / 2 ^ e = (2 : ℝ) ^ (Real.logb 2 3 - e) := by
      rw [Real.rpow_sub (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) (by norm_num),
        Real.rpow_natCast]
    have h4 : (2 : ℝ) ^ (-θ * ((e : ℝ) - Real.logb 2 3)) = ((3 : ℝ) / 2 ^ e) ^ θ := by
      rw [h3, ← Real.rpow_mul (by norm_num)]
      congr 1
      ring
    rw [h4]
    have hb0 : (0 : ℝ) < 3 / 2 ^ e := by positivity
    have hb1 : (3 : ℝ) / 2 ^ e ≤ 1 := by
      have : (4 : ℝ) ≤ 2 ^ e := by
        calc (4 : ℝ) = 2 ^ 2 := by norm_num
          _ ≤ 2 ^ e := pow_le_pow_right₀ (by norm_num) h
      rw [div_le_one (by positivity)]
      linarith
    calc ((3 : ℝ) / 2 ^ e) ^ θ ≤ ((3 : ℝ) / 2 ^ e) ^ ((3 : ℝ) / 4) :=
          Real.rpow_le_rpow_of_exponent_ge hb0 hb1 hθ
      _ = ceilK * (ceilA⁻¹) ^ e := by
          rw [Real.div_rpow (by norm_num) (by positivity), ceilK, ceilA, inv_pow, div_eq_mul_inv,
            ← Real.rpow_natCast, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
            ← Real.rpow_mul (by norm_num)]
          congr 2
          ring_nf
  · subst h
    simp only [ceilB, tExp, one_ne_zero, ↓reduceIte]
    refine Real.rpow_le_one_of_one_le_of_nonpos (by norm_num) ?_
    nlinarith

/-- The summand of the kernel at modulus `3 q`, with `q = 3^(d-1)`. -/
noncomputable def gterm (q : ℕ) (θ t1 : ℝ) (c : ℕ → ℝ) (e m : ℕ) : ℝ :=
  if 1 ≤ e ∧ 2 ^ e * m % 3 = 1 ∧ childRes (3 * q) m e % 3 ≠ 0 then
    (2 : ℝ) ^ (-θ * tExp t1 e) *
      min (min (c (childRes (3 * q) m e)) (c (childRes (3 * q) m e + q)))
        (c (childRes (3 * q) m e + 2 * q))
  else 0

/-- The kernel at modulus `3^d` is the sum of `gterm` at `q = 3^(d-1)`. -/
theorem kernel_eq {d : ℕ} (hd : 1 ≤ d) (θ t1 : ℝ) (c : ℕ → ℝ) (m : ℕ) :
    kernel d θ t1 c m = ∑' e : ℕ, gterm (3 ^ (d - 1)) θ t1 c e m := by
  have h : (3 : ℕ) ^ d = 3 * 3 ^ (d - 1) := by
    rw [← pow_succ']
    congr 1
    omega
  simp only [kernel, gterm, h]

/-- The inverse child lies below `q`. -/
theorem childRes_lt {q : ℕ} (hq : 0 < q) (m e : ℕ) : childRes (3 * q) m e < q := by
  unfold childRes
  have := Nat.mod_lt (2 ^ e * m) (show 0 < 3 * q by omega)
  omega

/-- `m ↦ r_e(m)` is injective on the eligible residues. -/
theorem childRes_inj {q k m m' e : ℕ} (hq : q = 3 ^ k) (hm : m < 3 * q) (hm' : m' < 3 * q)
    (h1 : 2 ^ e * m % 3 = 1) (h1' : 2 ^ e * m' % 3 = 1)
    (h : childRes (3 * q) m e = childRes (3 * q) m' e) : m = m' := by
  have hQ3 : 3 ∣ 3 * q := dvd_mul_right 3 q
  have hx : 2 ^ e * m % (3 * q) % 3 = 1 := by
    rw [Nat.mod_mod_of_dvd _ hQ3]
    exact h1
  have hx' : 2 ^ e * m' % (3 * q) % 3 = 1 := by
    rw [Nat.mod_mod_of_dvd _ hQ3]
    exact h1'
  unfold childRes at h
  have hxx : 2 ^ e * m % (3 * q) = 2 ^ e * m' % (3 * q) := by omega
  have hcop : Nat.gcd (3 * q) (2 ^ e) = 1 := by
    rw [hq, ← pow_succ']
    exact Nat.Coprime.pow (k + 1) e (by norm_num)
  have hmod : m ≡ m' [MOD 3 * q] := Nat.ModEq.cancel_left_of_coprime hcop hxx
  calc m = m % (3 * q) := (Nat.mod_eq_of_lt hm).symm
    _ = m' % (3 * q) := hmod
    _ = m' := Nat.mod_eq_of_lt hm'

/-- The fertile part of `c`: `c m` on residues prime to `3`, `0` elsewhere. -/
noncomputable def fert (c : ℕ → ℝ) (m : ℕ) : ℝ :=
  if m % 3 = 0 then 0 else c m

theorem fert_nonneg {q : ℕ} {c : ℕ → ℝ} (hpos : ∀ m, m < 3 * q → ¬ 3 ∣ m → 0 < c m) {m : ℕ}
    (hm : m < 3 * q) : 0 ≤ fert c m := by
  unfold fert
  split_ifs with h
  · exact le_rfl
  · exact (hpos m hm (fun h' => h (Nat.mod_eq_zero_of_dvd h'))).le

theorem gterm_nonneg {q : ℕ} (hq : 0 < q) (hq3 : 3 ∣ q) {θ t1 : ℝ} {c : ℕ → ℝ}
    (hpos : ∀ m, m < 3 * q → ¬ 3 ∣ m → 0 < c m) (e m : ℕ) : 0 ≤ gterm q θ t1 c e m := by
  unfold gterm
  split_ifs with h
  · obtain ⟨-, -, h3⟩ := h
    have hr := childRes_lt hq m e
    have p0 := hpos (childRes (3 * q) m e) (by omega) (by omega)
    have p1 := hpos (childRes (3 * q) m e + q) (by omega) (by omega)
    have p2 := hpos (childRes (3 * q) m e + 2 * q) (by omega) (by omega)
    exact mul_nonneg (by positivity) (le_min (le_min p0.le p1.le) p2.le)
  · exact le_rfl

/-- The sum over `3 q` residues is the sum over `q` residues and their two lifts. -/
theorem sum_split (q : ℕ) (f : ℕ → ℝ) :
    ∑ m ∈ Finset.range (3 * q), f m =
      ∑ r ∈ Finset.range q, (f r + f (r + q) + f (r + 2 * q)) := by
  rw [show 3 * q = q + (q + q) by ring, Finset.sum_range_add, Finset.sum_range_add,
    Finset.sum_add_distrib, Finset.sum_add_distrib]
  rw [add_assoc]
  congr 1
  congr 1
  · exact Finset.sum_congr rfl fun r _ => by rw [add_comm]
  · exact Finset.sum_congr rfl fun r _ => by rw [show q + (q + r) = r + 2 * q by ring]

/-- The three lifts of the fertile residues below `q` account for the fertile
residues below `3 q`. -/
theorem sum_fertile (q : ℕ) (hq3 : 3 ∣ q) (c : ℕ → ℝ) :
    ∑ m ∈ Finset.range (3 * q), fert c m =
      ∑ r ∈ (Finset.range q).filter (fun r => r % 3 ≠ 0), (c r + c (r + q) + c (r + 2 * q)) := by
  rw [sum_split, Finset.sum_filter]
  refine Finset.sum_congr rfl fun r _ => ?_
  have hq3' : q % 3 = 0 := Nat.mod_eq_zero_of_dvd hq3
  unfold fert
  by_cases h : r % 3 = 0
  · have h1 : (r + q) % 3 = 0 := by omega
    have h2 : (r + 2 * q) % 3 = 0 := by omega
    simp [h, h1, h2]
  · have h1 : ¬ (r + q) % 3 = 0 := by omega
    have h2 : ¬ (r + 2 * q) % 3 = 0 := by omega
    simp [h, h1, h2]

/-- For `e ≥ 1`, the sum over the residues of the `e`-th term is at most
`2^(-theta t(e))/3` times the fertile sum: `m ↦ r_e(m)` is injective into the
fertile residues below `q`, and the minimum of the three lifts is at most
their mean. -/
theorem slice_le {q k : ℕ} (hq : q = 3 ^ k) (hk : 1 ≤ k) {θ t1 : ℝ} (hθ : 3 / 4 ≤ θ)
    (ht0 : 0 ≤ t1) {c : ℕ → ℝ} (hpos : ∀ m, m < 3 * q → ¬ 3 ∣ m → 0 < c m) (e : ℕ) :
    ∑ m ∈ Finset.range (3 * q), gterm q θ t1 c e m ≤
      ceilB e / 3 * ∑ m ∈ Finset.range (3 * q), fert c m := by
  have hq0 : 0 < q := by rw [hq]; positivity
  have hq3 : 3 ∣ q := by rw [hq]; exact dvd_pow_self 3 (by omega)
  have hq3' : q % 3 = 0 := Nat.mod_eq_zero_of_dvd hq3
  have hS0 : 0 ≤ ∑ m ∈ Finset.range (3 * q), fert c m :=
    Finset.sum_nonneg fun m hm => fert_nonneg hpos (Finset.mem_range.mp hm)
  rcases Nat.eq_zero_or_pos e with rfl | he
  · have h0 : ∀ m, gterm q θ t1 c 0 m = 0 := fun m => by simp [gterm]
    simp [h0, ceilB]
  · have he1 : 1 ≤ e := he
    have hw0 : 0 ≤ (2 : ℝ) ^ (-θ * tExp t1 e) := by positivity
    have hwB := weight_le_ceilB hθ ht0 he1
    -- the minimum of the three lifts
    set mn : ℕ → ℝ := fun r => min (min (c r) (c (r + q))) (c (r + 2 * q)) with hmn
    have hmn_avg : ∀ r, mn r ≤ (c r + c (r + q) + c (r + 2 * q)) / 3 := by
      intro r
      have h1 : mn r ≤ c r := (min_le_left _ _).trans (min_le_left _ _)
      have h2 : mn r ≤ c (r + q) := (min_le_left _ _).trans (min_le_right _ _)
      have h3 : mn r ≤ c (r + 2 * q) := min_le_right _ _
      linarith
    have hmn_nonneg : ∀ r, r < q → r % 3 ≠ 0 → 0 ≤ mn r := by
      intro r hr h3
      have p0 := hpos r (by omega) (by omega)
      have p1 := hpos (r + q) (by omega) (by omega)
      have p2 := hpos (r + 2 * q) (by omega) (by omega)
      exact le_min (le_min p0.le p1.le) p2.le
    set E := (Finset.range (3 * q)).filter
      (fun m => 2 ^ e * m % 3 = 1 ∧ childRes (3 * q) m e % 3 ≠ 0) with hE
    set R := (Finset.range q).filter (fun r => r % 3 ≠ 0) with hR
    have h1 : ∑ m ∈ Finset.range (3 * q), gterm q θ t1 c e m =
        ∑ m ∈ E, (2 : ℝ) ^ (-θ * tExp t1 e) * mn (childRes (3 * q) m e) := by
      rw [hE, Finset.sum_filter]
      refine Finset.sum_congr rfl fun m _ => ?_
      simp only [gterm, he1, true_and, hmn]
    have hinj : ∀ x ∈ E, ∀ y ∈ E, childRes (3 * q) x e = childRes (3 * q) y e → x = y := by
      intro x hx y hy hxy
      simp only [hE, Finset.mem_filter, Finset.mem_range] at hx hy
      exact childRes_inj hq hx.1 hy.1 hx.2.1 hy.2.1 hxy
    have himg : E.image (fun m => childRes (3 * q) m e) ⊆ R := by
      intro r hr
      simp only [Finset.mem_image, hE, Finset.mem_filter, Finset.mem_range] at hr
      obtain ⟨m, ⟨-, -, h3⟩, rfl⟩ := hr
      simp only [hR, Finset.mem_filter, Finset.mem_range]
      exact ⟨childRes_lt hq0 m e, h3⟩
    calc ∑ m ∈ Finset.range (3 * q), gterm q θ t1 c e m
        = ∑ r ∈ E.image (fun m => childRes (3 * q) m e), (2 : ℝ) ^ (-θ * tExp t1 e) * mn r := by
          rw [h1, Finset.sum_image hinj]
      _ ≤ ∑ r ∈ R, (2 : ℝ) ^ (-θ * tExp t1 e) * mn r := by
          refine Finset.sum_le_sum_of_subset_of_nonneg himg fun r hr _ => ?_
          simp only [hR, Finset.mem_filter, Finset.mem_range] at hr
          exact mul_nonneg hw0 (hmn_nonneg r hr.1 hr.2)
      _ ≤ ∑ r ∈ R, (2 : ℝ) ^ (-θ * tExp t1 e) *
            ((c r + c (r + q) + c (r + 2 * q)) / 3) :=
          Finset.sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (hmn_avg r) hw0
      _ = (2 : ℝ) ^ (-θ * tExp t1 e) / 3 *
            ∑ r ∈ R, (c r + c (r + q) + c (r + 2 * q)) := by
          rw [Finset.mul_sum]
          exact Finset.sum_congr rfl fun r _ => by ring
      _ = (2 : ℝ) ^ (-θ * tExp t1 e) / 3 * ∑ m ∈ Finset.range (3 * q), fert c m := by
          rw [sum_fertile q hq3 c]
      _ ≤ ceilB e / 3 * ∑ m ∈ Finset.range (3 * q), fert c m :=
          mul_le_mul_of_nonneg_right (by linarith) hS0

/-- A term of the kernel is at most the majorant times the fertile sum. -/
theorem gterm_le {q : ℕ} (hq : 0 < q) (hq3 : 3 ∣ q) {θ t1 : ℝ} (hθ : 3 / 4 ≤ θ)
    (ht0 : 0 ≤ t1) {c : ℕ → ℝ} (hpos : ∀ m, m < 3 * q → ¬ 3 ∣ m → 0 < c m) (e m : ℕ) :
    gterm q θ t1 c e m ≤ ceilB e * ∑ m' ∈ Finset.range (3 * q), fert c m' := by
  have hq3' : q % 3 = 0 := Nat.mod_eq_zero_of_dvd hq3
  unfold gterm
  split_ifs with h
  · obtain ⟨he1, -, h3⟩ := h
    have hr := childRes_lt hq m e
    have hw0 : 0 ≤ (2 : ℝ) ^ (-θ * tExp t1 e) := by positivity
    have hwB := weight_le_ceilB hθ ht0 he1
    have p0 := hpos (childRes (3 * q) m e) (by omega) (by omega)
    have p1 := hpos (childRes (3 * q) m e + q) (by omega) (by omega)
    have p2 := hpos (childRes (3 * q) m e + 2 * q) (by omega) (by omega)
    have hmn0 : 0 ≤ min (min (c (childRes (3 * q) m e)) (c (childRes (3 * q) m e + q)))
        (c (childRes (3 * q) m e + 2 * q)) := le_min (le_min p0.le p1.le) p2.le
    have hfs : c (childRes (3 * q) m e) ≤ ∑ m' ∈ Finset.range (3 * q), fert c m' := by
      have := Finset.single_le_sum (f := fert c) (s := Finset.range (3 * q))
        (fun m' hm' => fert_nonneg hpos (Finset.mem_range.mp hm'))
        (Finset.mem_range.mpr (show childRes (3 * q) m e < 3 * q by omega))
      simp only [fert, show ¬ (childRes (3 * q) m e % 3 = 0) from h3, ↓reduceIte] at this
      exact this
    have hmin : min (min (c (childRes (3 * q) m e)) (c (childRes (3 * q) m e + q)))
        (c (childRes (3 * q) m e + 2 * q)) ≤ ∑ m' ∈ Finset.range (3 * q), fert c m' :=
      ((min_le_left _ _).trans (min_le_left _ _)).trans hfs
    exact mul_le_mul hwB hmin hmn0 (hw0.trans hwB)
  · have hB : 0 ≤ ceilB e := by
      unfold ceilB
      split_ifs
      · exact le_rfl
      · exact zero_le_one
      · exact mul_nonneg ceilK_pos.le (pow_nonneg (inv_nonneg.mpr ceilA_pos.le) _)
    exact mul_nonneg hB (Finset.sum_nonneg fun m' hm' =>
      fert_nonneg hpos (Finset.mem_range.mp hm'))

/-- (The ceiling) For `theta ≥ 3/4` and every modulus `3^d`, `d ≥ 2`, no positive
vector is a subsolution of the kernel, even with all inverse exponents and
`t(1) = 0`. -/
theorem ceiling_claim : ∀ d : ℕ, 2 ≤ d → ∀ θ : ℝ, 3 / 4 ≤ θ → ∀ t1 : ℝ, 0 ≤ t1 → t1 ≤ 1 / 32 →
    ¬ ∃ c : ℕ → ℝ, (∀ m : ℕ, m < 3 ^ d → ¬ 3 ∣ m → 0 < c m) ∧
      ∀ m : ℕ, m < 3 ^ d → ¬ 3 ∣ m → c m ≤ kernel d θ t1 c m := by
  intro d hd θ hθ t1 ht0 _ ⟨c, hpos, hsub⟩
  obtain ⟨k, rfl⟩ : ∃ k, d = k + 1 := ⟨d - 1, by omega⟩
  have hk : 1 ≤ k := by omega
  obtain ⟨q, hq⟩ : ∃ q, q = 3 ^ k := ⟨_, rfl⟩
  have hq0 : 0 < q := by rw [hq]; positivity
  have hq3 : 3 ∣ q := by rw [hq]; exact dvd_pow_self 3 (by omega)
  have hq9 : 3 ≤ q := Nat.le_of_dvd hq0 hq3
  have hQ : 3 ^ (k + 1) = 3 * q := by rw [hq, pow_succ']
  rw [hQ] at hpos hsub
  have hker : ∀ m, kernel (k + 1) θ t1 c m = ∑' e : ℕ, gterm q θ t1 c e m := fun m => by
    rw [kernel_eq (by omega), Nat.add_sub_cancel, ← hq]
  set S := ∑ m ∈ Finset.range (3 * q), fert c m with hS
  have hSpos : 0 < S := by
    have h1 := Finset.single_le_sum (f := fert c) (s := Finset.range (3 * q))
      (fun m' hm' => fert_nonneg hpos (Finset.mem_range.mp hm'))
      (Finset.mem_range.mpr (show 1 < 3 * q by omega))
    have h2 : 0 < fert c 1 := by
      simp only [fert, show ¬ ((1 : ℕ) % 3 = 0) by norm_num, ↓reduceIte]
      exact hpos 1 (by omega) (by norm_num)
    linarith
  have hsum : ∀ m, Summable (fun e : ℕ => gterm q θ t1 c e m) := fun m =>
    Summable.of_nonneg_of_le (fun e => gterm_nonneg hq0 hq3 hpos e m)
      (fun e => gterm_le hq0 hq3 hθ ht0 hpos e m) (ceilB_hasSum.summable.mul_right S)
  have hlow : ∀ m ∈ Finset.range (3 * q), fert c m ≤ ∑' e : ℕ, gterm q θ t1 c e m := by
    intro m hm
    have hm' := Finset.mem_range.mp hm
    unfold fert
    split_ifs with h
    · exact tsum_nonneg fun e => gterm_nonneg hq0 hq3 hpos e m
    · have := hsub m hm' (fun h' => h (Nat.mod_eq_zero_of_dvd h'))
      rwa [hker] at this
  have hHS : HasSum (fun e : ℕ => ceilB e / 3 * S)
      ((ceilK * (ceilA⁻¹) ^ 2 / (1 - ceilA⁻¹) + 1) / 3 * S) :=
    (ceilB_hasSum.div_const 3).mul_right S
  refine lt_irrefl S ?_
  calc S ≤ ∑ m ∈ Finset.range (3 * q), ∑' e : ℕ, gterm q θ t1 c e m :=
        Finset.sum_le_sum hlow
    _ = ∑' e : ℕ, ∑ m ∈ Finset.range (3 * q), gterm q θ t1 c e m :=
        (Summable.tsum_finsetSum fun m _ => hsum m).symm
    _ ≤ ∑' e : ℕ, ceilB e / 3 * S :=
        Summable.tsum_le_tsum (fun e => slice_le hq hk hθ ht0 hpos e)
          (summable_sum fun m _ => hsum m) hHS.summable
    _ = (ceilK * (ceilA⁻¹) ^ 2 / (1 - ceilA⁻¹) + 1) / 3 * S := hHS.tsum_eq
    _ < S := by
        have := ceilB_total_lt
        nlinarith

/-! ## The theorem -/

/-- The short boxed predecessor floor of exponent `21/32` with its ordinary-time
refinement, and the three-quarter ceiling of the minimum-of-lifts kernel. -/
theorem claim : statement := by
  refine ⟨fun b hb hb3 X hX => ⟨?_, ?_⟩, ceiling_claim⟩
  · have h := fast_floor hb hb3 hX
    have hmono : ((fastSet b X).ncard : ℝ) ≤ (floorSet b X).ncard := by
      exact_mod_cast Set.ncard_le_ncard (fastSet_subset b X) (floorSet_finite b X)
    exact h.trans hmono
  · have h := fast_floor hb hb3 hX
    have hb1 : 1 ≤ b := by omega
    have hbR : (0 : ℝ) < b := by exact_mod_cast hb1
    have hX0 : 0 < X := by linarith
    have hpow : 0 ≤ (X / b) ^ ((21 : ℝ) / 32) := Real.rpow_nonneg (div_nonneg hX0.le hbR.le) _
    calc (1 / 2 ^ 47 : ℝ) * (X / b) ^ ((21 : ℝ) / 32)
        ≤ (1 / 2 ^ 46 : ℝ) * (X / b) ^ ((21 : ℝ) / 32) :=
          mul_le_mul_of_nonneg_right (by norm_num) hpow
      _ ≤ _ := h

end Collatz.L5432
