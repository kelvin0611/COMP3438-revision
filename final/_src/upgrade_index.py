import pathlib,re
p=pathlib.Path('parts/index.html'); s=p.read_text()
a=s.index('<div class="card"><b>點用呢個溫習包</b>'); b=s.index('</div>',a)+6
s=s[:a]+'''<div class="card"><b>點用呢個溫習包</b>
<ol style="margin:6px 0 0;padding-left:20px">
<li>先睇「一、出題分析」同「二、預測」，知道邊啲必考、每樣大概幾多分。</li>
<li>6 頁全部做好，每頁都有 9 部分：點考 → 筆記（每張卡有 slide 截圖逐點解釋，撳開先睇、撳圖放大）→ 完整示範 → past paper 全答（附原卷截圖）→ drill → 填充 → T/F + MC → 短答 → FAQ。</li>
<li>建議次序（按分數）：<b>P4 Driver → P6 Syntax → P1 Shell → P5 Lexical → P2 Process → P3 File System</b>。</li>
<li>用「三點五、Past paper 速查表」逐題做真題；做唔到就撳連結睇答案。</li>
<li>最後計時做「四、跨課模擬卷」，再背「五、必背清單同易錯位」。</li>
</ol></div>'''+s[b:]
svg='''<figure class="fig"><svg viewBox="0 0 420 120" role="img" aria-label="2025 exam composition" style="max-width:420px">
<rect x="10" y="30" width="64" height="40" class="fshuf"/><text x="42" y="55" text-anchor="middle" font-size="12">A ~16</text>
<rect x="74" y="30" width="184" height="40" class="fmap"/><text x="166" y="48" text-anchor="middle" font-size="12">B Programming 46</text><text x="166" y="63" text-anchor="middle" font-size="10">fork 4 · gcc/exec 5 · shell 15 · driver 22</text>
<rect x="258" y="30" width="152" height="40" class="facc"/><text x="334" y="48" text-anchor="middle" font-size="12">C Compiler 38</text><text x="334" y="63" text-anchor="middle" font-size="10">RE+DFA 9 · LL(1) 16.5 · trace 12.5</text>
<text x="210" y="20" text-anchor="middle" font-size="12" font-weight="700">2025 卷（3 小時，100 分）</text>
<text x="42" y="88" text-anchor="middle" font-size="10" class="small">缺頁</text><text x="166" y="88" text-anchor="middle" font-size="10" class="small">P1 · P2 · P4</text><text x="334" y="88" text-anchor="middle" font-size="10" class="small">P5 · P6</text>
<text x="210" y="110" text-anchor="middle" font-size="11" class="small">Part D = man page + kernel source reference（考試時可以查）</text>
</svg><figcaption>2025 分數分佈（Part A = 100 − 46 − 38，推算）</figcaption></figure>'''
s=s.replace('<h3>考試格式</h3>','<h3>考試格式</h3>\n'+svg,1)
row='<tr><td><b>消除 ambiguity：precedence + associativity</b>（Lab12 第 2 點講明要識；過去卷未出過長題）</td><td><span class="tag t-likely">好可能</span></td><td>5–10</td><td><a href="P6-L9.html#drill">P6 Drill 7</a></td></tr>\n'
s=s.replace('<tr><td>Derivation、parse tree、ambiguity</td>',row+'<tr><td>Derivation、parse tree、ambiguity</td>',1)
quick='''
<h2 id="quick">三點五、Past paper 速查表</h2>
<div class="key"><b>一分鐘重點</b><ul><li>每條真題直接連去答案位置。建議：先喺紙上做，再撳連結對答案。</li><li>2023 Q2–4、2024 Q3–4、2025 Part A 原卷冇印，冇題目。</li></ul></div>
<div class="tw"><table class="stack"><tr><th>卷</th><th>題目</th><th>答案</th></tr>
<tr><td>2025</td><td>B.1 fork 變數／stack</td><td><a href="P2-L2.html#demo">P2 三</a></td></tr>
<tr><td>2025</td><td>B.2.1 gcc；B.2.2 execvp pwd</td><td><a href="P1-L1.html#p25">P1 四</a>；<a href="P2-L2.html#p25">P2 四</a></td></tr>
<tr><td>2025</td><td>B.3 grep／find／cat／sort</td><td><a href="P1-L1.html#demo">P1 三</a></td></tr>
<tr><td>2025</td><td>B.4 ioctl driver 22 格</td><td><a href="P4-L4-6.html#demo">P4 三</a></td></tr>
<tr><td>2025</td><td>C.1 RE + NFA→DFA</td><td><a href="P5-L7-8.html#demo">P5 三</a></td></tr>
<tr><td>2025</td><td>C.2 FIRST／FOLLOW／table；C.3 trace</td><td><a href="P6-L9.html#demo">P6 三</a>；<a href="P6-L9.html#past">P6 四</a></td></tr>
<tr><td>2024</td><td>Q1 LED driver（水果名）</td><td><a href="P4-L4-6.html#past">P4 四</a></td></tr>
<tr><td>2024</td><td>Q2、Q5、Q6、Q9–Q12（配對、RE、優化、NFA、去 ε、SSA）</td><td><a href="P5-L7-8.html#p24">P5 四</a></td></tr>
<tr><td>2024</td><td>Q7、Q8、Q13、Q14（handle、reduce、shift-reduce、LL(1)）</td><td><a href="P6-L9.html#past">P6 四</a></td></tr>
<tr><td>2023</td><td>Q1 LED driver（A–X）</td><td><a href="P4-L4-6.html#past">P4 四</a></td></tr>
<tr><td>2023</td><td>Q5、Q6、Q8（RE、TAC、ab*+a）</td><td><a href="P5-L7-8.html#p23">P5 四</a></td></tr>
<tr><td>2023</td><td>Q7、Q9（left factoring、LL(1)）</td><td><a href="P6-L9.html#past">P6 四</a></td></tr>
<tr><td>2018</td><td>Q1 i-node 表；Q2 雙向 pipe</td><td><a href="P3-L3.html#demo">P3 三</a>；<a href="P3-L3.html#p18">P3 四</a></td></tr>
<tr><td>2018</td><td>Q3 polling vs interrupt</td><td><a href="P1-L1.html#p18">P1 四</a></td></tr>
<tr><td>2018</td><td>Q4、Q5（RE aabb、(a|b)+）；Q6（derivation、FIRST）</td><td><a href="P5-L7-8.html#p18">P5 四</a>；<a href="P6-L9.html#past">P6 四</a></td></tr>
<tr><td>2017</td><td>Q1 i-node 公式；Q3 fd 表</td><td><a href="P3-L3.html#p17">P3 四</a></td></tr>
<tr><td>2017</td><td>Q2 major vs minor</td><td><a href="P4-L4-6.html#short">P4 八</a></td></tr>
<tr><td>2017</td><td>Q4–Q6（RE、NFA、DFA）；Q7–Q8（CFG、ambiguity）</td><td><a href="P5-L7-8.html#p17">P5 四</a>；<a href="P6-L9.html#past">P6 四</a></td></tr>
<tr><td>2017s1</td><td>Q1 read_t、Q2 目錄</td><td><a href="P3-L3.html#p17s1">P3 四</a></td></tr>
<tr><td>2017s1</td><td>Q4 RE→NFA→DFA；Q5、Q6 CFG／LL(1)</td><td><a href="P5-L7-8.html#p17s1">P5 四</a>；<a href="P6-L9.html#past">P6 四</a></td></tr>
<tr><td>2017s1</td><td>Q3 PWM buzzer</td><td>超綱（舊開發板），唔做</td></tr>
<tr><td>Quiz 1</td><td>Q1、Q3、Q5／Q2、Q7／Q4、Q6</td><td><a href="P1-L1.html#quiz">P1</a>／<a href="P2-L2.html#quiz">P2</a>／<a href="P3-L3.html#quiz">P3</a></td></tr></table></div>
<h3>Lab 對應表（今年冇 written assignment，lab 講明「識重做 demo 係合格前提」）</h3>
<div class="tw"><table class="stack"><tr><th>Lab</th><th>內容</th><th>頁</th></tr>
<tr><td>Lab2</td><td>L1 Demo Task 1–13（指令、redirection、pipe、gcc、shell script、find、``、grep -C）</td><td><a href="P1-L1.html">P1</a></td></tr>
<tr><td>Lab3</td><td>L2 Demo（ps、fork、chain、fan、wait、exec、daemon）／L3 Demo（getcwd、read、write、fopen、dup、pipe）</td><td><a href="P2-L2.html">P2</a>、<a href="P3-L3.html">P3</a></td></tr>
<tr><td>Lab4–Lab9</td><td>Hello World／LED char driver（Lab8 source code = 考卷模板）、block driver（唔係重點）</td><td><a href="P4-L4-6.html">P4</a></td></tr>
<tr><td>Lab10–Lab11</td><td>Driver demo + Canvas Quiz 1–3</td><td><a href="#quiz">三</a></td></tr>
<tr><td>Lab12</td><td><code>grep -R -E -e "…" .</code>；NFA→DFA；RE→NFA；precedence／associativity 消 ambiguity；left recursion；left factoring</td><td><a href="P1-L1.html#c11">P1</a>、<a href="P5-L7-8.html">P5</a>、<a href="P6-L9.html">P6</a></td></tr></table></div>
'''
s=s.replace('<h2 id="mock">',quick+'<h2 id="mock">',1)
must='''<h3>必背清單（考前 30 分鐘睇）</h3>
<ol class="steps">
<li><b>Driver init</b>：alloc_chrdev_region(&amp;devno, S_N, N_D, NAME) → major = MAJOR(devno) → cdev_init(&amp;cdev, &amp;fops) → cdev.owner = THIS_MODULE → cdev_add(&amp;cdev, devno, N_D)；<b>exit</b>：cdev_del(&amp;cdev) → unregister_chrdev_region(devno, N_D)；module_init／module_exit。</li>
<li><b>fops</b>：owner: THIS_MODULE、open、read、write、release、unlocked_ioctl；write 用 copy_from_user(to, from, n)，read／ioctl 用 copy_to_user；user pointer 標 __user。</li>
<li><b>流程</b>：make → insmod x.ko（dmesg 見 major）→ mknod /dev/x c major minor → ./app → rmmod。</li>
<li><b>Shell</b>：gcc b2.c -o b2；grep -rE "\\bv[a-zA-Z0-9_]*" .；find . -type f -name "*.c"；cat `find …`；… | sort -u；&gt; &gt;&gt; &lt; | &amp;。</li>
<li><b>Process</b>：fork 返 0／PID／-1；fork = copy；stack = 非 static local；exec 成功唔返；l v p e；zombie vs orphan。</li>
<li><b>File</b>：i-node 冇檔名；hard link 同 i-node、symlink 記 path；fd → SFT → i-node；close(1)+dup；pipe fd[0] 讀 fd[1] 寫；max = B(n₁ + n₂p + n₃p² + n₄p³)。</li>
<li><b>RE／NFA／DFA</b>：closure ≻ concat ≻ union；A = ε-closure(start)；U = ε-closure(move(T,a))；含 accepting ⇒ ◎；DFA ≤ 2^N。</li>
<li><b>LL(1)</b>：消 left recursion A → βA'、A' → αA' | ε；left factoring；FIRST／FOLLOW 規則；table 填 FIRST(α)，ε 就填 FOLLOW(A)；衝突 ⇒ 唔係 LL(1)；trace 倒轉 push。</li>
<li><b>Ambiguity</b>：一個 precedence 一個 nonterminal；低 precedence 喺上；left assoc = left recursion、right assoc = right recursion。</li></ol>
'''
s=s.replace('<h2 id="formula">五、Formula sheet 同易錯位</h2>','<h2 id="formula">五、必背清單、Formula sheet 同易錯位</h2>\n'+must,1)
s=s.replace('<li><a href="#mock">四、跨課模擬卷</a></li>','<li><a href="#quick">三點五、Past paper 速查表 + Lab 對應表</a></li>\n<li><a href="#mock">四、跨課模擬卷</a></li>',1)
s=s.replace('<li><a href="#formula">五、Formula sheet 同易錯位</a></li>','<li><a href="#formula">五、必背清單、Formula sheet 同易錯位</a></li>',1)
p.write_text(s); print('ok')
