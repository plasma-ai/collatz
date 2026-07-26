/-
Collatz/Wall/L175_WindowedFormatInfeasibility/CornerCertsPos.lean --
the 13 frozen worst-corner certificate vectors and kernel-checked
corner certificates of claim L175's interval leg, gauge +1. The 13
subintervals chain exactly from the pin 100663/10^5 to 21/20. The
corner-1 vector is the W3 point certificate vector
(`vW3pos` in `Certificates.lean`, the same data,
deduplicated there). Claim-specific data in `namespace Collatz.L175`.
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Corners
import Collatz.Wall.L175_WindowedFormatInfeasibility.Certificates

namespace Collatz.L175
/-! ## The frozen worst-corner certificate vectors, gauge +1 -/
/-- Worst-corner certificate vector for subinterval 2 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC2 : ℕ → ℕ := fun a => [0, 5093946, 7780435, 0, 3313318, 3235818, 0, 2183510, 5060725, 0, 4942352, 6691695, 0, 5048538, 3335068, 0, 2118529, 10000001, 0, 4381135, 7548892, 0, 6547122, 2868382, 0, 1877965, 7711080].getD a 0
/-- Worst-corner certificate vector for subinterval 3 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC3 : ℕ → ℕ := fun a => [0, 5079155, 7767781, 0, 3299573, 3222460, 0, 2171604, 5046185, 0, 4928253, 6674206, 0, 5039535, 3321131, 0, 2107085, 10000001, 0, 4364094, 7537000, 0, 6538747, 2853571, 0, 1865878, 7707188].getD a 0
/-- Worst-corner certificate vector for subinterval 4 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC4 : ℕ → ℕ := fun a => [0, 5049691, 7742514, 0, 3272245, 3195909, 0, 2147981, 5017219, 0, 4900176, 6639302, 0, 5021637, 3293423, 0, 2084381, 10000001, 0, 4330172, 7513268, 0, 6522030, 2824151, 0, 1841920, 7699500].getD a 0
/-- Worst-corner certificate vector for subinterval 5 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC5 : ℕ → ℕ := fun a => [0, 4991224, 7692151, 0, 3218238, 3143458, 0, 2101482, 4959739, 0, 4844494, 6569804, 0, 4986268, 3238667, 0, 2039703, 10000001, 0, 4262964, 7466020, 0, 6488724, 2766119, 0, 1794859, 7684513].getD a 0
/-- Worst-corner certificate vector for subinterval 6 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC6 : ℕ → ℕ := fun a => [0, 4876141, 7592133, 0, 3112777, 3041118, 0, 2011413, 4846582, 0, 4735009, 6432091, 0, 4917195, 3131762, 0, 1953196, 10000001, 0, 4131090, 7372391, 0, 6422624, 2653243, 0, 1704078, 7656054].getD a 0
/-- Worst-corner certificate vector for subinterval 7 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC7 : ℕ → ℕ := fun a => [0, 4653353, 7395142, 0, 2911788, 2846327, 0, 1842490, 4627434, 0, 4523403, 6162118, 0, 4785357, 2928098, 0, 1791036, 10000001, 0, 3877480, 7188624, 0, 6292447, 2439883, 0, 1535284, 7604923].getD a 0
/-- Worst-corner certificate vector for subinterval 8 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC8 : ℕ → ℕ := fun a => [0, 4236835, 7014635, 0, 2547224, 2493572, 0, 1545662, 4217262, 0, 4128434, 5645923, 0, 4544277, 2559046, 0, 1506116, 10000001, 0, 3410134, 6835162, 0, 6039994, 2059719, 0, 1244069, 7523645].getD a 0
/-- Worst-corner certificate vector for subinterval 9 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC9 : ℕ → ℕ := fun a => [0, 3513358, 6313069, 0, 1949377, 1915255, 0, 1088144, 3502790, 0, 3441476, 4716418, 0, 4134659, 1955259, 0, 1065881, 10000001, 0, 2624787, 6183905, 0, 5565214, 1460751, 0, 812939, 7429471].getD a 0
/-- Worst-corner certificate vector for subinterval 10 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC10 : ℕ → ℕ := fun a => [0, 2431711, 5146287, 0, 1147754, 1135695, 0, 542936, 2429019, 0, 2403497, 3260667, 0, 3506500, 1149027, 0, 536636, 10000001, 0, 1540723, 5086577, 0, 4725176, 728019, 0, 344002, 7420889].getD a 0
/-- Worst-corner certificate vector for subinterval 11 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC11 : ℕ → ℕ := fun a => [0, 1203384, 3531283, 0, 410040, 408865, 0, 139749, 1203247, 0, 1199798, 1555156, 0, 2631240, 410087, 0, 139332, 10000001, 0, 529963, 3520762, 0, 3407779, 180600, 0, 61545, 7721275].getD a 0
/-- Worst-corner certificate vector for subinterval 12 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC12 : ℕ → ℕ := fun a => [0, 316928, 1785089, 0, 56268, 56260, 0, 9990, 316927, 0, 316882, 371163, 0, 1515782, 56268, 0, 9989, 10000001, 0, 65897, 1784830, 0, 1775414, 11700, 0, 2078, 8537625].getD a 0
/-- Worst-corner certificate vector for subinterval 13 of 13,
gauge +1 (frozen data, kernel-checked below). -/
def wC13 : ℕ → ℕ := fun a => [0, 23533, 485134, 0, 1142, 1142, 0, 56, 23533, 0, 23533, 24672, 0, 462690, 1142, 0, 56, 10000001, 0, 1197, 485134, 0, 485079, 59, 0, 3, 9538448].getD a 0
/-! ## The 13 corner certificates, gauge +1 (kernel-checked) -/
/-- Corner certificate 1 of 13, gauge +1, kernel-checked
(lower endpoint = the successor pin `100663/10^5`). -/
theorem cornerCert1_pos :
    CornerCertM37 100663 100000 10066400663 10000000000 1 vW3pos selPos := by
  decide +kernel
