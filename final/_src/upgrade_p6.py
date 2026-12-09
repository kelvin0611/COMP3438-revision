import re, pathlib
def S(sum_, imgs, pts, cls="shot"):
    im=''.join(f'<img src="img/{i}.jpg" alt="{i}" loading="lazy">' for i in imgs)
    li=''.join(f'<li>{p}</li>' for p in pts)
    return f'<details class="{cls}"><summary>{sum_}</summary><div>{im}<ul>{li}</ul></div></details>'
def BLOCK(key, shots):
    k=''.join(f'<li>{x}</li>' for x in key)
    return f'<div class="key"><b>一分鐘重點</b><ul>{k}</ul></div>'+(('<span class="lab">Slide 原文</span>'+''.join(shots)) if shots else '')
M={
"1.":BLOCK(["Syntax analysis = compiler 第 2 個 phase：input = tokens，output = parse／syntax tree。","語法用 CFG 描述；Lex 對應 lexical，yacc／bison 對應 syntax。"],[
 S("Slide 09-I p.6–8：Phases；2nd phase；if-then-else 例子",["L09a-p06","L09a-p07","L09a-p08"],["p.6：phases 圖（同 07 一樣）。p.7：表：lexical analysis（characters → tokens）vs syntax analysis（tokens → parse/syntax tree）。","p.8：<code>if x == y then 1 else 2 fi</code> → tokens IF ID == ID THEN NUM ELSE NUM FI → tree：IF-THEN-ELSE 下面 ==（ID、ID）、NUM、NUM。"])]),
"2.":BLOCK(["CFG G = (N, T, S, P)：nonterminals、terminals、start symbol S ∈ N、productions A → β（A ∈ N，β ∈ (N∪T)*）。","例：S → aSb | ab 生成 {aⁿbⁿ | n &gt; 0}——RE 做唔到（要數括號／配對），CFG ⇔ pushdown automata（有 stack）。","Language classification：regular ⊂ context-free ⊂ context-sensitive ⊂ recursively enumerable。","BNF（Misc 3）：<code>&lt;symbol&gt; ::= expression</code>，nonterminal 用 &lt;&gt; 包，terminal 唔會喺 ::= 左邊，字串常數用 \"\" 包。"],[
 S("Slide 09-I p.10–11：CFG 定義；Why not RE",["L09a-p10","L09a-p11"],["p.10：G = (N, T, S, P) 四部分 + 例子 S → aSb | ab。","p.11：(x + y) * z 括號要配對，RE 數唔到；L = {aⁿbⁿ} 唔係 regular 但係 context free。"]),
 S("Slide 09-I p.13、09-II p.6：Language classification；CFG 例子",["L09a-p13","L09b-p06"],["09-I p.13：四層同心圓，最入面 regular，然後 context-free、context-sensitive、recursively enumerable。","09-II p.6：(a) expr → expr op expr | (expr) | −expr | id；op → + | − | * | / | ^。(b) Pascal begin-end block 嘅 CFG。"]),
 S("Misc 3 p.13：Backus-Naur Form（BNF）",["M3-p13"],["BNF = 寫 CFG 嘅記法；&lt;symbol&gt; ::= __expression__，用 | 分隔。"])]),
"3.":BLOCK(["Derivation：由 start symbol 開始，每步將一個 nonterminal 換成佢嘅 production 右邊，直到全部係 terminal（sentence）。","⇒ 一步；⇒* 零步或以上；⇒⁺ 一步或以上。S ⇒* α（α 可含 nonterminal）= sentential form；冇 nonterminal = sentence。","Leftmost derivation：每步換最左嘅 nonterminal；rightmost 換最右。"],[
 S("Slide 09-II p.7、p.9–10：Derivations；例子；⇒*、⇒⁺",["L09b-p07","L09b-p09","L09b-p10"],["p.7：αAβ ⇒ αγβ 如果 A → γ；例 S ⇒ aSb ⇒ aabb。","p.9：S ⇒ E ⇒ E+E ⇒ E+E×E ⇒ E+id×E ⇒ id+id×E ⇒ id+id×id；每步兩個選擇：換邊個 nonterminal、用邊條 production。","p.10：⇒*、⇒⁺、sentential form、sentence、L(G)。"])]),
"4.":BLOCK(["Parse tree：root = start symbol；leaf = terminal 或 ε；內部節點 = nonterminal；A 嘅 children X₁…Xₙ ⇒ A → X₁…Xₙ 係 production。","一個 string 係 sentence ⇔ 佢有（至少一棵）parse tree；每棵 parse tree 對應唯一 leftmost／rightmost derivation。"],[
 S("Slide 09-II p.11、p.13：Parse tree 性質；完整程式嘅 parse tree",["L09b-p11","L09b-p13"],["p.11：四條性質 + S → aSb | ab 例子嘅樹（S → a S b，中間 S → a b）。","p.13：Sketch of a parse tree for a complete program。"]),
 S("Slide 09-I p.16：Leftmost derivation 例子",["L09a-p16"],["E → E+E | E*E | (E) | −E | id；−(id+id)：E ⇒ −E ⇒ −(E) ⇒ −(E+E) ⇒ −(id+E) ⇒ −(id+id)（2017 Q8 原題）。"])]),
"5.":BLOCK(["Ambiguous：某個 sentence 有多過一棵 parse tree（例 E → E+E | E*E | id，id+id*id 有兩棵）。","冇算法可以判斷任意 grammar 係咪 ambiguous；有啲 language inherently ambiguous。","消除方法（<b>Lab12 指定要識</b>）：用 precedence 同 associativity：每個 precedence level 一個 nonterminal，低 precedence 喺樹高層；left recursion ⇒ left associative，right recursion ⇒ right associative。","Dangling-else：else 配最近未配嘅 then ⇒ matched_stmt／unmatched_stmt。"],[
 S("Slide 09-I p.18、09-II p.15：Ambiguous；點解唔一定消除到",["L09a-p18","L09b-p15"],["09-I p.18：id+id*id 兩棵樹（左：+ 喺頂；右：* 喺頂）。","09-II p.15：冇算法判斷 ambiguity；inherently ambiguous；用 disambiguating rules 丟走唔要嘅 tree（expression 用 precedence、associativity）。"]),
 S("Slide 09-II p.17、p.19：Dangling-else 兩棵樹；消除",["L09b-p17","L09b-p19"],["p.17：if E1 then if E2 then S1 else S2：else 可以屬內層（紅）或外層（綠）。","p.19：stmt → matched_stmt | unmatched_stmt；matched_stmt → if expr then matched_stmt else matched_stmt | other；unmatched_stmt → if expr then stmt | if expr then matched_stmt else unmatched_stmt。"]),
 S("Slide 09-II p.20、p.22：id*id+id*id 三棵樹；用 precedence 消除",["L09b-p20","L09b-p22"],["p.20：同一句有 3 棵 parse tree。","p.22：E → E + T | E − T | T；T → T * F | T / F | F；F → P | P ^ F；P → ID | NUM | (E)。1+2+3+4^5^6 嘅樹：+ 喺高層、^ 喺低層且向右生（right assoc）。"])]),
"6.":BLOCK(["Universal（Earley，咩 grammar 都得但極慢）、top-down（由 root 向 leaf，preorder，leftmost derivation）、bottom-up（由 leaf 向 root，shift-reduce，reverse rightmost）。","Top-down 要：unambiguous、冇 left recursion、冇 left factoring。Bottom-up 適用更廣但仍然要 unambiguous；Yacc 用 bottom-up。"],[
 S("Slide 09-I p.19–21：Parsing methods；top-down；bottom-up",["L09a-p19","L09a-p20","L09a-p21"],["p.19：三種方法。p.20：top-down 限制 + left recursion（A ⇒⁺ Aα）同 left factoring（A → αβ₁ | αβ₂）定義。p.21：shift symbols onto stack；reduce when handle is identified。"])]),
"7.":BLOCK(["每個 nonterminal 一個 procedure；成功就做 action（建 tree node），失敗就 backtrack（還原再試第二條 production）。","例：S → cAd，A → ab | a：S() 睇 'c'，call A()，A 先試 ab，唔得就退返試 a。"],[
 S("Slide 09-III p.7–8：Naïve recursive descent；pseudo code",["L09c-p07","L09c-p08"],["p.7：one procedure for each nonterminal；on failure, backtrack。","p.8：boolean S(tree, input)／A(tree, input)：clone input、lookahead、advance、construct_tree、commit。"])]),
"8.":BLOCK(["Left recursive：A ⇒⁺ Aα；top-down parser 會無限 loop（未食 input 又展開 A）。","Direct：A → Aα | β ⇒ A → βA'，A' → αA' | ε。多條：A → Aα₁|…|Aαₘ|β₁|…|βₙ ⇒ A → β₁A'|…|βₙA'，A' → α₁A'|…|αₘA'|ε。","Indirect（S → Aa | b，A → Ac | Sd | ε）要用 p.13 算法（先排次序、代入、再消 direct）。"],[
 S("Slide 09-III p.9、p.11：Left recursion；消除例子",["L09c-p09","L09c-p11"],["p.9：定義 + E → E+T | E−T | T 例子；會令 parser infinite loop。","p.11：A → Ab | c ⇒ A → cA'，A' → bA' | ε；例子 E → E+T | T 變 E → TE'，E' → +TE' | ε；T → T*F | F 變 T → FT'，T' → *FT' | ε。"]),
 S("Slide 09-III p.12–13：一般方法；indirect 算法",["L09c-p12","L09c-p13"],["p.12：group 晒 A → Aαᵢ 同 βⱼ 再換；呢招消唔到 indirect。","p.13：先消 cycles 同 ε-productions；排 A₁…Aₙ；對每個 i、j &lt; i 將 Aᵢ → Aⱼγ 代入；再消 Aᵢ 嘅 direct left recursion。"])]),
"9.":BLOCK(["A → αβ₁ | αβ₂ | … | γ（α ≠ ε）⇒ A → αA' | γ，A' → β₁ | β₂ | …","目的：減少 nondeterminism，令一個 lookahead 就揀到 production，唔使 backtrack。","例：S → if E then S | if E then S else S | others ⇒ S → if E then S S' | others，S' → else S | ε。"],[
 S("Slide 09-III p.14、p.16：Left factoring；if-then-else 例子",["L09c-p14","L09c-p16"],["p.14：backtracking 代價大；left factoring 定義同改寫規則。","p.16：改寫結果 S → if E then S S' | others；S' → else S | ε。"])]),
"10.":BLOCK(["FIRST(α) = α 可以推出嘅 string 嘅第一個 terminal；α ⇒* ε 就加 ε。","X 係 terminal ⇒ FIRST(X) = {X}；X → Y₁…Yₖ：加 FIRST(Y₁)−ε，Y₁ 可空就再加 FIRST(Y₂)…；全部可空先加 ε；X → ε 加 ε。","G_algo：FIRST(E) = FIRST(T) = FIRST(F) = {(, id}；FIRST(E') = {+, ε}；FIRST(T') = {*, ε}。"],[
 S("Slide 09-III p.18–20：FIRST／FOLLOW 定義；FIRST 算法",["L09c-p18","L09c-p19","L09c-p20"],["p.18：FIRST(α) = {a | α ⇒* aβ}；FOLLOW(A) = 可以緊跟 A 嘅 terminal，A 可以喺最右就加 $。","p.19：FIRST(X) 三條規則。p.20：FIRST(X₁X₂…Xₙ) 逐個加，全部含 ε 先加 ε。"]),
 S("Slide 09-III p.22：G_algo 嘅 FIRST",["L09c-p22"],["E → TE'、E' → +TE' | ε、T → FT'、T' → *FT' | ε、F → (E) | id；FIRST 結果如上。"])]),
"11.":BLOCK(["① $ ∈ FOLLOW(S)。② A → αBβ ⇒ FIRST(β) − ε ⊆ FOLLOW(B)。③ A → αB，或者 A → αBβ 而 ε ∈ FIRST(β) ⇒ FOLLOW(A) ⊆ FOLLOW(B)。","FOLLOW 永遠冇 ε。G_algo：FOLLOW(E) = FOLLOW(E') = {), $}；FOLLOW(T) = FOLLOW(T') = {+, ), $}；FOLLOW(F) = {+, *, ), $}。"],[
 S("Slide 09-III p.23、p.25：FOLLOW 算法；G_algo 嘅 FOLLOW",["L09c-p23","L09c-p25"],["p.23：三條規則，重複直到冇嘢加。","p.25：FOLLOW 結果如上。"])]),
"12.":BLOCK(["LL(1) = Left-to-right、Leftmost derivation、1 lookahead。條件：A → α | β：① 冇 terminal a 兩邊都可以開頭；② 最多一邊可以推出 ε；③ β ⇒* ε 就 α 唔可以以 FOLLOW(A) 入面嘅 terminal 開頭。","Table M：每條 A → α：FIRST(α) 每個 terminal a ⇒ M[A, a]；ε ∈ FIRST(α) ⇒ FOLLOW(A) 每個 b（包括 $）⇒ M[A, b]；空格 = error。任何一格有兩條 ⇒ 唔係 LL(1)。"],[
 S("Slide 09-III p.26–27：LL(1) 定義；建 table 算法",["L09c-p26","L09c-p27"],["p.26：三個條件。p.27：兩條規則 + 空格 = error。"]),
 S("Slide 09-III p.29：G_algo 嘅 parsing table",["L09c-p29"],["行 E、E'、T、T'、F；列 id、+、*、(、)、$。例：M[E, id] = M[E, (] = E → TE'；M[E', +] = E' → +TE'；M[E', )] = M[E', $] = E' → ε；M[T', +] = T' → ε；M[T', *] = T' → *FT'；M[F, (] = F → (E)；M[F, id] = F → id。"])]),
"13.":BLOCK(["Configuration：input buffer w$、stack（S 喺 $ 上面）、table M。","Loop：X = stack 頂、a = ip 指住嘅 terminal。X == a ⇒ pop + advance；X 係 terminal 但 ≠ a ⇒ error；M[X, a] 空 ⇒ error；M[X, a] = X → Y₁…Yₖ ⇒ output、pop、<b>倒轉</b> push Yₖ…Y₁（Y₁ 喺頂）。X == $ 就停。"],[
 S("Slide 09-III p.30–32：Tabular predictive parser；算法；例子",["L09c-p30","L09c-p31","L09c-p32"],["p.30：Input buffer（a + b $）、Stack（X Y Z $）、Predictive Parsing Program、Parsing Table M、OUTPUT。","p.31：完整 pseudo code（while X ≠ $ …）。p.32：用 G_algo table parse id + id * id$（2025 C.3 就係同一個 table）。"])]),
"14.":BLOCK(["Bottom-up：shift 入 stack，見到 handle（某 production 右邊）就 reduce 做左邊；係 reverse rightmost derivation。","Slides 只有 09-I p.21 一頁介紹；2024 Q7／Q8／Q13 由另一位老師出 ⇒ 識認級。"],[]),
}
p=pathlib.Path('parts/P6-L9.html'); s=p.read_text()
for k,blk in M.items():
    m=re.search(r'<h3>'+re.escape(k)+r' ',s)
    if not m: print('no card',k); continue
    end=s.find('<div class="concept"',m.end()); end=len(s) if end<0 else end
    seg=s[m.end():end]
    for anchor in ['<span class="lab why">','<span class="lab pic">','<span class="lab eg">','<span class="lab trap">']:
        i=seg.find(anchor)
        if i>=0: break
    s=s[:m.end()+i]+blk+s[m.end()+i:]
