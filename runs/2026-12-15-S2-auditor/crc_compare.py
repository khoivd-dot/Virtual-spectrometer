# Auditor S2 CRC comparison, saved verbatim from the 2026-12-15 ~02:22 GMT run (was inline in Shell).
# Run from the workspace root after: 7zz l -slt -sccUTF-8 -p- -y -- RAW > runs/2026-12-15-S2-auditor/listing_slt.txt
import zlib,os
D='runs/2026-12-15-S2-auditor'
recs=[];cur={}
for line in open(D+'/listing_slt.txt',encoding='utf-8'):
    line=line.rstrip('\n')
    if line.startswith('Path = '):
        if cur: recs.append(cur)
        cur={'Path':line[7:]}
    elif ' = ' in line and cur: k,v=line.split(' = ',1); cur[k]=v
if cur: recs.append(cur)
files=[r for r in recs if r.get('Folder')=='-' and 'CRC' in r]
bad=0;miss=0
for r in files:
    p=os.path.join('data/derived/B',r['Path'])
    if not os.path.isfile(p): miss+=1; continue
    b=open(p,'rb').read()
    if '%08X'%zlib.crc32(b)!=r['CRC'] or len(b)!=int(r['Size']): bad+=1
extra=sum(len(f) for _,_,f in os.walk('data/derived/B'))
res=f"archive files {len(files)}, derived files {extra}, missing {miss}, crc/size mismatch {bad}"
print(res)
