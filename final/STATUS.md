# COMP3438 Final 溫習包 — STATUS

> 新對話開工：先讀呢個檔，跟「下一步」繼續。每完成一個 html 就更新。
> 做法同 DSAI4205 final 溫習包一樣（樣板：`/Users/wong/Yr3 sem1/DSAI4205 Big Data Analytics/DSAI4205-quiz1/final/P4-L7.html`）。

## 考試資料
- 日期：**2026-12-14**；3 小時；佔總成績 70%；closed book，**冇 cheat sheet**
- 卷尾附 Part D References：man page（cat、close、echo、exec、exit、fclose、fflush、find、fopen、fork、printf、fsync、gcc、grep、ioctl、insmod、ln、mknod、open、perror、pwd、read、sleep、sort、strncpy、touch、wait…）同 kernel source 片段（register_chrdev_region、cdev_add/del/init、copy_to_user、file_operations、strncpy、task_struct）
- 老師：WANG Qixin（S02／S03 Week 10–13 由 TAYYAB Muhammad 教 compiler 部分）
- 參考卷：**2025 最重要**（同一老師，3 小時）。2023、2024 係 WANG + SAXENA（2 小時）。2017、2017s1、2018 係舊老師
- 2025 結構：Part A 約 16 分（**缺頁，冇題目**）、Part B Programming 46 分、Part C Compiler 38 分
- 題型主要係填充同短答；有字數限制（例如 command ≤ 35 字元，否則 0 分）
- Kelvin 聽講 2025 年好難，估計今年會調整（可能較似 Canvas Quiz）
- Lab9／Lab10：**block device driver 唔係 final 重點**；識重做堂上 demo 係合格前提
- Canvas Quiz 1（Unix／process／shell MCQ）、Quiz 2（driver build／install 流程、fruit 改名 fill-in）：Kelvin 2026-11-23 貼咗文字版（冇 image.png 嗰部分 code）