def P(sm,imgs,pts=None): return S(sm,imgs,pts or [],'shot paper')
ins={
'<h3>Step 1：FIRST</h3>':P('原卷：2025 C.2（Page 12–14 of 45）',['pp-c25-10','pp-c25-11','pp-c25-12'],['C.2.1：15 格 FIRST（6 個 nonterminal + 9 條 RHS），每格 0.5。C.2.2：6 格 FOLLOW。C.2.3：照指定格式畫 table（6 分）。'])+'<div class="k3"><b>🔑 記呢幾點就夠</b>FIRST：L 同 I 一定先由 S（&lt;）同 A（id）傳上去；L 可空 ⇒ FIRST(X) = FIRST(L/) 要加 / ｜ FOLLOW(L) = {/}；FOLLOW(I) = FIRST(L) − ε ∪ FOLLOW(L) ｜ table：L → ε 填喺 FOLLOW(L) 嘅格。</div>',
'<div class="practice"><span class="src">2025 C.3 · 12.5 分 · 09-III p.27–32</span>':P('原卷：2025 C.3（Page 14–15 of 45）',['pp-c25-12','pp-c25-13'],['表格欄位：Matched｜Stack｜Input Buffer｜ip｜X｜Production rule｜Parse tree；第一行已經俾咗。']),
'<div class="practice"><span class="src">2023 Q9 · 30 分</span>':P('原卷：2023 Q7、Q8、Q9（p.8）',['pp-d23-8'],['Q7（left factoring）答案喺第二部分卡 9 例子；Q8 喺 P5。']),
'<div class="practice"><span class="src">2024 Q14 · 30 分</span>':P('原卷：2024 Q13、Q14（p.13）',['pp-d24-13']),
'<div class="practice"><span class="src">2017s1 Q6 · 25 分</span>':P('原卷：2017s1 Q5、Q6（p.7）',['pp-d17s1-7']),
'<div class="practice"><span class="src">2018 Q6 · 20 分</span>':P('原卷：2018 Q5、Q6（p.2 of 2）',['pp-d18-3']),
'<div class="practice"><span class="src">2017 Q8 · 15 分</span>':P('原卷：2017 Q6–Q8（p.2 of 2）',['pp-d17-3'],['Q7：CFG for a^(3n+1) b^(3n)（答案喺第二部分）；Q6 喺 P5。']),
}
for a,b in ins.items():
    if a not in s: print('missing',a[:40]); continue
    if a.startswith('<div'): s=s.replace(a,a+b,1)
    else: s=s.replace(a,b+a,1)
