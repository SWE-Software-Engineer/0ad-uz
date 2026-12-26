import re, json, sys, os, glob
def unq(s): return json.loads(s)  # po string escapes are JSON-compatible for our purposes
def parse(path):
    ents=[]; cur=None; field=None
    def new(): return {"comments":[], "msgctxt":None,"msgid":None,"msgid_plural":None}
    cur=new()
    for line in open(path,encoding="utf-8"):
        line=line.rstrip("\n")
        if not line.strip():
            if cur["msgid"] is not None: ents.append(cur)
            cur=new(); field=None; continue
        if line.startswith("#"):
            cur["comments"].append(line); continue
        m=re.match(r'(msgctxt|msgid_plural|msgid|msgstr(?:\[\d\])?) (".*")$',line)
        if m:
            field=m.group(1)
            if field.startswith("msgstr"): field=None; continue
            cur[field]=unq(m.group(2)); continue
        if line.startswith('"') and field: cur[field]+=unq(line)
    if cur["msgid"] is not None: ents.append(cur)
    return ents
def q(s): return json.dumps(s,ensure_ascii=False)
