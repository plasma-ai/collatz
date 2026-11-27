// Exact deterministic selection and full-range residue calibration.
// Build: c++ -O3 -std=c++17 sample.cpp -o sample
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>

using U = unsigned __int128;
constexpr U UMAX = ~U(0);
struct Hash {
  size_t operator()(U x) const {
    uint64_t h = uint64_t(x) ^ (uint64_t(x >> 64) * 0x9e3779b97f4a7c15ULL);
    h ^= h >> 30; h *= 0xbf58476d1ce4e5b9ULL;
    h ^= h >> 27; h *= 0x94d049bb133111ebULL;
    return h ^ (h >> 31);
  }
};
uint64_t mix(uint64_t z) {
  z += 0x9e3779b97f4a7c15ULL;
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}
std::string dec(U x) {
  if (!x) return "0";
  std::string s;
  while (x) { s.push_back('0' + x % 10); x /= 10; }
  std::reverse(s.begin(), s.end()); return s;
}
void require(bool ok, const char* message) {
  if (!ok) throw std::runtime_error(message);
}
U advance(U x, int a, int sign) {
  if (!(x & 1)) return x / 2;
  require(x <= (UMAX-1)/a, "128-bit trajectory overflow");
  return sign == 1 ? (a*x+1)/2 : (a*x-1)/2;
}
int bits(uint64_t n) { return n ? 64 - __builtin_clzll(n) : 0; }

void calibrate(int positive_max, int negative_max, int five_max) {
  uint64_t clocks = 0, fixed = 0, anti = 0, pre_negative_failures = 0;
  for (auto spec : {std::array<int,3>{3,1,positive_max},
                    std::array<int,3>{3,-1,negative_max},
                    std::array<int,3>{5,1,five_max}}) {
    int a=spec[0], sign=spec[1];
    for (uint64_t n=0; n<=uint64_t(spec[2]); ++n) {
      if (!n && sign<0) continue;
      U x=n, M=1;
      std::vector<U> residues, moduli;
      int E=0, N=0, B=bits(n), H=B+2;
      for (int t=0; t<H+32; ++t) {
        int w=int(x&1), p=(N+E)&1;
        // floor(-x/M) is -ceil(x/M), not the truncating C++ quotient.
        U q=sign==1 ? x/M : x/M + (x%M != 0);
        U scale=U(1)<<t;
        U seed_q=sign==1 ? U(n)/scale : U(n)/scale+(U(n)%scale != 0);
        require(q==seed_q, "exact quotient equals unread seed quotient");
        require(w == (p ^ int(q&1)), "exact floor parity identity");
        if (t>=H) {
          if (sign==1) {
            require(x<M && w==p, "positive fixed tail"); ++fixed;
          } else {
            require(x<=M && w==(p^1), "negative anti-fixed tail"); ++anti;
          }
        } else if (sign<0 && w==p) ++pre_negative_failures;
        ++clocks;
        N=(N+E+w)/2;
        E=0;
        for (size_t j=0; j<residues.size(); ++j) {
          U u=residues[j];
          require(!(u&1) || u<=UMAX-moduli[j], "residue addition overflow");
          residues[j]=(u+((u&1) ? moduli[j] : U(0)))/2;
          E+=int(residues[j]&1);
        }
        if (w) {
          require(M<= (UMAX-1)/a, "modulus overflow");
          M*=a; moduli.push_back(M); residues.push_back((M+1)/2);
          E+=int(residues.back()&1);
        }
        x=advance(x,a,sign);
      }
    }
  }
  std::cout << "{\"clocks\":" << clocks << ",\"fixed_checks\":" << fixed
    << ",\"anti_checks\":" << anti << ",\"pre_horizon_negative_fixed\":"
    << pre_negative_failures << "}\n";
}

