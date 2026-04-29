"""
Kestrel Freight Canada -- Project 1
Shipment Volume & On-Time Delivery Analysis: Flooring Products
Author: Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
GitHub: github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
SEED=1696
rng=np.random.default_rng(SEED)

months=np.arange(1,25)
trend=380+2.5*(months-1)
seasonal=20*np.sin(2*np.pi*(months-3)/12)
vol=(trend+seasonal+rng.normal(0,14,24)).clip(50).astype(int)

base_otd=97.0
otd=(base_otd+rng.normal(0,1.3,24)).clip(88,100)

peak_m=int(np.argmax(vol))+1; peak_v=int(vol[np.argmax(vol)])
otd_peak_m=int(np.argmax(otd))+1; otd_peak=round(float(otd[np.argmax(otd)]),2)
otd_dip_m=int(np.argmin(otd))+1; otd_dip=round(float(otd[np.argmin(otd)]),2)
print(f"Peak vol M{peak_m}={peak_v} | OTD peak M{otd_peak_m}={otd_peak}% | dip M{otd_dip_m}={otd_dip}%")

fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150,sharex=True)
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.bar(months,vol,color=TEAL,edgecolor=NAVY,linewidth=0.5,label="Shipment Volume")
ax1.set_ylabel("Shipments",color=SLATE); ax1.legend(fontsize=8)
ax1.set_title("Kestrel Freight Canada -- Shipment Volume & OTD: Flooring Products",
              color=NAVY,fontweight="bold",fontsize=10)
ax2.plot(months,otd,color=AMBER,linewidth=2,marker="o",markersize=3,label="OTD %")
ax2.axhline(base_otd,color=RED,linestyle="--",linewidth=1.2,label=f"Base OTD {base_otd}%")
ax2.set_ylabel("OTD (%)",color=SLATE); ax2.set_xlabel("Month",color=SLATE)
ax2.legend(fontsize=8); ax2.set_ylim(85,101)
plt.tight_layout()
plt.savefig("chart_p1.png",dpi=150,bbox_inches="tight")
plt.close()
print("chart_p1.png saved.")