## 逐份卷分析（2026-12-09 補讀後）
| 卷 | 題 | 考咩 | 分 | 對應 |
|---|---|---|---|---|
| 2025 WANG 3h | A | （缺頁，冇題目） | ~16 | ? |
| | B.1 | fork 後 v1–v4 值、邊個喺 stack | 4 | L2 |
| | B.2 | gcc 指令（≤15 字元）、execvp("pwd") 輸出／PATH | 5 | L1、L2 |
| | B.3 | grep -E C identifier（≤35）、find -type f -name（≤30）、cat \`…\`（≤35）、sort -u（≤47） | 15 | L1 Demo、Lab12 |
| | B.4 | ioctl kernel_probe driver 22 格填充 | 22 | L5 + Lab8 code |
| | C.1 | RE（≤18 字元）＋ NFA→DFA ε-closure 表 | 9 | L8-II、L8-III |
| | C.2 | FIRST（含 RHS）／FOLLOW／LL(1) table | 16.5 | L9-III |
| | C.3 | LL(1) parse trace + parse tree（(id)$） | 12.5 | L9-III |
| 2024 WANG+SAXENA 2h | Q1 | LED driver：搵 bug 行、7 格選擇（水果名）、邊行講 fops／搵 major | 15 | L5 |
| | Q2–5 | phase 配對、（Q3–4 缺）、identifier RE | 5 | L7、L8 |
| | Q6、Q12 | loop invariant／CSE／strength reduction、SSA | 10 | Misc 3（部分超出 slides） |
| | Q7、Q8、Q13 | handle、bottom-up reduce 步數、shift-reduce + precedence | 20 | 09-I 只有介紹 |
| | Q9–11 | 設計 NFA、RE→NFA、ε-NFA→無 ε NFA | 20 | L8-III |
| | Q14 | 去 left recursion、left factoring、FIRST／FOLLOW、LL(1) | 30 | L9-III |
| 2023 WANG+SAXENA 2h | Q1 | LED driver 15 格選擇（A–X） | 15 | L5 |
| | Q2–4 | （缺頁） | 9 | ? |
| | Q5 | RE：even number of a | 6 | L8-II |
| | Q6 | TAC、symbol table、optimization | 10 | L7、Misc 3 |
| | Q7 | left factoring | 10 | L9-III |
| | Q8 | RE→NFA（冇 ε）→DFA | 20 | L8-III |
| | Q9 | FIRST／FOLLOW／LL(1)（唔係 LL(1)） | 30 | L9-III |
| 2018 LI 2h | Q1 | i-node：pointer 數、最大檔案、offset 對應 pointer 表 | 20 | L3 |
| | Q2 | parent／child 雙向 pipe code | 10 | L3 |
| | Q3 | polling vs interrupt | 10 | L0、L5-II |
| | Q4–5 | RE（aabb）、(a\|b)+ NFA→DFA | 40 | L8 |
| | Q6 | leftmost derivation、parse tree、FIRST | 20 | L9 |
| 2017 LI 2h | Q1–3 | i-node 最大檔案公式、major vs minor、ls>my_temp 後 fd／SFT／i-node 表 | 40 | L3、L4 |
| | Q4–8 | RE、NFA、NFA→DFA、CFG a^(3n+1)b^(3n)、derivation／parse tree／ambiguity | 60 | L8、L9 |
| 2017s1 SHAO 2h | Q1–2 | SFS read_t 讀邊啲 block、目錄 block 內容 + path 解析 | 30 | L3 |
| | Q3 | PWM buzzer register（**超綱**，舊 board） | 15 | — |
| | Q4–6 | RE→NFA→DFA、CFG + left factoring + recursive descent、FOLLOW／LL(1) | 55 | L8、L9 |

## 出題習慣（Wang）
- Driver 填充每年必出（2023、2024 選擇；2025 自己寫），永遠係 alloc_chrdev_region → MAJOR → cdev_init → owner → cdev_add；exit：cdev_del → unregister_chrdev_region；fops 欄位；copy_from／to_user；module_init／exit。識別字可能換成水果名
- 指令／RE 題有**字元上限**，超咗 0 分
- 卷尾附 man page + kernel source（考試時可以查，但要識用）
- Compiler：FIRST／FOLLOW／LL(1) table 每年最大分；NFA→DFA、寫 RE 每年都有；left recursion／factoring 隔年出；2025 新加 parse trace
- 2025 新加 Unix 部分（fork 變數、gcc、grep／find／cat／sort）
- **Lab12 預告**（Week 10–12 demo）：NFA→DFA、RE→NFA、precedence／associativity 消 ambiguity（未出過長題）、left recursion、left factoring、`grep -R -E -e "…" .`
- 低優先：block driver（Lab9／10 講明唔係重點）、bottom-up／SSA／strength reduction（SAXENA 題，slides 冇）、PWM（超綱）

## 新模板規則（Kelvin 2026-12-09 貼嘅 prompt 模板，要嚴格跟）
- 每頁 9 節：點考／筆記／完整示範／past paper 全答／drill／填充互動填圖／T/F + MC／短答／FAQ，頂部目錄
- 每張概念卡：一句講完 + 一分鐘重點 + **嵌入 slide 截圖**（slide 編號 + 逐點解釋，同一張唔重複）
- Past paper 題目**嵌原卷截圖** + 「題目逐句睇」
- 截圖預設收起（details），撳圖睇大圖
- 參考答案：🔑 記呢幾點就夠 → 完整英文答案 → 評分重點；冇官方答案就標出處
- T/F、MC 解釋格式：答案 → 一句原因 → 逐個選項 ✓／✗ → 關鍵詞 → 易錯 → 變長題點答
- 程式題用程式跑過驗證
- ⚠️ 現有 index／P4／P6 係舊格式：冇截圖、冇 T/F、答案格式未跟新規則 → 要升級

## 檔案分組（Kelvin 已確認 2026-11-23）
| 檔案 | 內容 | 狀態 |
|---|---|---|
| final/index.html | 總覽：點用、進度、出題分析、預測表、Quiz 1／2 全答、跨課模擬卷（MCQ + 長題）、formula sheet、易錯位表 | ⏳ |
| final/P1-L1.html | Unix 概覽 + Shell 指令（grep -E、find、cat `` ` ``、sort -u、redirection、pipe、shell script、gcc） | ⏳ |
| final/P2-L2.html | Processes：fork／wait／exec、process image、zombie／orphan、daemon、2025 B1/B2 | ⏳ |
| final/P3-L3.html | File system：file types、ls -l、i-node 計算、directory、hard／soft link、fd／SFT／i-node table、redirection、pipe、FILE* | ⏳ |
| final/P4-L4-6.html | Device driver：intro、char driver 逐行、LED、ioctl（2025 B4）、major／minor、build／insmod／mknod 流程（Quiz 2）、block 簡介 | ✅ 2026-11-23：13 張概念卡、11 幅 SVG + 流程框、2025 B.4 互動填充（22 格）+ 逐格解釋、2024 Q1、2023 Q1、Quiz 2 fruit 推斷、4 drill、3 fill、22 MCQ、4 短答、8 FAQ |
| final/P5-L7-8.html | Compiler 概覽 + Lexical：token、RE、NFA、DFA、Thompson、subset construction、ε 去除、Lex；附 TAC／optimization／SSA 識認 | ⏳ |
| final/P6-L9.html | Syntax：CFG、derivation、parse tree、ambiguity、left recursion／factoring、FIRST／FOLLOW、LL(1) table、parse trace、recursive descent；附 shift-reduce 識認 | ✅ 2026-11-23：14 張概念卡、9 幅 SVG + 4 個流程框、2025 C.2 完整示範、past paper 全答（2025 C.3、2023 Q7／Q9、2024 Q7／Q8／Q13／Q14、2018 Q6、2017s1 Q5／Q6、2017 Q7／Q8）、6 drill、2 fill（11 格）、20 MCQ、4 短答、10 FAQ |

