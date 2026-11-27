#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <numeric>
#include <unordered_map>
#include <unordered_set>
#include <vector>

// Exact finite seed search. Overflow or a path cap is reported unresolved.
// A bounded seen array avoids retaining an unbounded orbit union.
int main(int argc, char** argv) {
  if (argc != 4) return 2;
  unsigned h = std::stoul(argv[1]);
  uint64_t bound = std::stoull(argv[2]);
  unsigned p = std::stoul(argv[3]);
  uint64_t f = (uint64_t(1) << h) + 1;
  std::vector<uint8_t> seen(bound / 2 + 1);
  std::unordered_set<uint64_t> outside;
  uint64_t unresolved = 0, cycles = 0, above = 0, bad = 0;
  for (uint64_t start = 1; start <= bound; start += 2) {
    if (seen[start / 2]) continue;
    std::vector<uint64_t> path;
    std::unordered_map<uint64_t, size_t> at;
    uint64_t x = start;
    bool complete = true;
    while (!(x <= bound ? seen[x / 2] : outside.count(x))) {
      auto old = at.find(x);
      if (old != at.end()) {
        std::vector<uint64_t> cyc(path.begin() + old->second, path.end());
        std::rotate(cyc.begin(), std::min_element(cyc.begin(), cyc.end()), cyc.end());
        ++cycles;
        uint64_t delta = f / std::gcd(f, cyc[0]);
        if (cyc[0] > f && delta > 1) {
          ++above;
          unsigned maxa = 0;
          for (auto y : cyc) maxa = std::max(maxa, unsigned(__builtin_ctzll(p*y+f)));
          bad += maxa > h;
          std::cout << "cycle H=" << h << " p=" << p << " delta=" << delta
                    << " max=" << maxa << " values=";
          for (auto y : cyc) std::cout << y << ',';
          std::cout << '\n' << std::flush;
        }
        break;
      }
      if (path.size() >= 1000000 || x > (std::numeric_limits<uint64_t>::max()-f)/p) {
        complete = false;
        ++unresolved;
        std::cout << "unresolved H=" << h << " start=" << start << '\n' << std::flush;
        break;
      }
      at[x] = path.size();
      path.push_back(x);
      uint64_t num = p*x+f;
      x = num >> __builtin_ctzll(num);
    }
    if (complete) {
      for (auto y : path) {
        if (y <= bound) seen[y / 2] = 1;
        else if (outside.size() < 1000000) outside.insert(y);
      }
    }
  }
  std::cout << "summary H=" << h << " p=" << p << " seed_bound=" << bound
            << " cycles=" << cycles << " above=" << above << " bad=" << bad
            << " unresolved=" << unresolved << '\n';
  return (unresolved || bad) ? 1 : 0;
}
