from mcqlib import *
tf=[
TF("L3","The i-node of a file stores the file's name.",False,"檔名喺 directory file（&lt;name, i-number&gt;）。","—","03 p.24：correspondence between a file name and its i-node is stored in the directory file。","i-node、directory、link","以為 metadata 包括名。","解釋 name resolution。"),
TF("L3","Hard links to a file share the same i-number.",True,"03 p.28：My1.dat、My2.dat 都係 230。","—","—","hard link、i-number","symlink 先係新 i-number。","比較 hard vs symbolic 五點。"),
TF("L3","Deleting the original file breaks a symbolic link to it.",True,"03 p.32：symbolic linked files break if the original is moved/deleted。","—","—","dangling link","hard link 唔會斷。","Quiz 1 Q6。"),
TF("L3","A newly opened file always gets file descriptor 3.",False,"佢攞 lowest available fd；如果 1 已關，就攞 1（dup demo）。","—","通常係 3 只因為 0–2 已開。","lowest available fd","死記 3。","Demo Task 8：close(1) 後 dup → 1。"),
TF("L3","Several system file table entries may point to the same physical file.",True,"03 p.36。","—","—","SFT、offset、open twice","—","兩次 open 同一檔案 ⇒ 兩個 SFT entry（各自 offset）。"),
TF("L3","In pipe(fd), fd[0] is the write end.",False,"fd[0] 讀、fd[1] 寫（03 p.62）。","—","—","pipe ends","調轉。","2018 Q2 雙向要兩條 pipe。"),
TF("L3","With 4KB blocks and 4-byte pointers, one single indirect block can address 4MB of data.",True,"1024 pointers × 4KB = 4MB。","—","—","p = B ÷ pointer size","用 1000 計。","2018 Q1 最大 = 8KB + 8MB。"),
TF("L3","A FILE * file pointer contains a buffer and a file descriptor.",True,"03 p.42：a file pointer is a handle to a handle。","—","—","FILE structure、buffer","—","比較 fd 同 FILE*。"),
TF("L3","Redirection changes the system file table entry of the tty to point to the new file.",False,"Redirection 改嘅係 process 嘅 fd table entry（03 p.55）。","—","tty 嘅 SFT entry 唔變。","fd table、dup","畫錯表。","2017 Q3 三張表。"),
TF("L3","The '..' entry of the root directory refers to the root directory itself.",True,"2017s1 Q2 題目寫明；Unix 一樣。","—","—",". and ..","—","寫 block 0 內容。"),
]
mc=[
MC("L3","Which <code>ls -l</code> first character denotes a character device?",["b","c","p","l"],1,"03 p.8。",["A ✗：block device。","B ✓。","C ✗：named pipe。","D ✗：symbolic link。"],"file type characters","b／c 撈亂。","—"),
MC("L3","For a directory, what does the x permission allow?",["Read the list of files","Create files in it","Enter it (cd)","Execute all files inside"],2,"03 p.9。",["A ✗：r。","B ✗：w。","C ✓。","D ✗。"],"directory permissions","當 file 嘅 x。","—"),
MC("L3","2018 Q1: how many direct pointers does the i-node have?",["1","2","4","16"],1,"16 bytes ÷ 4 = 4 pointers，direct 同 single 一樣多 ⇒ 2。",["A ✗。","B ✓。","C ✗：嗰個係總數。","D ✗：嗰個係 bytes。"],"equal number","—","寫計算。"),
MC("L3","2018 Q1: maximum file size?",["8 KB","4 MB","8 MB + 8 KB","16 MB"],2,"2×4KB + 2×1024×4KB。",["A ✗：只計 direct。","B ✗：只計一個 single。","C ✓。","D ✗。"],"max size formula","漏 direct 嗰 8KB。","—"),
MC("L3","2017s1 Q1: read_t(inum, 10000, buf1, 10000) reads which data blocks?",["6, 8, 10","8, 10, 11","7, 8, 10, 11","10, 11, 13"],1,"bytes 10000–19999 = logical 2–4 ⇒ 8, 10, 11。",["A ✗：由 logical 1 開始錯。","B ✓。","C ✗：7 係 indirect block，唔計。","D ✗：off by one。"],"logical block mapping","計埋 indirect block。","寫 mapping 表。"),
MC("L3","In the path resolution of /dir5/dir8/dir12/rfile3 (2017s1), what is the last item?",["block 12","inode 12","inode 15","block 15"],2,"最後要攞 rfile3 嘅 inode number = 15。",["A ✗：之後仲要讀出 rfile3 嘅 inode。","B ✗。","C ✓。","D ✗：唔使讀 file data。"],"name resolution","次序。","inode → block 交替。"),
MC("L3","After <code>close(1); x = dup(fd);</code> where fd = 3, what is x?",["0","1","3","4"],1,"dup 用 lowest unused fd。",["A ✗：0 仲開住。","B ✓。","C ✗。","D ✗。"],"dup、lowest fd","—","Demo Task 8。"),
MC("L3","Quiz 1 Q6: after <code>mv log1.txt ..</code> and overwriting ../log1.txt, what does <code>cat log2.txt</code> (hard link) show?",["No such file","hello!","goodbye!","Both lines"],2,"同一 i-node，&gt; 覆寫內容。",["A ✗：hard link 仲喺。","B ✗：已被覆寫。","C ✓（實測）。","D ✗：&gt; 清空先寫。"],"hard link、same i-node","以為搬走就斷。","—"),
MC("L3","Which fopen mode opens a file for appending and reading?",["r+","w+","a","a+"],3,"03 p.45。",["A ✗：讀寫，唔 append。","B ✗：覆寫。","C ✗：只 append。","D ✓。"],"fopen modes","—","—"),
MC("L3","With 8KB blocks and 4-byte pointers, how much data can a double indirect pointer address (slide 03 p.34)?",["16 MB","2 GB","32 GB","64 TB"],2,"2048 × 2048 × 8KB = 32GB。",["A ✗：single。","B ✗。","C ✓。","D ✗：triple。"],"p² × B","—","寫晒 96KB、16MB、32GB、64TB。"),
]
dump('p3',tf,mc)
