#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void){ printf("A"); fork(); printf("B\n"); while(wait(NULL)>0); return 0;}
