import json,numpy as np,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=json.load(open('res.json'))
OUT='fig'; import os; os.makedirs(OUT,exist_ok=True)
col={'P10':'#1f77b4','P11':'#ff7f0e','P12':'#2ca02c','P13':'#d62728'}
# Bland-Altman
myo=np.array([min(o['max_norm'],1.0) for o in R]); tof=np.array([o['tof_ratio']/100 for o in R])
mean=(myo+tof)/2; diff=myo-tof; md=diff.mean(); sd=diff.std(ddof=1)
fig,ax=plt.subplots(figsize=(8,5.5))
for o,x,y in zip(R,mean,diff):
    mk='o' if o['myo']==o['tof'] else 'X'
    ax.scatter(x,y,c=col[o['pid']],marker=mk,s=70,edgecolor='k',zorder=3)
    ax.annotate(o['file'].replace('_',' '),(x,y),fontsize=6.5,xytext=(4,3),textcoords='offset points')
for v,l,s in [(md,'Bias = %.3f'%md,'-'),(md+1.96*sd,'+1,96 SD = %.3f'%(md+1.96*sd),'--'),(md-1.96*sd,'-1,96 SD = %.3f'%(md-1.96*sd),'--')]:
    ax.axhline(v,color='gray',ls=s); ax.text(1.02,v,l,fontsize=8,va='center',transform=ax.get_yaxis_transform())
for p,c in col.items(): ax.scatter([],[],c=c,label='Pasien '+p[1:],edgecolor='k')
ax.scatter([],[],marker='o',c='w',edgecolor='k',label='Klasifikasi cocok'); ax.scatter([],[],marker='X',c='w',edgecolor='k',label='Klasifikasi beda')
ax.legend(fontsize=7,loc='lower right'); ax.set_xlabel('Rata-rata (Indeks MyoWare + Rasio TOF) / 2'); ax.set_ylabel('Selisih (Indeks MyoWare − Rasio TOF)')
ax.set_title('Bland-Altman Plot: Sensor MyoWare vs IDMed TOFscan (n = 20 rekaman)'); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig(OUT+'/bland_altman.png',dpi=200,bbox_inches='tight'); plt.close()
json.dump(dict(bias=md,sd=sd,loa_hi=md+1.96*sd,loa_lo=md-1.96*sd,outside=int(((diff>md+1.96*sd)|(diff<md-1.96*sd)).sum())),open('ba.json','w'))
# Sebaran RMS per rekaman
fig,ax=plt.subplots(figsize=(12,5.5))
data=[np.load('rms_%s.npy'%o['file']) for o in R]
bp=ax.boxplot(data,showfliers=True,patch_artist=True,flierprops=dict(marker='.',markersize=3,alpha=.4),medianprops=dict(color='k'))
for b,o in zip(bp['boxes'],R): b.set_facecolor('#9ecae1' if o['tof']==0 else '#fc9272')
for i,o in enumerate(R,1):
    ax.plot([i-.4,i+.4],[o['thr']]*2,color='purple',lw=1.5)
    ax.text(i,1.6,'✓' if o['myo']==o['tof'] else '✗',ha='center',fontsize=11,color='g' if o['myo']==o['tof'] else 'r')
ax.axhline(100,color='gray',ls=':'); ax.text(20.6,100,'batas artefak 100',fontsize=7,va='center')
ax.set_yscale('log'); ax.set_ylim(1.3,300)
ax.set_xticks(range(1,21)); ax.set_xticklabels([o['file'].replace('_HASIL','').replace('_',' ') for o in R],rotation=60,ha='right',fontsize=8)
ax.set_ylabel('RMS per window 200 ms (satuan ADC MyoWare, skala log)')
ax.set_title('Sebaran Nilai RMS per Rekaman (biru = TOF Relaksasi, merah = TOF Kontraksi, garis ungu = threshold 0,65 × acuan pasien)')
ax.grid(alpha=.3,axis='y'); plt.tight_layout(); plt.savefig(OUT+'/sebaran_rms_per_rekaman.png',dpi=200); plt.close()
# Sebaran per kelas TOF
fig,ax=plt.subplots(figsize=(6,5))
g0=np.concatenate([d for d,o in zip(data,R) if o['tof']==0]); g1=np.concatenate([d for d,o in zip(data,R) if o['tof']==1])
ax.boxplot([g0,g1],patch_artist=True,showfliers=True,flierprops=dict(marker='.',markersize=2,alpha=.3),medianprops=dict(color='k'))
ax.set_yscale('log'); ax.set_xticks([1,2]); ax.set_xticklabels(['TOF Relaksasi\n(13 rekaman, %d window)'%len(g0),'TOF Kontraksi\n(7 rekaman, %d window)'%len(g1)])
ax.set_ylabel('RMS per window (skala log)'); ax.set_title('Sebaran RMS Berdasarkan Label TOFscan'); ax.grid(alpha=.3,axis='y')
plt.tight_layout(); plt.savefig(OUT+'/sebaran_rms_per_kelas.png',dpi=200); plt.close()
print(json.load(open('ba.json')))
print('median relax %.2f kontr %.2f; p95 %.2f %.2f'%(np.median(g0),np.median(g1),np.percentile(g0,95),np.percentile(g1,95)))
