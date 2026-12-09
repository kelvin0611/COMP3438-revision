# COMP3438 補讀 AUDIT

> 每讀完一份教材，將發現（同溫習包唔一致、要補嘅內容）寫喺下面。

## 進度（2026-12-09）
- [x] 所有 lecture 文字：L0 Logistics／Background、L1（+Demo）、L2、03、04、05-I、05-II、06、07、08-I／II／III、09-I／II／III、Miscellaneous Knowledge Points 3
- [x] 6 份 past paper（轉錄 md 全讀；有圖頁親眼睇：2025 p12、2024 p11–12、2023 p6–7、2017 p1–2、2017s1 p2–3）
- [x] Lab1–12 PDF、Lab8 char driver zip（comp3438_hw.c／comp3438_led.c／user app）、Lab9 block zip（只睇檔案清單）
- [x] lecture/scan_tokens.l、lecture/dfa.c
- [ ] Slide 圖（逐頁）：做每頁時先 render 揀截圖，順手核對圖入面嘅嘢（parse tree、NFA 圖、fd/SFT 圖等）
- [ ] 2025 卷尾 man page：已讀轉錄版；做 P1／P2 時再對原圖

## 發現
1. **Driver API 有兩代**：05-I／05-II slides 用舊 API（register_chrdev、MOD_INC_USE_COUNT、2410s set_gpio_ctrl／write_gpio_bit）；但 2023／2024／2025 卷 + Lab8 今年 code 全部用新 API（alloc_chrdev_region → MAJOR → cdev_init → cdev_add；exit：cdev_del → unregister_chrdev_region；S5PV210 gpio_set_value；LED_ON 0／LED_OFF 1）。網站以 Lab8 code 為主，slide 舊 API 做背景對照。
2. Lab8 `comp3438_hw.c`：S_N 0、N_D 1；init 有 `my_cdev.dev = dev_no; my_cdev.count = N_D;`；read 用 `copy_to_user`，失敗 printk 再 return -1。`comp3438_led.c` write：`copy_from_user(kbuf, buf, 1)`，`kbuf[0] != '0'` 就四粒 LED 開。user app：`open(argv[1], O_WRONLY)`、`write(fd, argv[2], 1)`。
3. **Lab12 明確列出 Week 10–12 要識重做嘅 demo**：(1) NFA→DFA (2) RE→NFA (3) 用 precedence／associativity 消除 ambiguity (4) 消除 left recursion (5) left factoring；另加 `grep -R -E -e "…" .`。→ 全部列入預測表。(3) 過去卷未出過長題，屬「新題」高風險位。
4. 09-I 大綱有 Part IV Bottom-Up（SLR／LR／LALR），但 slides 只有 shift-reduce 一頁介紹，冇 handle／LR table。2024 Q7／Q8／Q13（SAXENA 出）屬 bottom-up → 低優先「識認」級。
5. 2024 Q6（loop-invariant、CSE、strength reduction）、Q12（SSA）、Q11（ε-NFA → 無 ε NFA）：Wang slides 冇正式教。Misc Knowledge Points 3 有 TAC 9 類指令、CSE、copy propagation、dead code、constant folding、code motion（= loop invariant 外移），但冇 SSA／strength reduction。→ P5 做「識認」級，明確標「slides 冇」。
6. Misc Knowledge Points 3 其他內容：Unix coding style（8 格 tab、≤3 層縮排、80 欄、`*` 貼變數名、return 值慣例）、BNF、register allocation／evaluation order NP-complete、RISC vs CISC、simulating DFA（dfa.c 認 ab*）、in-class grep -E demo。
7. 03 File System：i-node 最大檔案例子 = 12 direct × 8KB = 96KB；single 2048 ptr → 16MB；double 32GB；triple 64TB（slide 標 *）。fd 表 → SFT → in-memory i-node 表；dup() 做 redirection（Demo Task8：fd=3、fd2=4、close(1)、dup(fd)→1）；pipe：fd[0] 讀、fd[1] 寫，parent→child demo。
8. L2 slide 筆誤：`execl("/user/bin/ls", …)`（應係 /usr/bin/ls）。網站要指出。
9. L1 Demo Task 10–13：shell script（$1 $2、test -f、wc -l、for ((…))、while）、find 列 regular file、`` ` ` `` 嵌入、grep -C 2。2025 B.3 即係呢組 demo 嘅延伸。
10. 2017s1 Q1 Data Block 7：Cell 7 = **22**（OCR 誤讀成 5)），Cell 0–9 = 8,10,11,13,14,15,20,22,55,58。
11. 2017s1 Q3（PWM buzzer、TCFG0／TCNTB0）係舊 board 舊 assignment → 唔入網站正文，只喺比較表標「超綱」。
12. Lab11：今年仲有 **Canvas Quiz 3**（STATUS 只有 Quiz 1／2）→ 要 Kelvin 貼。
13. 中斷：L0 Background 有硬件中斷 6 步（kernel mode → interrupt number → 查 interrupt table → 存 PC 入 stack → 存 error code → 載入 handler PC）；05-II 有 request_irq、race condition、點解 driver 唔好用 semaphore（會 sleep）。2018 Q3 polling vs interrupt 可以用。
14. 04：block vs char driver 分別（buffer cache vs 直接同 user process；copy 入 kernel／user space）；driver 編程注意（唔可以用 C library、kernel stack 細、floating point、busy wait）。
15. 確認缺頁：2023 Q2–Q4（9 分）、2024 Q3–Q4（2 分）題目頁空白；2025 Part A（p.2–3，約 16 分）冇印。
