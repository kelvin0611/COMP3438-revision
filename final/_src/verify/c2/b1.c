#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int v1= 0;
static int v2 = 0;
int main() {
    pid_t pid; int status; int v3 = 0; static int v4 = 0;
    pid = fork();
    if (pid == -1) { perror("fork"); return 1; }
    if (pid == 0) { v1=1; v2=2; v3=3; v4=4; return 0; }
    else { wait(&status);
        printf("v1=%d\n", v1); printf("v2=%d\n", v2); printf("v3=%d\n", v3); printf("v4=%d\n", v4); return 0; }
}
