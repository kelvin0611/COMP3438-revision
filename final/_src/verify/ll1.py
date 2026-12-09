EPS='ε'
def parse(text):
    G={};order=[]
    for line in text.strip().splitlines():
        L,R=line.split('->');L=L.strip()
        if L not in G: G[L]=[];order.append(L)
        for alt in R.split('|'):
            syms=alt.split()
            G[L].append([] if syms==[EPS] else syms)
    return G,order
def first_sets(G):
    F={A:set() for A in G}
    def fs(seq):
        out=set()
        for X in seq:
            f=F[X] if X in G else {X}
            out|=f-{EPS}
            if EPS not in f: return out
        out.add(EPS);return out
    ch=True
    while ch:
        ch=False
        for A,alts in G.items():
            for a in alts:
                s=fs(a)
                if not s<=F[A]: F[A]|=s;ch=True
    return F,fs
def follow_sets(G,order,F,fs):
    FO={A:set() for A in G};FO[order[0]].add('$')
    ch=True
    while ch:
        ch=False
        for A,alts in G.items():
            for a in alts:
                for i,B in enumerate(a):
                    if B not in G: continue
                    s=fs(a[i+1:])
                    add=(s-{EPS})|(FO[A] if EPS in s else set())
                    if not add<=FO[B]: FO[B]|=add;ch=True
    return FO
def table(G,order,F,fs,FO):
    M={};conf=[]
    for A in order:
        for a in G[A]:
            s=fs(a);keys=(s-{EPS})|(FO[A] if EPS in s else set())
            for t in keys:
                rhs=' '.join(a) or EPS
                if (A,t) in M: conf.append((A,t,M[(A,t)],rhs))
                M.setdefault((A,t),rhs) if (A,t) not in M else None
                if (A,t) in M and M[(A,t)]!=rhs: M[(A,t)]=M[(A,t)]+' / '+rhs
    return M,conf
def show(text,terms=None,name=''):
    G,order=parse(text);F,fs=first_sets(G);FO=follow_sets(G,order,F,fs);M,conf=table(G,order,F,fs,FO)
    print('=====',name)
    for A in order: print(f'FIRST({A}) =',sorted(F[A]),'  FOLLOW =',sorted(FO[A]))
    for A in order:
        for a in G[A]: print(f'  FIRST({" ".join(a) or EPS}) =',sorted(fs(a)))
    if terms is None: terms=sorted({t for k in M for t in [k[1]]})
    for A in order: print(A.ljust(4),' | '.join(f'{t}:{M.get((A,t),"")}' for t in terms if (A,t) in M))
    print('conflicts:',conf)
    return G,order,M
def trace(G,order,M,inp):
    toks=inp.split()+['$'];st=['$',order[0]];matched=[];rows=[];i=0
    while st[-1]!='$':
        X=st[-1];a=toks[i]
        if X==a: rows.append((' '.join(matched),' '.join(reversed(st)),' '.join(toks[i:]),a,X,'match '+a));st.pop();matched.append(a);i+=1
        elif X not in G: rows.append(('ERR',X,a));break
        else:
            r=M.get((X,a))
            if r is None: rows.append(('ERROR no entry',X,a));break
            rows.append((' '.join(matched),' '.join(reversed(st)),' '.join(toks[i:]),a,X,f'{X} -> {r}'))
            st.pop()
            if r!=EPS: st.extend(reversed(r.split()))
    rows.append((' '.join(matched),' '.join(reversed(st)),' '.join(toks[i:]),toks[i],'$','accept' if toks[i]=='$' else 'ERR'))
    for r in rows: print(' | '.join(r))
