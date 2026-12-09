#include <stdio.h>
int main(void){int bad=0;
for(int n=1;n<=20;n++){long x=0,y=0,X=0,Y=0,i,j,t1,t2;
 for(i=0;i<n;i++)for(j=0;j<n;j++)if(i%2){x+=(4*j+5*i);y+=(7+4*j);}
 t1=0;for(i=0;i<n;i++){if(i%2){t2=0;for(j=0;j<n;j++){X+=t2+t1;Y+=7+t2;t2=t2+4;}}t1=t1+5;}
 if(x!=X||y!=Y){printf("n=%d mismatch\n",n);bad=1;}}
printf(bad?"FAIL\n":"all n=1..20 match\n");return 0;}
