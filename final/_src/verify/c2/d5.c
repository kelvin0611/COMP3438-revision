#include <stdio.h>
#include <unistd.h>
int main(void){ printf("start\n"); execlp("echo", "echo", "hi", NULL); printf("end\n"); return 0;}
