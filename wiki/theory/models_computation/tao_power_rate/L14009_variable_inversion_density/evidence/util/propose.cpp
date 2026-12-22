// Propose the branch flows for six unit classes. The exact tests in
// rates.py decide whether each proposal proves the recorded rates.
#include <algorithm>
#include <vector>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <numeric>
using namespace std;
using V=array<double,6>;
constexpr int R=16;
struct Solution{
 double H,L;double dual[16];
 int i[16];double v[16];
};
struct LP{
 int n;
 int m;
 vector<double> D; vector<int> idx;int row[R];
 vector<double>a;
 LP(const vector<V>& c0,const V& c,double b,const vector<double>& sval){
  n=c0.size();m=2*n+4;
  D.resize((R+1)*(m+1));idx.resize(m);a.resize(2*n+4);
  iota(idx.begin(),idx.end(),0);iota(row,row+R,m);
  for(int i=0;i<n;i++){
   for(int j=0;j<6;j++){
    ref(j,i)=ref(j+6,i+n)=c0[i][j];
   }
   a[i]=a[i+n]=sval[i];
  }
  // input states 1,4,7,2,5,8; destination index after division by 2
  int z[]={4,3,5,0,2,1};
  for(int r=0;r<2;r++){
   for(int i=0;i<6;i++){
    ref(r*6+z[i],m)=.5*c[i];
    ref(r*6+z[i],2*n+2*(1-r)+i/3)=1;
    if(i==1||i==2)ref(r*6+z[i],2*n+2*r+i-1)=-3*b;
   }
   for(int i=0;i<2;i++){
    ref(12+2*r+i,2*n+2*r+i)=1;
    ref(12+2*r+i,m)=.5*min({c[3*i],c[3*i+1],c[3*i+2]});
   }
  }
 }
 double& ref(int i,int j){return D[i*(m+1)+j];}
 double profit(int j,double wH,double wL){return j>=2*n?0:a[j]*(j<n?wH:wL);}
 Solution solve(double wH,double wL){
   double* tar=&ref(R,0);
   for(int j=0;j<m;j++)tar[j]=-profit(idx[j],wH,wL);tar[m]=0;
   for(int i=0;i<R;i++){
    double k=profit(row[i],wH,wL);if(!k)continue;
    double* x=&ref(i,0);for(int j=0;j<=m;j++)tar[j]+=k*x[j];
   }
   int it=0;
   while(++it<500){
    int q=-1,r=-1;
    for(int j=0;j<m;j++)if(tar[j]<-1e-9&&(q<0||tar[j]<tar[q]))q=j;
    if(q<0)break;
    double lo=1e30;
    for(int i=0;i<R;i++){
     double v=ref(i,q);
     if(v<=1e-9)continue;
     double t=ref(i,m)/v;
     if(t<lo-1e-9||(abs(t-lo)<1e-9&&row[i]<(r<0?1e9:row[r])))r=i,lo=t;
    }
    if(r<0){fprintf(stderr,"unbounded\n");abort();}
    double*x=&ref(r,0),k=1/x[q];x[q]=1;
    for(int j=0;j<=m;j++)x[j]*=k;
    for(int i=0;i<=R;i++)if(i!=r){
     double*y=&ref(i,0),v=y[q];if(abs(v)<1e-13)continue;
     y[q]=0;for(int j=0;j<=m;j++)y[j]-=v*x[j];
    }
    swap(idx[q],row[r]);
   }
   Solution out{};
   for(int i=0;i<R;i++){
    out.i[i]=row[i];out.v[i]=ref(i,m);
    if(row[i]<n)out.H+=a[row[i]]*out.v[i];
    else if(row[i]<2*n)out.L+=a[row[i]]*out.v[i];
   }
   for(int j=0;j<m;j++)if(idx[j]>=m)out.dual[idx[j]-m]=tar[j]; return out;
 }
};

#include <fstream>
struct Search{
 LP lp; vector<Solution> track;
 double b,best;
 Search(const vector<V>&c,const vector<double>&a,int i,double u,double g):lp(c,c[i],u,a),b(1-g),best(2){
  auto z0=lp.solve(1,0),z1=lp.solve(1,1); update(z0,0);update(z1,1); rec(0,z0,1,z1,0);
 }
 double ratio(Solution z,double w){return (z.H+w*z.L)/pow((1+pow(w,1/b))/2,b);}
 void update(Solution z,double w){best=min(best,ratio(z,w));track.push_back(z);}
 void rec(double x,Solution l,double y,Solution r,int h){
  if(h>50||r.L-l.L<1e-9)return;
  double w=(l.H-r.H)/(r.L-l.L);
  if(w<=x+1e-9||w>=y-1e-9)return;
  if(ratio(l,w)>best-1.e-7)return;
  auto z=lp.solve(1,w);
  update(z,w);
  if(ratio(l,w)>best-1.e-7)return;
  rec(x,l,w,z,h+1);rec(w,z,y,r,h+1);
 }
};

using I=long long;
constexpr I B=1000000000000LL;
int main(int argc,char**argv){
 if(argc!=4)return 1;
 double lm=atof(argv[1]),g=atof(argv[2]);
 ifstream f(argv[3]);
 vector<V>c;
 V v;double a;
 while(f>>v[0]>>v[1]>>v[2]>>v[3]>>v[4]>>v[5]>>a){
  for(double&x:v)x=round(x*B/a)/B;
  c.push_back(v);
 }
 int n=c.size(),w=0;
 vector<vector<Solution>> tabs;
 for(int i=0;i<n;i++){
  auto t=Search(c,vector<double>(n,1.),i,exp2(-lm),g).track;
  w=max(w,int(t.size()));
  tabs.push_back(std::move(t));
 }
 printf("%d %d %lld\n",n,w-1,(I)floor(exp2(-lm)*B));
 for(auto v:c){for(double x:v)printf("%lld ",llround(x*B));puts("");}
 for(auto&row:tabs){
  for(auto&z:row){
   for(int k=0;k<16;k++)if(z.i[k]<2*n+4&&z.v[k]>1e-10){
    double y=min(z.v[k],10.);
    printf("%d %lld ",z.i[k],llround(y*B*(z.i[k]>=2*n?1.-1.e-7:1.-2.e-6)));
   }
   puts("");
  }
  for(int j=row.size();j<w;j++)puts("");
 }
}
