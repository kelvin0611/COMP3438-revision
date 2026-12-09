from mcqlib import *
import json,pathlib
tf=[
TF("L9","The input of syntax analysis is a stream of tokens and its output is a parse tree.",True,"09-I p.7 表。","—","—","tokens、parse tree","同 lexical 調轉。","Phase input/output 表。"),
TF("L9","Every regular language can also be described by a CFG.",True,"09-I p.14：RE 描述到嘅 CFG 都得（NFA → CFG 轉換）。","—","反過來唔得（aⁿbⁿ）。","regular ⊂ context-free","方向。","寫 NFA → CFG 四條規則。"),
TF("L9","A grammar is ambiguous if some sentence has two different leftmost derivations.",True,"兩棵 parse tree ⇔ 兩個 leftmost derivation。","—","—","ambiguity、parse tree","以為兩個 derivation（一個 leftmost 一個 rightmost）就係 ambiguous。","畫兩棵樹證明。"),
TF("L9","There is an algorithm that decides whether any given CFG is ambiguous.",False,"09-II p.15：no algorithm exists。","—","—","undecidable、inherently ambiguous","—","講兩個原因點解唔一定消除到。"),
TF("L9","To make an operator right-associative in an expression grammar, use right recursion.",True,"09-II p.21：left recursion ⇒ left assoc，right recursion ⇒ right assoc。","—","—","associativity","調轉。","Lab12 drill：F → P ^ F。"),
TF("L9","Lower-precedence operators appear higher in the parse tree.",True,"09-II p.21：Lower precedence level – higher in the parse tree。","—","—","precedence levels","—","每 level 一個 nonterminal。"),
TF("L9","Left factoring removes left recursion.",False,"Left factoring 處理共同開頭；left recursion 要另外用 A → βA' 消除。","—","—","left factoring vs left recursion","兩個撈亂。","分別寫兩個轉換規則。"),
TF("L9","FOLLOW sets may contain ε.",False,"FOLLOW 只有 terminal 同 $，冇 ε。","—","—","FOLLOW、$","寫 ε 入 FOLLOW 會扣分。","FOLLOW 三條規則。"),
TF("L9","If a parsing table entry contains two productions, the grammar is not LL(1).",True,"LL(1) 條件被違反（2023 Q9：M[S,d]、M[B,d] 衝突）。","—","—","conflict、LL(1)","—","指出邊格衝突。"),
TF("L9","In table-driven predictive parsing, the right-hand side Y1…Yk is pushed so that Y1 ends up on top of the stack.",True,"09-III p.31：push Yk…Y1，Y1 on top。","—","—","reverse push","順序 push 會錯。","2025 C.3 trace。"),
]
pathlib.Path('gen/p6_tf.json').write_text(json.dumps(tf,ensure_ascii=False).replace('</','<\\/'))
p=pathlib.Path('parts/P6-L9.html'); s=p.read_text()
s=s.replace('<h2 id="mcq">七、MCQ</h2>','<h2 id="mcq">七、T/F + MC</h2>\n<h3>True／False（10 題，新格式解釋）</h3>\n<div class="mcq" data-set="TF"><script type="application/json">{{INC:gen/p6_tf.json}}</script></div>\n<h3>Multiple choice</h3>',1)
s=s.replace('<a href="#mcq">七、MCQ</a>','<a href="#mcq">七、T/F + MC</a>')
p.write_text(s); print('ok')
