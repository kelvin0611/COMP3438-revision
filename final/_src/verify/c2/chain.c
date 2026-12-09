#include <stdio.h>
#include <sys/types.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void){ int i, n = 4; pid_t childpid;
  for (i = 1; i < n; ++i) if ((childpid = fork())) break;
  fprintf(stdout, "chain: i = %d\n", i); while(wait(NULL)>0); return 0;}
