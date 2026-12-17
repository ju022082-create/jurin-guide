"""Independent validation and reference results using Python's standard library."""
from pathlib import Path
import json, statistics, math
root=Path(__file__).resolve().parents[1]
ref={}; all_rows=0
for file in sorted((root/'data').glob('*_history.json')):
    ds=json.loads(file.read_text())
    rows=ds['rows']; assert ds['count']==len(rows); assert len({r[0] for r in rows})==len(rows); assert rows==sorted(rows)
    assert all(len(r)==6 and all(x is not None for x in r) and r[2]>0 and 0<r[5]<=min(r[1],r[3])<=max(r[1],r[3])<=r[4] for r in rows)
    assert not ds['breaks']; assert rows[0][0]==ds['breaks_checked_from']; all_rows+=len(rows)
    base=[]; matching=[]
    for i in range(20,len(rows)-1):
        r=100*(rows[i+1][1]/rows[i][1]-1)
        base.append(r)
        if 100*(rows[i][1]/rows[i-1][1]-1)>=3-1e-10: matching.append(r)
    def summary(a):
        return {'n':len(a),'up':sum(x>1e-9 for x in a),'down':sum(x< -1e-9 for x in a),'flat':sum(abs(x)<=1e-9 for x in a),'mean':statistics.mean(a),'median':statistics.median(a)}
    ref[ds['code']]={'baseline':summary(base),'matches':summary(matching)}
print('Validated',all_rows,'daily rows.')
for k,v in ref.items(): print(k,v)
(root/'tests'/'reference.json').write_text(json.dumps(ref,indent=2)+'\n')
