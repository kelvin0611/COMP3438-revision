#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void){ setenv("PATH",".:/usr",1); pid_t c=fork();
 if(c==0){ char *args[]={"ls","-l",NULL}; execvp("ls",args); printf("Success!\n"); perror("execvp"); exit(1);} 
 wait(NULL); return 0;}
