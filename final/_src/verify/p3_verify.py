B=4096; P=B//4
print("== 2018 Q1: 2 direct + 2 single, 4KB, 4B ptr; max =", 2*B+2*P*B, "bytes =", (2*B+2*P*B)/1024/1024, "MB")
def ptrs(off,cnt):
    out=[]
    for blk in range(off//B,(off+cnt-1)//B+1):
        if blk<2: out.append(f"{['1st','2nd'][blk]} direct")
        else:
            k=blk-2; s=k//P; out.append(f"{['1st','2nd'][s]} single indirect -> direct pointer[{k%P+1}]")
    return out
for o,c in [(4000,1000),(8000,2000),(10000,10000),(400000,5000),(3000000,20000)]: print(o,c,ptrs(o,c))
print("== 2017s1 Q1 (4KB, direct 4,6; indirect block 7)")
blocks=[4,6]+[8,10,11,13,14,15,20,22,55,58]
for o,c in [(100,200),(100,5000),(5000,5000),(10000,10000),(11000,20000),(12000,30000)]:
    print(o,c,[blocks[b] for b in range(o//B,(o+c-1)//B+1)])
print("== 2017s1 Q2")
tree={'/':['dir5','dir4','dir7','dir10'],'dir5':['dir1','dir8','dir9'],'dir4':['dir2'],'dir7':['dir11'],'dir10':['dir6','dir3'],
 'dir1':['rfile1'],'dir8':['dir12'],'dir11':['rfile4'],'dir6':['rfile5'],'dir12':['rfile2','rfile3','rfile6']}
ino={'/':0,**{f'dir{i}':i for i in range(1,13)},**{f'rfile{i}':12+i for i in range(1,7)}}
parent={c:p for p,cs in tree.items() for c in cs}; parent['/']='/'
for d in ['/','dir1','dir2','dir3','dir4','dir5']:
    print(f"block {ino[d]}:", [('.',ino[d]),('..',ino[parent[d]])]+[(c,ino[c]) for c in tree.get(d,[])])
path=['dir5','dir8','dir12','rfile3']; seq=['inode 0','block 0']
for x in path:
    seq.append(f'inode {ino[x]}')
    if x.startswith('dir'): seq.append(f'block {ino[x]}')
print(' -> '.join(seq))
print("== 2017 Q1 symbolic: ptrs/block = A0*1024/A0 = 1024")
print("== slide 03 p.34: 12 direct x 8KB, 4B ptr:", 12*8, "KB;", 2048*8/1024,"MB;",2048*2048*8/1024/1024,"GB;",2048**3*8/1024**3,"TB")