次序：index → P6 → P4 → P5 → P1 → P2 → P3
**2026-12-09 Kelvin 確認**：分頁沿用；新次序 **P5 → P1 → P2 → P3 → 升級 P4／P6（截圖、T/F、新答案格式）→ 升級 index**；截圖放 `final/img/`（jpg，loading=lazy），CSS／JS 仍 inline；Quiz 3、2025 Part A：冇資料

## 點樣改／build
- 原始內容：`final/_src/parts/*.html`；模板、CSS、JS：`final/_src/build.py`（由 DSAI4205 抄過嚟，改咗 PAGES 同 footer）
- `cd final/_src && python3 build.py <檔名>.html` → 輸出喺 `_src/out/`，再 copy 去 `final/`
- 截圖檢查：`node shot.js <檔名>.html`（390px，本機 KaTeX 攔截 CDN，報告橫向溢出、KaTeX error、MCQ／blank／SVG 數量）
- 驗算：`_src/verify/ll1.py`（FIRST／FOLLOW／LL(1) table／trace）、`nfa.py`（ε-closure、subset construction、ε 去除）；C 程式用 gcc 實際跑；shell 指令喺 Linux 實際跑
- 填充題寫法：喺 `<div class="practice fill">` 入面用 `[[答案§另一個答案]]`，build.py 自動變編號 input；尾加 `{{FILLBAR}}`
- 窄表（parse table、DFA 表）用 `class="nostack"`：cell 唔斷行，喺 .tw 入面橫向 scroll
- 注意：MCQ 入面 KaTeX 唔 render（ignoredClasses: mcq），MCQ 唔好用 LaTeX

## 新格式規則
- 淺色版（Quiz 2 配色：#F2F4F7 底、白卡、深藍黑字、橙 #BF4A14），唔要深色模式
- 每個 section 開頭 `.key`「一分鐘重點」
- 每個概念一張 `.concept` 卡，`.lab` 標籤分五部分：一句講完 → 點解要咁做（.why）→ 圖解（.pic）→ 例子（.eg）→ 易錯（.trap）
- 每個概念最少一幅 SVG／流程圖；同類嘢同色；箭咀清楚；手機睇得清
- 步驟用 `ol.steps`；數學用 `$$...$$` 同 `\( \)`
- 字多嘅表加 `class="stack"`；數字表、matrix、parse table 用普通表（`nostack`）
- 每頁九部分：點考／筆記／完整示範／past paper 全答／計數 drill／填充／MCQ（15–25 題，逐個講錯選項）／短答／常見疑問

## ✅ 完整補讀（2026-12-09 已做：文字全讀，見 ../revision/_audit/AUDIT.md；slide 圖做每頁時逐頁睇）
之前 session 冇讀晒教材，做任何新頁之前先補：
1. **未讀內容（只睇過標題）**：L0 Background、L1 Overview of Unix、L2 Processes、03 Unix File System、06 Block Device Drivers、07 Overview of Compiler Design、08 Lexical Analysis I／II／III。文字 + 圖都要讀（pdftoppm 出圖逐頁睇）。
2. **已讀文字但未睇圖**：04、05-I、05-II、09-I／II／III。補睇 slide 圖（parse tree、ambiguity 圖、09-II p.22 unambiguous grammar、09-I p.13 language classification、05 driver 圖）。
3. **Past paper 未睇嘅圖**：2017s1 Q1（in-memory inode + block 7）、Q2（目錄樹）、2017 Q3（fd／SFT／i-node 表）、2017 Q6（NFA 圖，之前只睇到一半）。
4. **未開**：lab/Lab9_BlockDevDriver Source Code.zip（唔係重點，睇一次就得）；2025 卷尾 man page reference 逐頁讀。
5. 做法：一份份讀，每讀完即刻將發現寫入 `../revision/_audit/AUDIT.md`（同 slide 唔一致、要補嘅位）。讀完先整理「要改清單」俾 Kelvin 確認。
6. 已知要核對：index 入面 P1／P2／P3／P5 範圍嘅內容（formula 表、易錯表、模擬卷 M1／M2／M4、Quiz 1 解釋）同 P4、P6 入面按標準教科書補嘅位，係憑知識寫，未同 slides 對過。
7. 補讀 + 修改完，再按次序做 P5 → P1 → P2 → P3。

