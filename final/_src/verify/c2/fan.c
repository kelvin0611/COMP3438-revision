#include <stdio.h>
#include <sys/types.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void){ int i, n = 4; pid_t childpid;
  for (i = 1; i < n; ++i) if ((childpid = fork()) <= 0) break;
  fprintf(stdout, "fan: i = %d %s\n", i, childpid==0?"child":"parent"); while(wait(NULL)>0); return 0;}
