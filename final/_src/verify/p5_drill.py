import itertools,re
from nfa import subset, remove_eps
E='ε'
def strings(alpha,n):
    for k in range(n+1):
        for t in itertools.product(alpha,repeat=k): yield ''.join(t)
def check(name,rx,pred,alpha,n=10):
    r=re.compile(rx); bad=[s for s in strings(alpha,n) if bool(r.fullmatch(s))!=pred(s)]
    print(name,'OK' if not bad else 'FAIL '+str(bad[:5]))
check('D1 no 11: (0|10)*(1|ε)', r'(0|10)*(1|)', lambda s:'11' not in s,'01')
check('D2 every a followed by b: (b|ab)*', r'(b|ab)*', lambda s: all(i+1<len(s) and s[i+1]=='b' for i,c in enumerate(s) if c=='a'),'ab')
check('D1b odd number of b: a*b(a|ba*b)*... ', r'a*ba*(ba*ba*)*', lambda s: s.count('b')%2==1,'ab')
print('== D3 NFA'); subset([(0,E,1),(0,E,3),(1,'a',2),(2,E,0),(3,'b',4),(4,'a',4),(4,E,0)],0,[4],'ab')
print('== D4 Thompson (ab|b)*a'); 
# Thompson: 0 -ε->1, 1-ε->2, 2-a->3, 3-b->4, 1-ε->5, 5-b->6, 4-ε->7, 6-ε->7, 7-ε->1, 7-ε->8, 0-ε->8, 8-a->9
subset([(0,E,1),(1,E,2),(2,'a',3),(3,'b',4),(1,E,5),(5,'b',6),(4,E,7),(6,E,7),(7,E,1),(7,E,8),(0,E,8),(8,'a',9)],0,[9],'ab')
check('D4 lang (ab|b)*a', r'(ab|b)*a', lambda s: bool(re.fullmatch(r'(ab|b)*a',s)),'ab')
print('== D5 eps removal'); remove_eps([('A','a','B'),('A',E,'B'),('B','b','C'),('B',E,'C'),('C','a','C')],['A','B','C'],'A',['C'],'ab')
