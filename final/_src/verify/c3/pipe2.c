#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void) {
    int p2c[2], c2p[2];              /* parent->child, child->parent */
    char buf[100];
    pipe(p2c); pipe(c2p);
    if (fork() == 0) {               /* child */
        close(p2c[1]); close(c2p[0]);
        read(p2c[0], buf, sizeof(buf));
        printf("child got: %s\n", buf);
        write(c2p[1], "hi parent", strlen("hi parent") + 1);
        close(p2c[0]); close(c2p[1]);
    } else {                         /* parent */
        close(p2c[0]); close(c2p[1]);
        write(p2c[1], "hi child", strlen("hi child") + 1);
        read(c2p[0], buf, sizeof(buf));
        printf("parent got: %s\n", buf);
        close(p2c[1]); close(c2p[0]);
        wait(NULL);
    }
    return 0;
}