int main(int argc, char** argv) {
  try {
    if (argc==5 && std::string(argv[1])=="calibrate") {
      calibrate(std::stoi(argv[2]),std::stoi(argv[3]),std::stoi(argv[4])); return 0;
    }
    require(argc==4, "usage: sample QUOTA MAX_CANDIDATES OUTPUT_PREFIX");
    int quota=std::stoi(argv[1]), maximum=std::stoi(argv[2]);
    std::string prefix=argv[3];
    std::ofstream out(prefix+".tsv"), summary(prefix+"_counts.tsv");
    require(bool(out)&&bool(summary), "open outputs");
    out << "class\tband\tcap\tcounter\tseed\tburn\tlength\todd_count\tstart\tend\n";
    summary << "map\tband\tcap\tscreened\tup\tdown\tcensored\ttoo_small\trepeated\tmerged_up\tmerged_down\tkept_up\tkept_down\n";
    // Sets survive between cells; all retained histories within a map are disjoint.
    for (int map=0; map<3; ++map) {
      int a=map==2 ? 5:3, sign=map==1 ? -1:1;
      std::unordered_set<U,Hash> used;
      for (int B : {40,56}) for (int cap : {75,100}) {
        uint64_t counters[10]={};
        int kept_up=0,kept_down=0;
        uint64_t salt=uint64_t(B)*0xd1342543de82ef95ULL
                    ^uint64_t(cap)*0xa24baed4963ee407ULL;
        for (int k=0; k<maximum; ++k) {
          if (kept_up>=quota && (map!=0 || kept_down>=quota)) break;
          ++counters[0];
          uint64_t seed=(uint64_t(1)<<(B-1))
                       |(mix(uint64_t(k)+salt)&((uint64_t(1)<<(B-1))-1));
          U x=seed;
          std::vector<U> trace{x}; trace.reserve(B+cap+3);
          bool repeat=false;
          for (int t=0; t<B+2; ++t) {
            x=advance(x,a,sign);
            if (std::find(trace.begin(),trace.end(),x)!=trace.end()) repeat=true;
            trace.push_back(x);
          }
          if (x<65536) { ++counters[4]; continue; }
          if (repeat) { ++counters[5]; continue; }
          U start=x;
          int direction=0,length=0,odds=0;
          for (int t=0; t<cap; ++t) {
            odds+=int(x&1); x=advance(x,a,sign); ++length;
            if (std::find(trace.begin(),trace.end(),x)!=trace.end()) repeat=true;
            trace.push_back(x);
            // Division avoids overflow in both boundary comparisons.
            if (x/start>=32) { direction=1; break; }
            if (start/x>=32) { direction=-1; break; }
          }
          if (direction==1) ++counters[1];
          else if (direction==-1) ++counters[2];
          else ++counters[3];
          if (repeat) { ++counters[5]; continue; }
          if (!direction || (direction<0 && map!=0)) continue;
          if ((direction>0 && kept_up>=quota)||(direction<0 && kept_down>=quota)) continue;
          bool merged=false;
          for (U value:trace) if (used.count(value)) { merged=true; break; }
          if (merged) { ++counters[direction>0?6:7]; continue; }
          for (U value:trace) used.insert(value);
          int cls=map==0 ? (direction>0?0:1) : (map==1?2:3);
          if (direction>0) ++kept_up; else ++kept_down;
          out << cls << '\t' << B << '\t' << cap << '\t' << k << '\t';
          if (sign<0) out << '-';
          out << seed << '\t' << B+2 << '\t' << length << '\t' << odds
              << '\t' << dec(start) << '\t' << dec(x) << '\n';
        }
        summary << map << '\t' << B << '\t' << cap;
        for (int i=0; i<8; ++i) summary << '\t' << counters[i];
        summary << '\t' << kept_up << '\t' << kept_down << '\n';
        summary.flush(); out.flush();
        std::cerr << "map="<<map<<" B="<<B<<" cap="<<cap<<" screened="
          <<counters[0]<<" kept="<<kept_up<<","<<kept_down<<'\n';
      }
    }
  } catch (const std::exception& e) {
    std::cerr << e.what() << '\n'; return 1;
  }
}
