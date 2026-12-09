#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int g = 10;
int main() {
    int x = 20;
    static int s = 30;
    pid_t pid = fork();
    if (pid == 0) {
        g += 1; x += 2; s += 3;
        printf("child: g=%d x=%d s=%d\n", g, x, s);
        return 0;
    }
    wait(NULL);
    g += 100;
    printf("parent: g=%d x=%d s=%d\n", g, x, s);
    return 0;
}
