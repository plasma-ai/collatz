// Deterministic integer verification of L. No optimization routine is called.
using System;
using System.IO;
using System.Linq;
public class LiftCheck {
 static StreamWriter output;
 static StreamWriter gaps;
 static int[] cost=new int[40001];
 static int Gcd(int a,int b) {while(b!=0){int r=a%b;a=b;b=r;}return a;}
 static void Check(int B,int M,int s){
   var a=File.ReadAllLines("law-"+B+"-"+M+"-"+s+".txt");
   if(a.Length!=B/8 || B>40000 || (M==12 && B%24!=0) || B%8!=0)throw new Exception("size");
   int[] weights=Array.ConvertAll(a,int.Parse);
   long mass=0;
   for(int i=0;i<weights.Length;i++){
      if(weights[i]<0 || (M==12 && (8*i+s)%3==0 && weights[i]!=0)) throw new Exception("support");
      mass+=weights[i];
   }
   if(mass<999900000 || mass>1000100000)throw new Exception("mass");
   long tested=0, worst=0;int worstT=0,worstJ=0;
   int[] f=new int[B];
   for(int t=1;t<=61;t++){
      int r=t;
      while(Gcd(B,r)>1)r/=Gcd(B,r);
      if(r>1 && B!=14400 && B!=1440)continue;
      if(r>1 && r>23 && r!=49)continue;
      // Weight numerator for each shift, summing over all lifts.
      for(int x=0;x<B;x++){
          int v=0,N=B*t;
          for(int i=x;i<N;i+=B)
              v+=i==0?28000000:cost[(int)(80000L*Math.Min(i,N-i)/N)];
          f[x]=v;
      }
      bool[] done=new bool[B];
      int stride=t>=25?(B&-B):1;
      for(int j=stride;j<=B*t/(2*M);j+=stride){
          if(Gcd(j,t)!=1 || (r==1 && done[j%B]))continue;
          done[j%B]=done[(B-j%B)%B]=true;
          long sum=0;
          int u=j*s%B,d=8*j%B;
          for(int i=0;i<weights.Length;i++){
             sum+=(long)weights[i]*f[u];
             u+=d;
             if(u>=B)u-=B;
          }
          long den=mass*t;
          long fee=(sum+den-1)/den;
          if(r>1) {
             if(fee*9>=7000000) {
                 int g=Gcd(j,B*t);
                 gaps.WriteLine("{0} {1} {2} {3} {4} {5}",M,s,j/g,B*t/g,fee,t);
             }
             continue;
          }
          if(fee*9>=7000000) throw new Exception("failure at "+B+" "+s+" "+t+" "+j+" "+fee);
          if(fee>worst){worst=fee;worstT=t;worstJ=j;}
          tested++;
      }
   }
   output.WriteLine("{0} {1} {2} {3} {4} {5} {6}",M,B,s,tested,worst,worstT,worstJ);
 }
 public static void Run(){
   using(output=new StreamWriter("checksL.log"))
   using(gaps=new StreamWriter("gapsL.txt")){
   Buffer.BlockCopy(File.ReadAllBytes("capsL.bin"),0,cost,0,4*cost.Length);
   if(cost.Any(v=>v<0||v>15000000))throw new Exception("kernel");
   int[] ps={9,25,7,11,13,17,19,23};
   int count=0;
   for(int i=0;i<ps.Length;i++)for(int j=i+1;j<ps.Length;j++){
       int B=64*ps[i]*ps[j];

       Check(B,4,1);Check(B,4,3);count+=2;
       if(i==0){
           int X=288*(j==1?5:ps[j]);
           Check(X,12,1);Check(X,12,3);count+=2;
       }
   }
   output.WriteLine("PASS "+count);
   }
 }
}