/-- Corner certificate 2 of 13, gauge +1, kernel-checked
(subinterval 2 of the exact chain from the pin to `21/20`). -/
theorem cornerCert2_pos :
    CornerCertM37 10066400663 10000000000 503330099550663 500000000000000 1 wC2 selPos := by
  decide +kernel
/-- Corner certificate 3 of 13, gauge +1, kernel-checked
(subinterval 3 of the exact chain from the pin to `21/20`). -/
theorem cornerCert3_pos :
    CornerCertM37 503330099550663 500000000000000 12583755818866125663 12500000000000000000 1 wC3 selPos := by
  decide +kernel
/-- Corner certificate 4 of 13, gauge +1, kernel-checked
(subinterval 4 of the exact chain from the pin to `21/20`). -/
theorem cornerCert4_pos :
    CornerCertM37 12583755818866125663 12500000000000000000 157309531491645436913163 156250000000000000000000 1 wC4 selPos := by
  decide +kernel
/-- Corner certificate 5 of 13, gauge +1, kernel-checked
(subinterval 5 of the exact chain from the pin to `21/20`). -/
theorem cornerCert5_pos :
    CornerCertM37 157309531491645436913163 156250000000000000000000 983341881354275626144181913 976562500000000000000000000 1 wC5 selPos := by
  decide +kernel
/-- Corner certificate 6 of 13, gauge +1, kernel-checked
(subinterval 6 of the exact chain from the pin to `21/20`). -/
theorem cornerCert6_pos :
    CornerCertM37 983341881354275626144181913 976562500000000000000000000 1536963360556732803663356330019 1525878906250000000000000000000 1 wC6 selPos := by
  decide +kernel
/-- Corner certificate 7 of 13, gauge +1, kernel-checked
(subinterval 7 of the exact chain from the pin to `21/20`). -/
theorem cornerCert7_pos :
    CornerCertM37 1536963360556732803663356330019 1525878906250000000000000000000 4806084428460903477055315243969413 4768371582031250000000000000000000 1 wC7 selPos := by
  decide +kernel
/-- Corner certificate 8 of 13, gauge +1, kernel-checked
(subinterval 8 of the exact chain from the pin to `21/20`). -/
theorem cornerCert8_pos :
    CornerCertM37 4806084428460903477055315243969413 4768371582031250000000000000000000 15038238176654166979706081398380293277 14901161193847656250000000000000000000 1 wC8 selPos := by
  decide +kernel
/-- Corner certificate 9 of 13, gauge +1, kernel-checked
(subinterval 9 of the exact chain from the pin to `21/20`). -/
theorem cornerCert9_pos :
    CornerCertM37 15038238176654166979706081398380293277 14901161193847656250000000000000000000 47114800207457505147419153021125458836841 46566128730773925781250000000000000000000 1 wC9 selPos := by
  decide +kernel
/-- Corner certificate 10 of 13, gauge +1, kernel-checked
(subinterval 10 of the exact chain from the pin to `21/20`). -/
theorem cornerCert10_pos :
    CornerCertM37 47114800207457505147419153021125458836841 46566128730773925781250000000000000000000 147987587451624023668043559639355066206517581 145519152283668518066406250000000000000000000 1 wC10 selPos := by
  decide +kernel
/-- Corner certificate 11 of 13, gauge +1, kernel-checked
(subinterval 11 of the exact chain from the pin to `21/20`). -/
theorem cornerCert11_pos :
    CornerCertM37 147987587451624023668043559639355066206517581 145519152283668518066406250000000000000000000 467196813584777042720013517781443944013976003217 454747350886464118957519531250000000000000000000 1 wC11 selPos := by
  decide +kernel
/-- Corner certificate 12 of 13, gauge +1, kernel-checked
(subinterval 12 of the exact chain from the pin to `21/20`). -/
theorem cornerCert12_pos :
    CornerCertM37 467196813584777042720013517781443944013976003217 454747350886464118957519531250000000000000000000 1489890638521853989234123108205024737460569474259013 1421085471520200371742248535156250000000000000000000 1 wC12 selPos := by
  decide +kernel
/-- Corner certificate 13 of 13, gauge +1, kernel-checked
(upper endpoint = the tail junction `21/20`). -/
theorem cornerCert13_pos :
    CornerCertM37 1489890638521853989234123108205024737460569474259013 1421085471520200371742248535156250000000000000000000 21 20 1 wC13 selPos := by
  decide +kernel

end Collatz.L175
