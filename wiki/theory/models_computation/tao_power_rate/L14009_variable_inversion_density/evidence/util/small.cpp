// Minimum 13-mark header numerators after 0 to 4 marks in the binary cube.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
using Word = uint64_t;

int main() {
    constexpr int period=4782969;
    constexpr Word limit=21558404576ULL;
    for(int k=9;k<=13;k++) {
        vector<vector<Word>> best;
        int m=period;
        for(int j=0;j<=k;j++,m/=3) best.emplace_back(m,limit+1);
        best[k][0]=0;
        for(int b=0;b<35;b++) {
            Word y=Word(1)<<b;
            // j marks remain. A newly marked position reduces j by one.
            for(int j=0;j<k;j++) {
                int i=y%best[j].size();
                for(Word v: best[j+1]) {
                    best[j][i]=min(best[j][i],3*v+y);
                    i+=3;
                    if(i>=int(best[j].size())) i-=best[j].size();
                }
            }
        }
        Word u=0;
        for(int i=0;i<period;i++) if(i%3) u=max(u,best[0][i]);
        printf("%d %llu\n",k,(unsigned long long)u);
        assert(u<=limit);
    }
}
