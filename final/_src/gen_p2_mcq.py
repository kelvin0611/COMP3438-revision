from mcqlib import *
tf=[
TF("L2","After fork(), a variable modified by the child is also changed in the parent.",False,"兩個 process 有 separate memory spaces（fork man page、L2 p.21）。","—","Parent 睇唔到 child 嘅修改（2025 B.1 全部 0）。","copy、separate memory space","同 thread 撈亂（thread 先共用 data）。","解釋 fork 複製 image；寫 B.1 答案。"),
TF("L2","A static local variable declared inside main() is stored on the stack.",False,"static local 放 data／bss，唔係 stack（nm 實測）。","—","只有非 static local 喺 stack。","stack vs data/bss","睇見喺 function 入面就以為係 stack。","B.1.5 答 v3。"),
TF("L2","Threads of the same process share global variables and the heap but each has its own stack.",True,"L2 p.13：common data 共用；stack、registers 各自一份。","—","—","shared vs private resources","—","列出 share／not share 各 3 樣。"),
TF("L2","exec creates a new process with a new PID.",False,"exec 覆蓋目前 process，PID 唔變（Demo Task 10 兩個 pid 一樣）。","—","開新 process 係 fork。","overlay、same PID","fork vs exec。","fork-exec 組合解釋。"),
TF("L2","If execvp succeeds, the statements after it in the same program are not executed.",True,"exec never returns on success。","—","—","never returns","exec 失敗先會行落去。","2025 B.2.2：只印 /home/cpslab。"),
TF("L2","A zombie is a child process whose parent has terminated first.",False,"嗰個係 orphan；zombie = child 死咗、parent 未 wait，task struct 仲喺度。","—","—","zombie vs orphan","兩個定義調轉。","兩者定義 + 點避免（parent call wait）。"),
TF("L2","execvp searches the directories in PATH when the file name contains no slash.",True,"man exec：p functions search PATH if the filename does not contain a slash。","—","—","p、PATH","有 / 就唔搵 PATH。","Quiz 1 Q7：PATH=.:/usr 搵唔到 /usr/bin/ls。"),
TF("L2","Opened file descriptors remain open in the new process image after exec, unless FD_CLOEXEC/O_CLOEXEC is set.",True,"L2 p.38。","—","—","FD_CLOEXEC、stdin/stdout inherited","—","解釋點解 child exec 後仲用得 stdout。"),
TF("L2","User-installed exit handlers are called when a process terminates abnormally via abort().",False,"L2 p.42：abnormal termination 唔 call user exit handlers。","—","—","abort、SIGABRT、core dump","exit vs abort。","Normal 四種 vs abnormal 兩種。"),
TF("L2","A command ending with & is run by a background process, so the shell does not wait for it.",True,"L2 p.43。","—","—","background、ctrl-c","background ≠ daemon。","—"),
]
mc=[
MC("L2","What does fork() return in the child process?",["The child's PID","The parent's PID","0","-1"],2,"fork returns 0 to the child。",["A ✗：嗰個係 parent 收到嘅。","B ✗：用 getppid() 攞。","C ✓。","D ✗：失敗先 -1，而且係 parent 收。"],"return value","—","Demo Task 3 輸出。"),
MC("L2","In 2025 B.1, which variable(s) are stored on the stack?",["v1, v3","v3","v3, v4","v1, v2, v3, v4"],1,"只有非 static local。",["A ✗：v1 係 global。","B ✓。","C ✗：v4 係 static。","D ✗。"],"stack、static","static local。","—"),
MC("L2","How many lines does <code>fork(); fork(); fork(); printf(\"x\\n\");</code> print?",["3","4","6","8"],3,"每個 fork 令 process 數加倍：2³ = 8。",["A ✗。","B ✗。","C ✗。","D ✓（實測）。"],"2^n","以為 n+1。","畫 process tree。"),
MC("L2","In the 'chain' demo (<code>if (childpid = fork()) break;</code>), who continues the loop?",["The parent","The child","Both","Neither"],1,"parent 收非 0 ⇒ break；child 收 0 ⇒ 繼續 fork。",["A ✗：parent break 咗。","B ✓。","C ✗。","D ✗。"],"chain、fan","同 fan 調轉。","畫 1→2→3→4。"),
MC("L2","Which exec variant takes a file name searched in PATH and arguments as an array?",["execl","execv","execlp","execvp"],3,"v = array，p = PATH。",["A ✗：list + full path。","B ✗：冇 PATH。","C ✗：list。","D ✓。"],"l v p e","—","四個字母解釋。"),
MC("L2","In Quiz 1 Q7 (PATH=.:/usr, child calls execvp(\"ls\")), what happens?",["ls -l runs successfully","exec fails, and the child continues to print \"Success!\"","A new process is created to run ls","The program fails to compile"],1,"ls 喺 /usr/bin，PATH 搵唔到 ⇒ exec 返 -1 ⇒ 行落去。",["A ✗。","B ✓（實測）。","C ✗：exec 唔開新 process。","D ✗。"],"PATH search、exec failure","以為 /usr 會遞迴搵。","—"),
MC("L2","What does wait() return when the calling process has no children?",["0","The parent's PID","-1 with errno ECHILD","It blocks forever"],2,"L2 p.31。",["A ✗。","B ✗。","C ✓。","D ✗：即刻返。"],"ECHILD、EINTR","—","—"),
MC("L2","Which is NOT done by the kernel when a process terminates (L2 p.40)?",["Release virtual memory","Close open files","Notify the parent","Copy the process image to the parent"],3,"終止會釋放資源同通知 parent，唔會複製 image。",["A ✗（有做）。","B ✗（有做）。","C ✗（有做）。","D ✓。"],"termination、zombie","—","列 4 樣 OS 做嘅嘢。"),
MC("L2","Which step is part of creating a daemon in Demo Task 12?",["The child calls exit immediately","The parent exits and the child calls setsid()","The process calls wait() forever","The process opens /dev/tty"],1,"parent exit；child setsid、chdir、close std fds、無限 loop。",["A ✗：係 parent exit。","B ✓。","C ✗。","D ✗：反而 close std fds。"],"setsid、umask、chdir","—","寫 daemon 步驟。"),
MC("L2","Quiz 1 Q2: with <code>char * const * argv</code>, which statement fails to compile?",["argv = NULL;","argv[0] = NULL;","argv[0][0] = 'c';","None"],1,"argv[0] 係 const pointer。",["A ✗：argv 本身唔 const。","B ✓（gcc：assignment of read-only location）。","C ✗：char 唔 const。","D ✗。"],"read right-to-left","const 位置。","—"),
]
dump('p2',tf,mc)
