#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

using U = unsigned __int128;
static constexpr uint64_t SCALE = uint64_t(1) << 48;
#ifdef NDEBUG
#error "The certificate requires assertions; compile without -DNDEBUG."
#endif

std::string dec(U x) {
  if (!x) return "0";
  std::string s;
  while (x) { s.push_back('0' + unsigned(x % 10)); x /= 10; }
  return std::string(s.rbegin(), s.rend());
}

// floor(2^48 G(n/d)), for the proved analytic CDF subsolution G.
// Here n<2^62 and d<2^37, so every product is below 2^118.
uint64_t cdf(U n, U d) {
  if (!n) return 0;
  assert(n < (U(1)<<62) && d < (U(1)<<37));
  if (n <= d) return U(SCALE)*6*n/(25*d);
  return U(SCALE)*(150*n-36*d)/(150*n+325*d);
}

constexpr unsigned depth=22, max_total=60;
constexpr uint64_t residue=27758094806ULL, cutoff_n=3, cutoff_d=4;
std::vector<uint64_t> p3;
std::vector<std::vector<uint64_t>> inv2;
U total=0, raw_mass=0;
uint64_t positive=0, visited=0;

void walk(unsigned q, unsigned a, uint64_t b) {
  ++visited;
  if (q && (U(b)*inv2[q][a])%p3[q] != residue%p3[q]) return;
  U upper=U(cutoff_n)*(U(1)<<a), lower=U(cutoff_d)*b;
  if (upper <= lower) return;
  if (q == depth) {
    auto f = cdf(upper-lower, U(cutoff_d)*p3[depth]);
    if (f) {
      U term=U(p3[depth])*f*(U(1)<<(max_total-a));
      assert(total <= ~U(0)-term);
      total += term;
      raw_mass += U(p3[depth])*(U(1)<<(max_total-a));
      ++positive;
    }
    return;
  }
  for (unsigned e=1; e<=max_total-a-(depth-q-1); ++e) {
    U next=(U(b)<<e)+p3[q];
    assert(next < (U(1)<<63));
    walk(q+1,a+e,uint64_t(next));
  }
}

int main() {
  p3.resize(depth+1); p3[0]=1;
  for (unsigned q=1;q<=depth;++q) p3[q]=3*p3[q-1];
  inv2.resize(depth+1);
  for (unsigned q=0;q<=depth;++q) {
    inv2[q].resize(max_total+1, 1%p3[q]);
    auto half=(p3[q]+1)/2;
    for (unsigned a=1;a<=max_total;++a) inv2[q][a]=U(inv2[q][a-1])*half%p3[q];
  }
  walk(0,0,0);
  U den=U(1)<<(48+max_total);
  assert(dec(total)=="580942593925936926324790140478170");
  assert(positive==887246 && visited==31390892);
  assert(total*50 > den*89);
  assert(raw_mass < 3*(U(1)<<max_total));
  std::cout << "PASS: exact depth-22 joint mass is greater than 89/50.\n";
  std::cout << "max_total=" << max_total
            << " cutoff=" << cutoff_n << "/" << cutoff_d << " residue=" << residue << "\n";
  std::cout << "numerator=" << dec(total) << " denominator=" << dec(den) << "\n";
  std::cout << "raw_numerator=" << dec(raw_mass) << " raw_denominator=" << dec(U(1)<<max_total) << "\n";
  std::cout << "positive=" << positive << " visited=" << visited << "\n";
  std::cout << std::setprecision(18) << "mass=" << (long double)total/(long double)den << "\n";
}
