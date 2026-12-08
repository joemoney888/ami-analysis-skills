import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
ALL = ["t","hac_t","ar1_neff","batch3","orig_normal","orig_centred","stud_boot"]; BOOT = ["orig_normal","orig_centred","stud_boot"]
seed = {"A":101,"B":102,"C":103,"D":104}; T = []
for s in "ABCD":
    for b in (3,5,7): T.append(("R1", dict(scn=s,n=21,b=b,kind="circ",N=10000,B=1000,seed=seed[s],methods=ALL)))
    for k in ("circ_notrim","mbb","stat"): T.append(("R2", dict(scn=s,n=21,b=5,kind=k,N=10000,B=1000,seed=seed[s],methods=BOOT)))
    T.append(("R3", dict(scn=s,n=21,b=5,kind="circ",N=2000,B=5000,seed=seed[s],methods=BOOT)))
    for n in (42,63,126): T.append(("R4", dict(scn=s,n=n,b=5,kind="circ",N=4000,B=500,seed=seed[s]+10,methods=ALL)))
for s in "AC":
    for n in (21,42,63,126):
        for d in (0.35,0.5): T.append(("R5", dict(scn=s,n=n,b=5,kind="circ",N=4000,B=500,seed=seed[s]+20,methods=ALL,d=d)))
def go(t):
    r = json.loads(subprocess.run([sys.executable,"calib.py",json.dumps(t[1])],capture_output=True,text=True,check=True).stdout); r["group"]=t[0]; return r
with ThreadPoolExecutor(2) as ex: res = list(ex.map(go, T))
json.dump(res, open("results.json","w")); print(len(res),"tasks done", sum(r["secs"] for r in res))