eng={
'S1. 點樣證明一個 grammar 係 ambiguous？':'<div class="full"><b>完整英文答案</b><p>A grammar is ambiguous if some sentence has more than one parse tree (equivalently, more than one leftmost or rightmost derivation). To prove it, give one sentence and two different parse trees (or two different leftmost derivations) for it. For example, with E → E + E | E * E | id, the sentence id + id * id has one tree with + at the root and another with * at the root. In general no algorithm can decide whether an arbitrary grammar is ambiguous.</p></div><div class="mark"><b>評分重點</b>定義 + 一個例句 + 兩棵樹／兩個 leftmost derivation。出處 09-I p.18、09-II p.14–15。</div>',
'S2. 點解 top-down parser 要消除 left recursion 同做 left factoring？':'<div class="full"><b>完整英文答案</b><p>With left recursion (A ⇒⁺ Aα) a top-down parser may expand A again without consuming any input, causing an infinite loop. Left factoring removes common prefixes (A → αβ₁ | αβ₂) so that the parser can choose the correct production by looking at one lookahead symbol instead of guessing and backtracking, which is costly because semantic actions must be undone. Both transformations are needed to obtain an LL(1) grammar for predictive parsing.</p></div><div class="mark"><b>評分重點</b>infinite loop + nondeterminism／backtracking + LL(1)。出處 09-III p.9、p.14。</div>',
'S3. 解釋 FIRST 同 FOLLOW 喺 parsing table 嘅作用。':'<div class="full"><b>完整英文答案</b><p>FIRST(α) is the set of terminals that begin strings derived from α (plus ε if α ⇒* ε). FOLLOW(A) is the set of terminals that can appear immediately to the right of A in some sentential form (plus $ if A can be rightmost). For each production A → α, the parser puts A → α in M[A, a] for every terminal a in FIRST(α); if ε ∈ FIRST(α), it also puts A → α in M[A, b] for every b in FOLLOW(A), including $. Thus FIRST tells which production to use when the lookahead can start α, and FOLLOW tells when to use an ε-production. If any entry gets two productions, the grammar is not LL(1).</p></div><div class="mark"><b>評分重點</b>兩個定義 + 兩條填表規則 + 衝突 ⇒ 唔係 LL(1)。出處 09-III p.18、p.27。</div>',
'S4. Top-down 同 bottom-up parsing 嘅分別？':'<div class="full"><b>完整英文答案</b><p>Top-down parsing starts at the root (start symbol) and builds the parse tree towards the leaves in preorder, following a leftmost derivation; it can be written by hand (recursive descent, predictive LL(1)) but requires an unambiguous grammar without left recursion and left factors. Bottom-up parsing starts at the leaves and builds towards the root by shifting input symbols onto a stack and reducing handles, i.e., a rightmost derivation in reverse; it works for a broader class of grammars (still unambiguous) and is used by parser generators such as Yacc.</p></div><div class="mark"><b>評分重點</b>方向 + derivation + 適用範圍 + 例子。出處 09-I p.19–21。</div>',
}
for k,v in eng.items():
    i=s.find(k)
    if i<0: print('no short',k); continue
    j=s.find('</div></details>',i); s=s[:j]+v+s[j:]
