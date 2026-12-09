#include<stdio.h>
#include<fcntl.h>
#include<unistd.h>
char* cmd[] = {"/bin/ls", "-l", 0};
int main(int argc, char* argv[]){
  int fd = open(argv[1], O_WRONLY | O_CREAT, 0600);
  int fd2 = dup(fd);
  fprintf(stderr, "fd=%d fd2=%d\n", fd, fd2);
  close(STDOUT_FILENO);
  int r = dup(fd);
  fprintf(stderr, "dup -> %d\n", r);
  execvp(cmd[0], cmd);
  close(fd);
}
