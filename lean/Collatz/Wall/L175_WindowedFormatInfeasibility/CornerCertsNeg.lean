/-
Collatz/Wall/L175_WindowedFormatInfeasibility/CornerCertsNeg.lean --
the 13 frozen worst-corner certificate vectors and kernel-checked
corner certificates of claim L175's interval leg, gauge -1. The 13
subintervals chain exactly from the pin 100663/10^5 to 21/20. The
corner-1 vector is the W3 point certificate vector
(`vW3neg` in `Certificates.lean`, the same data,
deduplicated there). Claim-specific data in `namespace Collatz.L175`.
-/
import Collatz.Wall.L175_WindowedFormatInfeasibility.Corners
import Collatz.Wall.L175_WindowedFormatInfeasibility.Certificates

namespace Collatz.L175
/-! ## The frozen worst-corner certificate vectors, gauge -1 -/
/-- Worst-corner certificate vector for subinterval 2,
gauge -1 (exact mod-27 mirror). -/
def wC2m : ℕ → ℕ := fun a => [0, 7711080, 1877965, 0, 2868382, 6547122, 0, 7548892, 4381135, 0, 10000001, 2118529, 0, 3335068, 5048538, 0, 6691695, 4942352, 0, 5060725, 2183510, 0, 3235818, 3313318, 0, 7780435, 5093946].getD a 0
/-- Worst-corner certificate vector for subinterval 3,
gauge -1 (exact mod-27 mirror). -/
def wC3m : ℕ → ℕ := fun a => [0, 7707188, 1865878, 0, 2853571, 6538747, 0, 7537000, 4364094, 0, 10000001, 2107085, 0, 3321131, 5039535, 0, 6674206, 4928253, 0, 5046185, 2171604, 0, 3222460, 3299573, 0, 7767781, 5079155].getD a 0
/-- Worst-corner certificate vector for subinterval 4,
gauge -1 (exact mod-27 mirror). -/
def wC4m : ℕ → ℕ := fun a => [0, 7699500, 1841920, 0, 2824151, 6522030, 0, 7513268, 4330172, 0, 10000001, 2084381, 0, 3293423, 5021637, 0, 6639302, 4900176, 0, 5017219, 2147981, 0, 3195909, 3272245, 0, 7742514, 5049691].getD a 0
/-- Worst-corner certificate vector for subinterval 5,
gauge -1 (exact mod-27 mirror). -/
def wC5m : ℕ → ℕ := fun a => [0, 7684513, 1794859, 0, 2766119, 6488724, 0, 7466020, 4262964, 0, 10000001, 2039703, 0, 3238667, 4986268, 0, 6569804, 4844494, 0, 4959739, 2101482, 0, 3143458, 3218238, 0, 7692151, 4991224].getD a 0
/-- Worst-corner certificate vector for subinterval 6,
gauge -1 (exact mod-27 mirror). -/
def wC6m : ℕ → ℕ := fun a => [0, 7656054, 1704078, 0, 2653243, 6422624, 0, 7372391, 4131090, 0, 10000001, 1953196, 0, 3131762, 4917195, 0, 6432091, 4735009, 0, 4846582, 2011413, 0, 3041118, 3112777, 0, 7592133, 4876141].getD a 0
/-- Worst-corner certificate vector for subinterval 7,
gauge -1 (exact mod-27 mirror). -/
def wC7m : ℕ → ℕ := fun a => [0, 7604923, 1535284, 0, 2439883, 6292447, 0, 7188624, 3877480, 0, 10000001, 1791036, 0, 2928098, 4785357, 0, 6162118, 4523403, 0, 4627434, 1842490, 0, 2846327, 2911788, 0, 7395142, 4653353].getD a 0
/-- Worst-corner certificate vector for subinterval 8,
gauge -1 (exact mod-27 mirror). -/
def wC8m : ℕ → ℕ := fun a => [0, 7523645, 1244069, 0, 2059719, 6039994, 0, 6835162, 3410134, 0, 10000001, 1506116, 0, 2559046, 4544277, 0, 5645923, 4128434, 0, 4217262, 1545662, 0, 2493572, 2547224, 0, 7014635, 4236835].getD a 0
/-- Worst-corner certificate vector for subinterval 9,
gauge -1 (exact mod-27 mirror). -/
def wC9m : ℕ → ℕ := fun a => [0, 7429471, 812939, 0, 1460751, 5565214, 0, 6183905, 2624787, 0, 10000001, 1065881, 0, 1955259, 4134659, 0, 4716418, 3441476, 0, 3502790, 1088144, 0, 1915255, 1949377, 0, 6313069, 3513358].getD a 0
/-- Worst-corner certificate vector for subinterval 10,
gauge -1 (exact mod-27 mirror). -/
def wC10m : ℕ → ℕ := fun a => [0, 7420889, 344002, 0, 728019, 4725176, 0, 5086577, 1540723, 0, 10000001, 536636, 0, 1149027, 3506500, 0, 3260667, 2403497, 0, 2429019, 542936, 0, 1135695, 1147754, 0, 5146287, 2431711].getD a 0
/-- Worst-corner certificate vector for subinterval 11,
gauge -1 (exact mod-27 mirror). -/
def wC11m : ℕ → ℕ := fun a => [0, 7721275, 61545, 0, 180600, 3407779, 0, 3520762, 529963, 0, 10000001, 139332, 0, 410087, 2631240, 0, 1555156, 1199798, 0, 1203247, 139749, 0, 408865, 410040, 0, 3531283, 1203384].getD a 0
/-- Worst-corner certificate vector for subinterval 12,
gauge -1 (exact mod-27 mirror). -/
def wC12m : ℕ → ℕ := fun a => [0, 8537625, 2078, 0, 11700, 1775414, 0, 1784830, 65897, 0, 10000001, 9989, 0, 56268, 1515782, 0, 371163, 316882, 0, 316927, 9990, 0, 56260, 56268, 0, 1785089, 316928].getD a 0
/-- Worst-corner certificate vector for subinterval 13,
gauge -1 (exact mod-27 mirror). -/
def wC13m : ℕ → ℕ := fun a => [0, 9538448, 3, 0, 59, 485079, 0, 485134, 1197, 0, 10000001, 56, 0, 1142, 462690, 0, 24672, 23533, 0, 23533, 56, 0, 1142, 1142, 0, 485134, 23533].getD a 0
/-! ## The 13 corner certificates, gauge -1 (kernel-checked) -/
/-- Corner certificate 1 of 13, gauge -1 (mirror data). -/
theorem cornerCert1_neg :
    CornerCertM37 100663 100000 10066400663 10000000000 (-1) vW3neg selNeg := by
  decide +kernel
