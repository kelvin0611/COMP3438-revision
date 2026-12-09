import json, pathlib
def E(ans, why, opts, kw, trap, longq):
    o=''.join(f'<li>{x}</li>' for x in opts)
    return (f'<p><b>答案：{ans}</b> → {why}</p><ul>{o}</ul>'
            f'<p><b>關鍵詞：</b>{kw}</p><p><b>易錯：</b>{trap}</p><p><b>變長題點答：</b>{longq}</p>')
def TF(t,s,ans,why,ok,ng,kw,trap,lq):
    a=0 if ans else 1
    return dict(t=t,s=f'<p>{s}</p>',o=["True","False"],a=a,e=E("True" if ans else "False",why,[("True ✓：" if ans else "True ✗：")+ok,("False ✗：" if ans else "False ✓：")+ng],kw,trap,lq))
def MC(t,s,o,a,why,opts,kw,trap,lq):
    return dict(t=t,s=f'<p>{s}</p>',o=o,a=a,e=E("ABCDE"[a],why,opts,kw,trap,lq))
def dump(name,tf,mc):
    pathlib.Path(f'gen/{name}_tf.json').write_text(json.dumps(tf,ensure_ascii=False).replace('</','<\\/'))
    pathlib.Path(f'gen/{name}_mc.json').write_text(json.dumps(mc,ensure_ascii=False).replace('</','<\\/'))
    print(name,len(tf),len(mc))