# Lab12 drill: ambiguity elimination
drill='''<div class="practice"><span class="src">Drill 7 · Lab12 預告（消除 ambiguity：precedence + associativity）</span>
<p>E → E + E | E * E | E ^ E | ( E ) | id。要求：^ 最高且 right-associative；* 次之；+ 最低；+、* left-associative。寫一個等價嘅 unambiguous grammar，並畫 id + id * id ^ id ^ id 嘅 parse tree 結構。</p>
<details class="ans"><summary>睇答案</summary><div>
<div class="k3"><b>🔑</b>一個 precedence 一個 nonterminal；低嘅喺上面；left assoc 用 left recursion，right assoc 用 right recursion。</div>
<div class="full"><b>Answer</b><pre><code>E → E + T | T          (+ lowest, left-assoc)
T → T * F | F          (* middle, left-assoc)
F → P ^ F | P          (^ highest, right-assoc)
P → ( E ) | id</code></pre>
<p>For id + id * id ^ id ^ id: E → E + T at the root; the right T → T * F; that F → P ^ F with the inner F → P ^ F, i.e., id + (id * (id ^ (id ^ id))).</p></div>
<div class="mark"><b>評分重點</b>層數同次序啱；^ 用 right recursion（F → P ^ F）；同 slide 09-II p.22 一模一樣嘅做法。注意：如果要做 LL(1)，之後仲要消 E、T 嘅 left recursion 同 F 嘅 left factoring。</div></div></details></div>
'''
s=s.replace('<h2 id="fill">',drill+'<h2 id="fill">',1)
p.write_text(s); print('ok')