/-- Corner certificate 2 of 13, gauge -1 (mirror data). -/
theorem cornerCert2_neg :
    CornerCertM37 10066400663 10000000000 503330099550663 500000000000000 (-1) wC2m selNeg := by
  decide +kernel
/-- Corner certificate 3 of 13, gauge -1 (mirror data). -/
theorem cornerCert3_neg :
    CornerCertM37 503330099550663 500000000000000 12583755818866125663 12500000000000000000 (-1) wC3m selNeg := by
  decide +kernel
/-- Corner certificate 4 of 13, gauge -1 (mirror data). -/
theorem cornerCert4_neg :
    CornerCertM37 12583755818866125663 12500000000000000000 157309531491645436913163 156250000000000000000000 (-1) wC4m selNeg := by
  decide +kernel
/-- Corner certificate 5 of 13, gauge -1 (mirror data). -/
theorem cornerCert5_neg :
    CornerCertM37 157309531491645436913163 156250000000000000000000 983341881354275626144181913 976562500000000000000000000 (-1) wC5m selNeg := by
  decide +kernel
/-- Corner certificate 6 of 13, gauge -1 (mirror data). -/
theorem cornerCert6_neg :
    CornerCertM37 983341881354275626144181913 976562500000000000000000000 1536963360556732803663356330019 1525878906250000000000000000000 (-1) wC6m selNeg := by
  decide +kernel
/-- Corner certificate 7 of 13, gauge -1 (mirror data). -/
theorem cornerCert7_neg :
    CornerCertM37 1536963360556732803663356330019 1525878906250000000000000000000 4806084428460903477055315243969413 4768371582031250000000000000000000 (-1) wC7m selNeg := by
  decide +kernel
/-- Corner certificate 8 of 13, gauge -1 (mirror data). -/
theorem cornerCert8_neg :
    CornerCertM37 4806084428460903477055315243969413 4768371582031250000000000000000000 15038238176654166979706081398380293277 14901161193847656250000000000000000000 (-1) wC8m selNeg := by
  decide +kernel
/-- Corner certificate 9 of 13, gauge -1 (mirror data). -/
theorem cornerCert9_neg :
    CornerCertM37 15038238176654166979706081398380293277 14901161193847656250000000000000000000 47114800207457505147419153021125458836841 46566128730773925781250000000000000000000 (-1) wC9m selNeg := by
  decide +kernel
/-- Corner certificate 10 of 13, gauge -1 (mirror data). -/
theorem cornerCert10_neg :
    CornerCertM37 47114800207457505147419153021125458836841 46566128730773925781250000000000000000000 147987587451624023668043559639355066206517581 145519152283668518066406250000000000000000000 (-1) wC10m selNeg := by
  decide +kernel
/-- Corner certificate 11 of 13, gauge -1 (mirror data). -/
theorem cornerCert11_neg :
    CornerCertM37 147987587451624023668043559639355066206517581 145519152283668518066406250000000000000000000 467196813584777042720013517781443944013976003217 454747350886464118957519531250000000000000000000 (-1) wC11m selNeg := by
  decide +kernel
/-- Corner certificate 12 of 13, gauge -1 (mirror data). -/
theorem cornerCert12_neg :
    CornerCertM37 467196813584777042720013517781443944013976003217 454747350886464118957519531250000000000000000000 1489890638521853989234123108205024737460569474259013 1421085471520200371742248535156250000000000000000000 (-1) wC12m selNeg := by
  decide +kernel
/-- Corner certificate 13 of 13, gauge -1 (mirror data). -/
theorem cornerCert13_neg :
    CornerCertM37 1489890638521853989234123108205024737460569474259013 1421085471520200371742248535156250000000000000000000 21 20 (-1) wC13m selNeg := by
  decide +kernel

end Collatz.L175
