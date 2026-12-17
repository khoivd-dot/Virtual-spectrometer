# Auditor S3 checks (read-only). Needs another bot's review before it counts as evidence.
import json, csv, hashlib, sys
W='.'
F=json.load(open('work/frozen.json')); P=json.load(open('plan/protocol.json'))
out=[]; bad=0
def chk(name, ok, detail=''):
    global bad
    out.append(f"{'OK ' if ok else 'BAD'} {name} {detail}"); bad+=0 if ok else 1
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
# 1 acceptance verbatim vs tasks.csv
rows=list(csv.DictReader(open('plan/tasks.csv')))
for i,r in enumerate(rows, start=2):
    a=F['acceptance_verbatim'].get(r['id'])
    chk(f"acceptance {r['id']}", a is not None and a['text']==r['acceptance'] and a['source']==f"plan/tasks.csv:{i}")
chk("acceptance count", len(F['acceptance_verbatim'])==len(rows), f"{len(F['acceptance_verbatim'])} vs {len(rows)}")
# 2 input digests
for k,v in F['s3']['input_digests'].items():
    p=k.split(' (')[0]
    if len(v)==64: chk(f"digest {p}", sha(p)==v)
for k in ('A_C_B_raw','B_derived','B_runfiles'):
    d=F['s3']['data_sums'][k]; chk(f"data_sums {k}", sha(d['file'])==d['sha256'])
for line in open('runs/2026-12-15-S2-steward/SHA256SUMS'):
    h,p=line.split(None,1); p=p.strip().lstrip('*')
    tag={'A':'RA2','B':'RB1','C':'RC1'}[p.split('/')[2]]
    chk(f"entry {tag}", F['s3']['data_sums']['A_C_B_raw']['entries'][tag]==h)
for k,v in F['_meta']['derived_from'].items(): chk(f"derived_from {k}", sha(k)==v)
ev=F['paired_resampling']['evidence']
chk("D7 audit sha", sha(ev['audit'])==ev['audit_sha256']); chk("D7 script sha", sha(ev['script'])==ev['script_sha256'])
for k,v in ev['outputs'].items(): chk(f"D7 out {k}", sha('runs/2026-12-15-S3D7-auditor/'+k)==v)
b=F['A']['A5']['bin_width_ps_per_channel']; chk("A5 table read sha", sha(b['source'].split(' (')[0])==b['source_sha256'])
# 3 protocol values unchanged (every protocol key present with equal value, except renamed)
renamed={('C','primary'),('C','optional','primary'),('version',),('description',)}
def walk(p,f,path=()):
    if isinstance(p,dict):
        for k,v in p.items():
            q=path+(k,)
            if q in renamed: continue
            if not isinstance(f,dict) or k not in f: chk("protocol key kept "+'.'.join(q), False); continue
            walk(v,f[k],q)
    else: chk("protocol value "+'.'.join(path), p==f, '' if p==f else f"{p!r} vs {f!r}")
walk(P,F)
chk("C.primary removed", 'primary' not in F['C'] and 'primary' not in F['C'].get('optional',{}))
chk("description unchanged?", P.get('description')==F.get('description'), repr(F.get('description'))[:80])
# 4 seeds
A=[51000+100*b+s for b in range(10) for s in range(4)]; B=[61000+100*b+s for b in range(10) for s in range(4)]
plain=A+B+[71000,81000,2027,2028,2029]
chk("plain seeds unique", len(set(plain))==len(plain), f"n={len(plain)}")
chk("A range", min(A)==51000 and max(A)==51903); chk("B range", min(B)==61000 and max(B)==61903)
subs=[1000*s+k for s in A+B+[71000,81000] for k in (1,2,3)]
chk("substreams unique and disjoint from plain", len(set(subs))==len(subs) and not set(subs)&set(plain), f"n={len(subs)} min={min(subs)}")
pilot_subs={1000*s+k for s in (2027,2028,2029) for k in (1,2,3)}
chk("pilot-seed substreams (if ever used) below 51,000,000", max(pilot_subs)<51000000, f"max={max(pilot_subs)} (collision_note holds only for A/B/71000/81000 bases)")
# 5 line-range cites into LEAD_RULINGS.md
n=sum(1 for _ in open('runs/2026-12-15-S3-lead/LEAD_RULINGS.md'))
for rc in F['rule_changes']:
    w=rc.get('where','')
    if w.startswith('LEAD_RULINGS.md:'):
        hi=int(w.split(':')[1].split('-')[-1]); chk(f"cite {rc['id']} {w}", hi<=n, f"file has {n} lines")
# 6 D7 freeze text
pr=F['paired_resampling']
chk("D7 replicates/seed", pr['replicates']==2000 and pr['seed']==71000)
chk("D7 rng.random only", "rng.random() ONLY" in pr['index_draw'] and 'randrange' in pr['index_draw'])
chk("D7 quantiles", "n=40, method='inclusive'" in pr['percentile_method'] and '[38]' in pr['percentile_method'])
print('\n'.join(out)); print(f"BAD={bad}")
