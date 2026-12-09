prec={'&':1,'#':1,'@':2,'~':2}
def run(inp):
    toks=inp.split()+['$'];st=['$'];i=0;rows=[]
    def topop():
        for x in reversed(st):
            if x in prec: return x
        return None
    while True:
        a=toks[i];S=' '.join(st)
        if st[-1]=='id': rows.append((S,' '.join(toks[i:]),'reduce E → id'));st[-1]='E';continue
        op=topop()
        if a=='$':
            if st==['$','E']: rows.append((S,'$','accept'));break
            # reduce E op E
            o=st[-2];st[-3:]=['E'];rows.append((S,'$',f'reduce E → E {o} E'));continue
        if a=='id': rows.append((S,' '.join(toks[i:]),'shift id'));st.append('id');i+=1;continue
        # a is operator
        if op and st[-1]=='E' and len(st)>=4 and st[-2] in prec and prec[st[-2]]>=prec[a]:
            o=st[-2];st[-3:]=['E'];rows.append((S,' '.join(toks[i:]),f'reduce E → E {o} E'));continue
        rows.append((S,' '.join(toks[i:]),f'shift {a}'));st.append(a);i+=1
    for r in rows: print(' | '.join(r))
run('id @ id & id ~ id # id')
