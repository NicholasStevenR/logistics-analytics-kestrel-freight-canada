"""
Kestrel Freight Canada -- Project 2
HS Classification & Duty Analysis: Flooring Products
Author: Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
GitHub: github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
SEED=1697
rng=np.random.default_rng(SEED)

chapters=["Ch.57","Ch.44","Ch.39","Ch.68","Ch.69","Ch.72","Ch.56","Ch.76"]
labels=["Carpets\n(Ch.57)","Wood\nFloor(Ch.44)","Vinyl/LVP\n(Ch.39)","Stone\n(Ch.68)",
        "Ceramic\nTile(Ch.69)","Steel\nEdge(Ch.72)","Felt\nUnderlay(Ch.56)","Alum\nTrim(Ch.76)"]
base_vols=np.array([1500,1300,1000,750,600,350,240,160],dtype=float)
mfn=np.array([0.0,0.0,6.5,0.0,6.5,6.5,0.0,6.5])
noise=rng.normal(0,45,len(base_vols))
vols=(base_vols+noise).clip(80)

total=int(vols.sum()); top_idx=int(np.argmax(vols))
print(f"Total shipments: {total} | Top chapter: {chapters[top_idx]} {int(vols[top_idx])}")

fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY)
colors=[TEAL if m==0.0 else AMBER for m in mfn]
bars=ax1.bar(labels,vols,color=colors,edgecolor=NAVY,linewidth=0.6)
ax1.set_facecolor(LGREY)
ax1.set_title("Shipment Volume by HS Chapter -- Flooring",color=NAVY,fontweight="bold",fontsize=10)
ax1.set_ylabel("Shipments (units)",color=SLATE); ax1.tick_params(axis="x",labelsize=7.5)
for b,v in zip(bars,vols):
    ax1.text(b.get_x()+b.get_width()/2,b.get_height()+15,f"{int(v):,}",
             ha="center",va="bottom",fontsize=7,color=NAVY)
ax1.legend(handles=[Patch(color=TEAL,label="0% MFN"),Patch(color=AMBER,label="6.5% MFN")],
           fontsize=8,loc="upper right")

duty=vols*mfn/100*620
ax2.bar(labels,duty,color=[RED if d>0 else SLATE for d in duty],edgecolor=NAVY,linewidth=0.6)
ax2.set_facecolor(LGREY)
ax2.set_title("Estimated Duty Exposure (CAD)",color=NAVY,fontweight="bold",fontsize=10)
ax2.set_ylabel("Duty (CAD)",color=SLATE); ax2.tick_params(axis="x",labelsize=7.5)
plt.suptitle("Kestrel Freight Canada -- HS Classification & Duty Analysis: Flooring",
             color=NAVY,fontweight="bold",fontsize=11,y=1.01)
plt.tight_layout()
plt.savefig("chart_p2.png",dpi=150,bbox_inches="tight")
plt.close()
print("chart_p2.png saved.")
