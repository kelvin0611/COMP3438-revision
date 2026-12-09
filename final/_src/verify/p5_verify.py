import itertools, re, sys
sys.path.insert(0,'.')
from nfa import subset, remove_eps
E='ε'
print("== 2025 C.1.2"); subset([(1,E,2),(1,E,3),(2,'a',4),(2,'a',5),(3,'a',3),(3,'b',5),(4,'b',4),(4,E,6),(5,E,6),(6,E,1)],1,[6],'ab')
print("== 2017 Q6 (a|b)*a Thompson"); subset([(0,E,1),(0,E,7),(1,E,2),(1,E,4),(2,'a',3),(4,'b',5),(3,E,6),(5,E,6),(6,E,1),(6,E,7),(7,'a',8)],0,[8],'ab')
print("== slide 08c p32 00*|11*"); subset([(1,E,2),(1,E,3),(2,'0',4),(4,'0',4),(3,'1',5),(5,'1',5)],1,[4,5],'01')
print("== slide 08c p35 (a|b)*abb Thompson"); subset([(0,E,1),(0,E,7),(1,E,2),(1,E,4),(2,'a',3),(4,'b',5),(3,E,6),(5,E,6),(6,E,1),(6,E,7),(7,'a',8),(8,'b',9),(9,'b',10)],0,[10],'ab')
print("== slide 08c p24 (ab)*(a*|b*)(ba)*"); subset([(0,E,1),(1,'a',2),(2,'b',1),(1,E,3),(3,E,4),(4,'a',4),(4,E,6),(3,E,5),(5,'b',5),(5,E,6),(6,E,7),(7,'b',8),(8,'a',7),(7,E,9)],0,[9],'ab')
print("== 2017s1 Q4 b(a|b)*bab (lecture rules)"); subset([(0,'b',1),(1,E,2),(2,'a',2),(2,'b',2),(2,E,3),(3,'b',4),(4,'a',5),(5,'b',6)],0,[6],'ab')
print("== 2018 Q5 (a|b)+  : 0-a->1,0-b->1,1-a->1,1-b->1 via (a|b)(a|b)*"); subset([(0,'a',1),(0,'b',1),(1,E,2),(2,'a',2),(2,'b',2),(2,E,3)],0,[3],'ab')
print("== 2023 Q8 ab*+a (no eps NFA)"); subset([(0,'a',1),(1,'b',1),(0,'a',2)],0,[1,2],'ab')
print("== 2024 Q11 eps removal"); remove_eps([('q0','0','q0'),('q0',E,'q1'),('q0','1','q2'),('q1',E,'q2'),('q2','1','q1'),('q1','0','q4'),('q4','1','q4'),('q4','0','q3'),('q2',E,'q3'),('q3','0','q2'),('q3','1','q3')],['q0','q1','q2','q3','q4'],'q0',['q3'],'01')
# ---- RE brute force
def strings(alpha,n):
    for k in range(n+1):
        for t in itertools.product(alpha,repeat=k): yield ''.join(t)
def check(name,rx,pred,alpha,n=9):
    r=re.compile(rx); bad=[s for s in strings(alpha,n) if bool(r.fullmatch(s))!=pred(s)]
    print(name, 'OK' if not bad else 'FAIL '+str(bad[:5]))
check('2025 C1.1 (+|-|ε)(0|1(0|1)*)', r'[+-]?(0|1[01]*)', lambda s: bool(re.fullmatch(r'[+-]?(0|1[01]*)',s)), '+-01',7)
check('2023 Q5 b*(ab*ab*)*', r'b*(ab*ab*)*', lambda s: s.count('a')%2==0,'ab')
check('2023 Q5 alt (b*ab*a)*b*', r'(b*ab*a)*b*', lambda s: s.count('a')%2==0,'ab')
check('2017 Q4(1) aab|aa(a|b)*ab', r'aab|aa(a|b)*ab', lambda s: s.startswith('aa') and s.endswith('ab'),'ab')
check('2017 Q4(1) WRONG aa(a|b)*ab', r'aa(a|b)*ab', lambda s: s.startswith('aa') and s.endswith('ab'),'ab')
check('2017 Q4(2) a*ba*ba*ba*', r'a*ba*ba*ba*', lambda s: s.count('b')==3,'ab')
check('2024 Q9 (aa)*b', r'(aa)*b', lambda s: bool(re.fullmatch(r'(aa)*b',s)),'ab')
# 2018 Q4 exactly one aabb over abcd
X='[bcd]'; R1='(aa*ba)*'
cyc=f'({X}|a{R1}({X}|aa*[cd]|aa*b[cd]))'
end=f'(a{R1}(aa*b|aa*)?)?'
N=f'{cyc}*{end}'
check('2018 Q4(1) N aabb N', f'{N}aabb{N}', lambda s: s.count('aabb')==1 and len([i for i in range(len(s)) if s.startswith('aabb',i)])==1,'abcd',8)
check('2018 Q4 N = no aabb', N, lambda s: 'aabb' not in s,'abcd',8)
check('2018 Q4(2) (a|b|c|d)*aabb(a|b|c|d)*', r'[abcd]*aabb[abcd]*', lambda s:'aabb' in s,'abcd',7)
print('N =',N)
