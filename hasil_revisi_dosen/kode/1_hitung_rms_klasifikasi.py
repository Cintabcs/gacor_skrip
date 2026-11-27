import csv,glob,os,json,numpy as np
B=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")) + "/"
P=B+"preprocessing/versi_B/matlab/output/data/"
TOF={'P10_ANESTESI':(60,'4/4','Baseline',1),'P10_DATA1':(0,'0/4','Deep Block',0),'P10_DATA2':(0,'0/4','Deep Block',0),'P10_DATA3':(0,'0/4','Deep Block',0),'P10_DATA4':(0,'2/4','Moderate Block',0),
'P11_ANESTESI':(95,'4/4','Baseline',1),'P11_DATA1':(0,'0/4','Deep Block',0),'P11_DATA2':(0,'0/4','Deep Block',0),'P11_DATA3':(0,'0/4','Deep Block',0),'P11_DATA4':(0,'0/4','Deep Block',0),
'P12_ANESTESI':(80,'4/4','Baseline',1),'P12_DATA1':(0,'0/4','Deep Block',0),'P12_DATA2':(0,'1/4','Deep Block',0),'P12_DATA3':(0,'2/4','Moderate Block',0),'P12_DATA4':(37,'4/4','Partial Recovery',1),
'P13_ANESTESI':(0,'0/4','Deep Block',0),'P13_DATA1':(51,'4/4','Partial Recovery',1),'P13_DATA2':(36,'4/4','Partial Recovery',1),'P13_DATA3':(27,'4/4','Partial Recovery',1),'P13_DATA4':(0,'1/4','Deep Block',0)}
rms={}
for f in sorted(glob.glob(P+"*/*_HASIL.csv")):
    k=os.path.basename(f).replace('_HASIL.csv','')
    with open(f) as fh:
        r=csv.reader(fh); h=next(r); i=h.index('Preprocessed_EMG')
        s=np.array([float(x[i]) for x in r])
    n=(len(s)-200)//100+1
    rms[k]=np.array([np.sqrt(np.mean(s[w*100:w*100+200]**2)) for w in range(n)])
ref={}
for p in ['P10','P11','P12','P13']:
    m=0
    for k,v in rms.items():
        if k.startswith(p):
            vv=v[v<100]
            if len(vv): m=max(m,vv.max())
    ref[p]=max(m,10)
out=[]
for k,v in rms.items():
    p=k[:3]; n=v/ref[p]; nk=int((n>=0.65).sum())
    tr,tw,st,lab=TOF[k]
    out.append(dict(file=k,pid=p,nwin=len(v),rms_mean=float(v.mean()),rms_med=float(np.median(v)),rms_p95=float(np.percentile(v,95)),rms_max=float(v.max()),
      n_gt100=int((v>=100).sum()),ref=float(ref[p]),thr=float(0.65*ref[p]),nk=nk,pct=100*nk/len(v),max_norm=float(n.max()),
      myo=int(nk>=1),tof=lab,tof_ratio=tr,twitch=tw,status=st))
    np.save(f"rms_{k}.npy",v)
json.dump(out,open('res.json','w'),indent=1)
for o in out: print(o['file'],'ref=%.2f thr=%.2f mean=%.2f max=%.2f >100:%d nk=%d maxnorm=%.2f myo=%d tof=%d'%(o['ref'],o['thr'],o['rms_mean'],o['rms_max'],o['n_gt100'],o['nk'],o['max_norm'],o['myo'],o['tof']))
print(sum(o['myo']==o['tof'] for o in out))
