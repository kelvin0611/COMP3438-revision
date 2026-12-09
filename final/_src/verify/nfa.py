def ecl(S,E):
    st=list(S);out=set(S)
    while st:
        q=st.pop()
        for r in E.get((q,'ε'),()):
            if r not in out: out.add(r);st.append(r)
    return frozenset(out)
def move(S,a,E): return {r for q in S for r in E.get((q,a),())}
def build(edges):
    E={}
    for s,a,t in edges: E.setdefault((s,a),set()).add(t)
    return E
def subset(edges,start,acc,alpha,name='D'):
    E=build(edges);T0=ecl({start},E);Ds=[T0];tab=[];i=0
    while i<len(Ds):
        T=Ds[i];row=[]
        for a in alpha:
            U=ecl(move(T,a,E),E) if move(T,a,E) else frozenset()
            if U and U not in Ds: Ds.append(U)
            row.append(U)
        tab.append(row);i+=1
    nm={T:chr(65+k) for k,T in enumerate(Ds)}
    f=lambda T:'{'+','.join(map(str,sorted(T)))+'}' if T else '∅'
    for T,row in zip(Ds,tab):
        mark=('→' if T==T0 else '')+('◎' if T&set(acc) else '')
        print(f'{mark:2}{nm[T]}={f(T):18}', ' | '.join(f'{a}: {nm[U]+"="+f(U) if U else "∅"}' for a,U in zip(alpha,row)))
    return Ds,tab
def remove_eps(edges,states,start,acc,alpha):
    E=build(edges)
    for q in states:
        c=ecl({q},E)
        tr={a:sorted(ecl(move(c,a,E),E)) for a in alpha}
        print(q,'ε-cl=',sorted(c),' '.join(f'{a}->{tr[a]}' for a in alpha),'ACC' if c&set(acc) else '')
