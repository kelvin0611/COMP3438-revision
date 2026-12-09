import math, pathlib
R=17
def _esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def fa(name,nodes,edges,start,accept,w,h,cap=None,hl=(),lab=None,maxw=None):
    """nodes {id:(x,y)}, edges [(u,v,label,bend)] bend: 0 straight, +/-n curve; u==v self loop (bend = 'up'/'down')"""
    mid=f"m{name}"
    o=[f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{_esc(cap or name)}" style="max-width:{maxw or w}px">',
       f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#15202B"/></marker></defs>']
    for (u,v,l,b) in edges:
        x1,y1=nodes[u];x2,y2=nodes[v]
        if u==v:
            up = (b!='down'); s=-1 if up else 1
            a1=(x1-9,y1+s*R*0.8); a2=(x1+9,y1+s*R*0.8)
            c1=(x1-30,y1+s*62); c2=(x1+30,y1+s*62)
            o.append(f'<path d="M{a1[0]:.1f} {a1[1]:.1f} C{c1[0]} {c1[1]} {c2[0]} {c2[1]} {a2[0]:.1f} {a2[1]:.1f}" class="arr" marker-end="url(#{mid})"/>')
            o.append(f'<text x="{x1}" y="{y1+s*52+(10 if not up else -2)}" text-anchor="middle" font-size="13">{_esc(l)}</text>')
            continue
        dx,dy=x2-x1,y2-y1;d=math.hypot(dx,dy);ux,uy=dx/d,dy/d;nx,ny=-uy,ux
        if not b:
            sx,sy=x1+ux*R,y1+uy*R;ex,ey=x2-ux*(R+1),y2-uy*(R+1)
            o.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" class="arr" marker-end="url(#{mid})"/>')
            lx,ly=(x1+x2)/2+nx*12,(y1+y2)/2+ny*12+4
        else:
            mx,my=(x1+x2)/2+nx*b,(y1+y2)/2+ny*b
            # start/end points on circle toward control point
            def edge(px,py,qx,qy,r):
                ddx,ddy=qx-px,qy-py;dd=math.hypot(ddx,ddy);return px+ddx/dd*r,py+ddy/dd*r
            sx,sy=edge(x1,y1,mx,my,R);ex,ey=edge(x2,y2,mx,my,R+1)
            o.append(f'<path d="M{sx:.1f} {sy:.1f} Q{mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}" class="arr" marker-end="url(#{mid})"/>')
            lx,ly=(x1+x2)/2+nx*(b/2+ (9 if b>0 else -9)),(y1+y2)/2+ny*(b/2+(9 if b>0 else -9))+4
        o.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="13">{_esc(l)}</text>')
    if start is not None:
      sx,sy=nodes[start]
      o.append(f'<line x1="{sx-R-30}" y1="{sy}" x2="{sx-R-1}" y2="{sy}" class="arr" marker-end="url(#{mid})"/><text x="{sx-R-32}" y="{sy-6}" font-size="11" class="small">start</text>')
    for n,(x,y) in nodes.items():
        cls='hl' if n in hl else 'bx'
        o.append(f'<circle cx="{x}" cy="{y}" r="{R}" class="{cls}"/>')
        if n in accept: o.append(f'<circle cx="{x}" cy="{y}" r="{R-4}" class="ln"/>')
        t=(lab or {}).get(n,str(n))
        o.append(f'<text x="{x}" y="{y+4.5}" text-anchor="middle" font-size="{12 if len(t)<4 else 10}" font-weight="600">{_esc(t)}</text>')
    o.append('</svg>')
    svg='\n'.join(o)
    fig=f'<figure class="fig"><div class="scroll">{svg}</div>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
    pathlib.Path('svg',name+'.svg').write_text(fig)
E='ε'
# 2025 C1.2 NFA
fa('nfa25',{1:(60,150),2:(140,100),3:(140,210),4:(240,100),5:(240,210),6:(330,150)},
   [(1,2,E,0),(1,3,E,0),(2,4,'a',0),(2,5,'a',0),(3,3,'a','down'),(3,5,'b',0),(4,4,'b','up'),(4,6,E,0),(5,6,E,0),(6,1,E,230)],1,[6],380,290,'2025 C.1.2 嘅 NFA（重畫）：6 → 1 有一條 ε 返轉頭')
fa('dfa25',{'A':(70,130),'B':(230,75),'C':(230,185)},
   [('A','B','a',0),('A','C','b',0),('B','B','a,b','up'),('C','B','a',-18),('C','C','b','down')],'A',['B','C'],330,270,'2025 C.1.2 結果 DFA：A={1,2,3}、B={1,…,6}、C={1,2,3,5,6}；B、C 有 6 ⇒ accepting',hl=('A',))
# 2017 Q6 DFA
fa('dfa17',{'A':(70,135),'B':(230,80),'C':(230,190)},
   [('A','B','a',0),('A','C','b',0),('B','B','a','up'),('B','C','b',18),('C','B','a',18),('C','C','b','down')],'A',['B'],330,275,'2017 Q6 結果 DFA（(a|b)*a）：只有 B 含 8 ⇒ accepting')
# 2023 Q8
fa('nfa23',{0:(60,120),1:(190,75),2:(190,165)},[(0,1,'a',0),(1,1,'b','up'),(0,2,'a',0)],0,[1,2],280,200,'2023 Q8(a)：冇 ε 嘅 NFA（上面 ab*，下面 a）')
fa('dfa23',{'A':(60,90),'B':(180,90),'C':(300,90)},[('A','B','a',0),('B','C','b',0),('C','C','b','up')],'A',['B','C'],360,125,'2023 Q8(b)：A={0}、B={1,2}、C={1}')
# 2024 Q9 (aa)*b
fa('nfa24q9',{0:(60,60),1:(170,60),2:(170,150)},[(0,1,'a',-24),(1,0,'a',-24),(0,2,'b',0)],0,[2],230,190,'2024 Q9：(aa)*b，0↔1 數 a 嘅奇偶，偶數（0）先可以食 b')
# 2024 Q10 p(p*qp*qp*)*
fa('nfa24q10',{0:(50,100),1:(150,100),2:(270,100)},[(0,1,'p',0),(1,1,'p','up'),(1,2,'q',-26),(2,2,'p','up'),(2,1,'q',-26)],0,[1],320,150,'2024 Q10：p 之後，q 嘅數目要係偶數（1↔2 數 q 嘅奇偶），p 隨便插')
# 2024 Q11 result
# 2017 Q5 (a|b)*abab*
fa('nfa17q5',{0:(60,95),1:(160,95),2:(260,95),3:(360,95)},[(0,0,'a,b','up'),(0,1,'a',0),(1,2,'b',0),(2,3,'a',0),(3,3,'b','up')],0,[3],410,130,'2017 Q5：(a|b)*abab* = (a|b)* · a · b · a · b*（* 只管最後個 b）')
# 2017s1 Q4 NFA + DFA
fa('nfa17s1',{0:(60,95),1:(150,95),2:(240,95),3:(330,95),4:(420,95)},[(0,1,'b',0),(1,1,'a,b','up'),(1,2,'b',0),(2,3,'a',0),(3,4,'b',0)],0,[4],460,130,'2017s1 Q4(i)：b(a|b)*bab 嘅 NFA（簡化版）')
fa('dfa17s1',{'A':(60,110),'B':(160,110),'C':(270,110),'D':(380,110),'E':(490,110)},
   [('A','B','b',0),('B','B','a','up'),('B','C','b',0),('C','C','b','up'),('C','D','a',0),('D','B','a',-70),('D','E','b',22),('E','D','a',22),('E','C','b',90)],
   'A',['E'],540,240,'2017s1 Q4(ii)：DFA（A={0}、B={1}、C={1,2}、D={1,3}、E={1,2,4}）；A 讀 a = ∅')
# 2018 Q5
fa('nfa18',{0:(60,95),1:(180,95)},[(0,1,'a,b',0),(1,1,'a,b','up')],0,[1],250,130,'2018 Q5：(a|b)+ —— 至少一個字母')
# slide ab* dfa
fa('dfaabstar',{0:(70,95),1:(190,95)},[(0,1,'a',0),(1,1,'b','up')],0,[1],260,130,'Misc 3 p.27：認 ab* 嘅 DFA（dfa.c 就係模擬佢）')
# 00*|11* example
fa('dfa0011',{'T1':(60,140),'T2':(190,80),'T3':(190,200),'D':(330,140)},[('T1','T2','0',0),('T1','T3','1',0),('T2','T2','0','up'),('T3','T3','1','down'),('T2','D','1',0),('T3','D','0',0),('D','D','0,1','up')],'T1',['T2','T3'],390,290,'08-III p.32：00*|11* 轉出嚟嘅 DFA；DUMP = dead state',lab={'D':'DUMP'})

# lecture simplified rules (08-III p.22)
fa('ruleAB',{'i':(40,40),'k':(140,40),'j':(240,40)},[('i','k','A',0),('k','j','B',0)],None,[],280,75,None,maxw=280)
fa('ruleAorB',{'i':(40,55),'j':(220,55)},[('i','j','A',-40),('i','j','B',40)],None,[],260,110,None,maxw=260)
fa('ruleAstar',{'i':(40,95),'k':(140,95),'j':(240,95)},[('i','k',E,0),('k','k','A','up'),('k','j',E,0)],None,[],280,125,None,maxw=280)
# Thompson basic pieces
fa('thA',{'i':(60,45),'f':(170,45)},[('i','f','a',0)],'i',['f'],210,80,None,maxw=210)
fa('thEps',{'i':(60,45),'f':(170,45)},[('i','f',E,0)],'i',['f'],210,80,None,maxw=210)
fa('thOr',{'i':(60,100),'2':(150,45),'3':(240,45),'4':(150,155),'5':(240,155),'f':(330,100)},[('i','2',E,0),('2','3','a',0),('3','f',E,0),('i','4',E,0),('4','5','b',0),('5','f',E,0)],'i',['f'],370,195,'Thompson：a|b —— 開兩條 ε 路，再用 ε 匯合',maxw=370)
fa('thStar',{'i':(60,80),'1':(150,80),'2':(250,80),'f':(340,80)},[('i','1',E,0),('1','2','a',0),('2','f',E,0),('2','1',E,50),('i','f',E,110)],'i',['f'],380,200,'Thompson：a* —— 2→1 嘅 ε 俾佢重複，i→f 嘅 ε 俾佢做 0 次',maxw=380)
fa('thCat',{'1':(60,45),'2':(160,45),'3':(260,45)},[('1','2','a',0),('2','3','b',0)],'1',['3'],300,80,'Thompson：ab —— 前一個嘅 accepting 同後一個嘅 start 合併',maxw=300)
# eps removal tiny example
fa('epsBefore',{0:(60,60),1:(170,60),2:(280,60)},[(0,1,E,0),(1,2,'a',0)],0,[2],320,100,'去 ε 之前：0 要行 ε 先到 1',maxw=320)
fa('epsAfter',{0:(60,60),1:(170,60),2:(280,60)},[(0,2,'a',-46),(1,2,'a',0)],0,[2],320,110,'去 ε 之後：0 直接用 a 去 2（因為 ε-closure(0) = {0,1}）',maxw=320)
# 00*|11* NFA (slide p15)
fa('nfa0011',{1:(60,140),2:(160,85),3:(160,195),4:(270,85),5:(270,195)},[(1,2,E,0),(1,3,E,0),(2,4,'0',0),(4,4,'0','up'),(3,5,'1',0),(5,5,'1','down')],1,[4,5],320,265,'08-III p.15：NFA accepting 00*|11*（1 用 ε 分兩條路）')
print('ok')
fa('nfaD3',{0:(60,150),1:(170,80),2:(290,80),3:(170,220),4:(290,220)},[(0,1,E,0),(0,3,E,0),(1,2,'a',0),(2,0,E,-60),(3,4,'b',0),(4,4,'a','down'),(4,0,E,60)],0,[4],340,300,'Drill 3 嘅 NFA：2→0、4→0 都有 ε 返轉頭')
fa('dfaD3',{'A':(60,140),'B':(190,60),'C':(190,220),'D':(330,140)},[('A','B','a',0),('A','C','b',0),('B','B','a','up'),('B','C','b',-16),('C','D','a',0),('C','C','b','down'),('D','D','a','up'),('D','C','b',20)],'A',['C','D'],390,300,'Drill 3 結果 DFA：C、D 含 4 ⇒ accepting')
print('ok2')
