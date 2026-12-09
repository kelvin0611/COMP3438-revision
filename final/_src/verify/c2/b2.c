#include <stdio.h>
#include <unistd.h>
int v1= 0;
static int v2 = 0;
int main() {
    int v3 = 0; static int v4 = 0;
    char *args[] = {"pwd", NULL};
    execvp("pwd", args);
    printf("v1=%d\n", v1); printf("v2=%d\n", v2); printf("v3=%d\n", v3); printf("v4=%d\n", v4);
    return 0;
}