## 下一步
- index ✅、P6 ✅、P4 ✅。下一個：P5-L7-8.html（Lexical）：2025 C.1（RE ≤18 字元、NFA→DFA 已計：A={1,2,3}→a B={1..6}、b C={1,2,3,5,6}）、2024 Q5／Q9–Q12、2023 Q5／Q6／Q8、2018 Q4–5、2017 Q4–6、2017s1 Q4；之後 P1 → P2 → P3
- 2025 B.4 答案：sys/ioctl.h、"/dev/kernel_probe_dev_file"、&buf、linux/string.h、strncpy、copy_to_user、__user、open、unlocked_ioctl、release、alloc_chrdev_region、&devno、cdev_init、&cdev_kernel_probe、&fops、cdev_add、&cdev_kernel_probe、devno、cdev_del、&cdev_kernel_probe、unregister_chrdev_region、devno
- 舊：驗算資料：2025 C2／C3、2023 Q9（唔係 LL(1)：M[S,d]、M[B,d] 衝突）、2024 Q14（去 left recursion 後係 LL(1)）、2017s1 Q6、Galgo trace 已用 ll1.py 計好

## Kelvin 唔熟嘅位
- （未有，溫習時補）

## 資料缺口（唔好估）
- 2025 Part A（p.2–3）冇印；2023 Q2–4、2024 Q3–4 缺頁
- Canvas Quiz 3（Lab11）未有，要 Kelvin 貼
- Quiz 2 嘅 code 係 image.png，Kelvin 貼嘅文字版冇；fruit 題只知答案（peach、apple、orange、banana、pineapple、cherry）
- 2025 B.2.2：用戶打 `b2`（冇 `./`）；如果 PATH 冇 `.` 就係 command not found，否則印 `/home/cpslab`。網站兩個都講

## 2026-12-09 進度
- ✅ P5-L7-8.html：9 節、15 張概念卡、71 張截圖（img/）、18 題 past paper 全答、6 drill、6 fill（49 格）、12 T/F + 18 MC；390px／820px 冇爆版，KaTeX 0 error
- 驗算：_src/verify/p5_verify.py、p5_drill.py、c/q6_2024.c
- 原始檔：_src/parts/_p5/*.html → cat 合併成 parts/P5-L7-8.html；SVG 由 gen_fa.py 生成；MCQ 由 gen_p5_mcq.py 生成
- ✅ P1-L1.html（2026-12-09）：12 張卡、47 張截圖（L0、L1、Demo、Misc 3、2025 man grep／find／sort）、2025 B.2.1／B.3 完整示範（指令全部實測）、2018 Q3、Quiz 1 Q1／Q3／Q5、6 drill、3 fill、10 T/F + 12 MC、4 短答
- ✅ P2-L2.html（2026-12-09）：9 張卡、31 張 slide + 原卷截圖、2025 B.1 完整示範、B.2.2、Quiz 1 Q2／Q7（全部 gcc 實測：verify/c2/）、6 drill、2 fill、10 T/F + 10 MC、4 短答
- ✅ P3-L3.html（2026-12-09）：10 張卡、30 張 slide + 6 張原卷、2018 Q1 完整示範、2018 Q2 pipe code、2017 Q1／Q3、2017s1 Q1／Q2、Quiz 1 Q4／Q6（計算用 verify/p3_verify.py；pipe／dup／link 實測）、4 drill、2 fill、10 T/F + 10 MC、4 短答
- ✅ P4 升級（2026-12-09）：13 張卡加一分鐘重點 + 49 張 slide 截圖逐點解釋；2025 B.4、2024 Q1、2023 Q1 加原卷截圖 + 題目逐句睇 + 🔑／英文答案／評分重點；短答加完整英文答案；加 10 題 T/F（新格式）。腳本：_src/upgrade_p4.py、upgrade_p4b.py
- ✅ P6 升級（2026-12-09）：14 張卡加一分鐘重點 + 41 張 slide 截圖；7 份真題加原卷截圖 + 🔑；短答加完整英文答案；10 題 T/F；新增 Drill 7（Lab12 預告：precedence／associativity 消 ambiguity）。腳本：_src/upgrade_p6.py
- ✅ index 升級（2026-12-09）：新「點用」、2025 卷分數分佈圖、Lab12 預測（precedence 消 ambiguity）、Past paper 速查表（每題連去答案）、Lab 對應表、必背清單；所有頁之間嘅 anchor 連結已檢查
- 🎉 全部 7 頁完成。之後：溫書時問概念、貼手寫答案改分（唔好一次過俾答案）
