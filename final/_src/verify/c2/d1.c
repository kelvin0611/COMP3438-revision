#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void){ int x = 5;
 if (fork() == 0) { x++; printf("child x=%d\n", x); }
 else { wait(NULL); x--; printf("parent x=%d\n", x); }
 return 0;}
