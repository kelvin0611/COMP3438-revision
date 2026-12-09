#include <stddef.h>
void main(int argc, char * const * argv){
 argv = NULL;
 argv[0] = NULL;
 argv[0][0] = 'c';
}
