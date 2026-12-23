// Integer verifier for the two reverse factors and the shared forward factor.
// Run through survivors.py, which checks constants and the error budget.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using Int = int64_t;
using Wide = __int128;
constexpr int T = 1024, D = 54, array_size = T + D + 1;
constexpr Int U = Int(1) << 56, p = 45463280049301993, q = U - p;
constexpr Int tau = 452751216129820177;
void require(bool ok, const char *message) {
  if (!ok) {
    std::fprintf(stderr, "%s\n", message);
    std::exit(EXIT_FAILURE);
  }
}

// A component stores the actual value times U. Use Wide before multiplying.
struct Complex {
  Int a, b;
};
constexpr Complex one{U, 0};

// Compute the phase at a fraction of a turn scaled by U.
Complex phase(Int t) {
  if (!t)
    return one;
  require(t > 0 && t < U, "Phase outside a turn");
  if (t > U / 2)
    t -= U;
  Int x = Wide(t) * tau / U, u = U, v = 0;
  Complex z = one;
  for (int k = 1; k <= 32; ++k) {
    Int w = -Wide(v) * x / U / k;
    v = Wide(u) * x / U / k;
    u = w;
    z.a += u;
    z.b += v;
    if (!u && !v)
      break;
  }
  return z;
}

// Bit zero contributes q*A. Bit one contributes p*B*e.
Complex combine(Complex A, Complex B, Complex e) {
  Int r = (Wide(B.a) * e.a - Wide(B.b) * e.b) >> 56;
  Int i = (Wide(B.a) * e.b + Wide(B.b) * e.a) >> 56;
  return {Int((Wide(q) * A.a + Wide(p) * r) >> 56),
          Int((Wide(q) * A.b + Wide(p) * i) >> 56)};
}
// Integer square root. The score rounds the main modulus down and each
// penalty modulus up.
Int floor_norm(Complex A) {
  Wide n = Wide(A.a) * A.a + Wide(A.b) * A.b;
  Int r = 0;
  for (Int s = Int(1) << 61; s; s >>= 1)
    if (Wide(r + s) * (r + s) <= n)
      r += s;
  require(Wide(r) * r <= n && Wide(r + 1) * (r + 1) > n,
          "Square root out of range");
  return r;
}

int whole[T + 2];
Int part[T + 2], frac[T + 2]; // floor, fractional part, and 3^floor / 2^l
Complex reverse_phase[T + 1][array_size];
std::vector<Int> cuts{0, U};

void prepare() {
  frac[0] = U;
  for (int l = 1; l <= T + 1; ++l) {
    Wide z = Wide(p) * l;
    whole[l] = z / U;
    part[l] = z % U;
    cuts.push_back(part[l]);
    frac[l] = frac[l - 1] * (whole[l] == whole[l - 1] ? 1 : 3) / 2;
  }
  std::sort(cuts.begin(), cuts.end());
  for (int j = 1; j < int(cuts.size()); ++j)
    require(cuts[j] - cuts[j - 1] > 2 * (T + 1), "Partition order uncertified");
  // For each nonnegative m lift 5 / 3^(m+1) one bit at a time.
  Wide den = 1;
  for (int m = 0; m <= D; ++m) {
    den *= 3;
    Wide rem = 5;
    Int t = 0;
    for (int l = 1; l <= T + 1; ++l) {
      bool bit = rem % 2 != 0;
      rem = (rem - (bit ? den : 0)) / 2;
      t = (t + (bit ? U : 0)) / 2;
      reverse_phase[l - 1][T + m] = phase(t);
    }
  }
  // For m < 0, no modular inversion is needed. The first possible
  // turn is (5/27) * 3^floor(p*l) / 2^l, then divide by three.
  for (int l = 2; l <= T + 1; ++l) {
    Int t = 5 * frac[l] / 27;
    for (int m = 2 - whole[l]; m < 0; ++m) {
      reverse_phase[l - 1][T + m] = phase(t);
      t /= 3;
    }
  }
}

// Lower bound in millionths, before error allowances for rounding.
Int score(const Complex *A, int low, int high, Wide base, bool reverse) {
  Wide a = 0, b = 0, cost = 0;
  for (int h = low; h <= high; ++h) {
    Wide z = Wide(h) * U + base;
    a += z * A[h].a;
    b += z * A[h].b;
    cost +=
        Wide(floor_norm(A[h]) + 1) * (reverse && h >= 0 ? 2 * (T + D + 1) : 11);
  }
  const Wide limit = 10 * Wide(U) * U;
  require(-limit < a && a < limit && -limit < b && b < limit,
          "Weighted sum out of range");
  Complex z{Int(a >> 56), Int(b >> 56)};
  return ((floor_norm(z) - cost) * 1000000) >> 56;
}

// theta is the left endpoint. The comparison at equality takes the
// interior value just to its right. The lower index never increases.
Int reverse_score(Int theta, int r) {
  Complex data[array_size + 1] = {};
  Complex *A = data + T;
  int first = 2 - r - whole[1] + (theta >= part[1]);
  Int x = U;
  for (int m = first; m <= D; ++m) {
    A[m] = {x, 0};
    x = Wide(x) * q / p;
  }
  int low = first;
  for (int t = 1; t <= T; ++t) {
    low = 2 - r - whole[t + 1] + (theta >= part[t + 1]);
    for (int m = low; m <= D; ++m)
      A[m] = combine(A[m], A[m + 1], reverse_phase[t][T + m]);
  }
  return score(A, low, D,
               (r - 2) * U + part[T + 1] - theta + Wide(whole[T + 1]) * U,
               true);
}

// The forward grid point is beta = (2k+1)/(2N). Before each update,
// previous holds the old n-1 amplitude rotated by its one-bit phase.
Int forward_score(int k, int N) {
  Complex A[T + 1] = {one};
  int low = 0;
  for (int l = 0; l < T; ++l) {
    Int t = l ? Wide(U) * U / (3 * frac[l]) : U;
    t = Wide(t) * (2 * k + 1) / (2 * N);
    int next = whole[l + 1] + 1;
    Complex previous = {};
    for (int n = low; n <= l; ++n) {
      Complex at = A[n];
      A[n] = n >= next ? combine(at, previous, one) : Complex{};
      Complex e = phase(t);
      Int a = (Wide(at.a) * e.a - Wide(at.b) * e.b) >> 56;
      Int b = (Wide(at.a) * e.b + Wide(at.b) * e.a) >> 56;
      previous = {a, b};
      t /= 3;
    }
    A[l + 1] = combine({}, previous, one);
    low = next;
  }
  return score(A, low, T, -Wide(whole[T]) * U - part[T], false);
}

int main() {
  printf("U %lld p %lld tau %lld T %d D %d\n", (long long)U, (long long)p,
         (long long)tau, T, D);
  prepare();
  for (int r = -1; r <= 0; ++r) {
    Int worst = 1000000000;
    for (int j = 0; j < int(cuts.size()) - 1; ++j)
      worst = std::min(worst, reverse_score(cuts[j], r));
    printf("E(%d) in %d intervals, minimum %lld\n", r, int(cuts.size()) - 1,
           (long long)worst);
    require(worst > 100, "Insufficient reverse margin");
  }
  Int worst = 1000000000;
  for (int k = 0; k < 500; ++k)
    worst = std::min(worst, forward_score(k, 2700));
  printf("S in 500 intervals, minimum %lld\n", (long long)worst);
  require(worst > 6800, "Insufficient forward margin");
}
