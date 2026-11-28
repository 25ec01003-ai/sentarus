import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- Load the two CSV files ---
d1 = pd.read_csv("/home/cdsllab/Desktop/25EC01010/MOSFET/IdVg at Vd0.05 and 0.4.csv")   # Vds = 0.05 V
d2 = pd.read_csv("/home/cdsllab/Desktop/25EC01010/MOSFET/IdVg at Vd0.05 and 0.4.csv")   # Vds = 0.4 V


Vg1, Id1 = d1["drain TotalCurrent(IdVg_n7_des) X"].values, np.abs(d1["drain TotalCurrent(IdVg_n7_des) Y"].values)
Vg2, Id2 = d2["drain TotalCurrent(IdVg_n59_des) X"].values, np.abs(d2["drain TotalCurrent(IdVg_n59_des) Y"].values)

# --- VTH by linear extrapolation (tangent at peak gm) ---
def vth_linear_extrap(Vg, Id):
    gm = np.gradient(Id, Vg)
    i = np.argmax(gm)
    Vg_peak, Id_peak, slope = Vg[i], Id[i], gm[i]
    Vth = Vg_peak - Id_peak / slope
    return Vth, Vg_peak, Id_peak, slope

Vth1, Vgp1, Idp1, m1 = vth_linear_extrap(Vg1, Id1)
Vth2, Vgp2, Idp2, m2 = vth_linear_extrap(Vg2, Id2)

print(f"Vth (Vds=0.05V): {Vth1:.3f} V   [peak-gm at Vgs={Vgp1:.3f} V]")
print(f"Vth (Vds=0.4V):  {Vth2:.3f} V   [peak-gm at Vgs={Vgp2:.3f} V]")

# --- Subthreshold slope (mV/decade) ---
def subthreshold_slope(Vg, Id, lo=1e-14, hi=1e-9):
    mask = (Id > lo) & (Id < hi)
    dVg = np.diff(Vg[mask])
    dlogId = np.diff(np.log10(Id[mask]))
    return np.mean(dVg / dlogId) * 1000  # mV/decade

SS1 = subthreshold_slope(Vg1, Id1)
print(f"Subthreshold slope (Vds=0.05V): {SS1:.1f} mV/decade")

# --- Plot: linear scale only, with Vth marked ---
fig, ax = plt.subplots(figsize=(7, 5))

ax.plot(Vg1, Id1, label="Vds=0.05V", color="tab:blue")
ax.plot(Vg2, Id2, label="Vds=0.4V", color="tab:orange")

# tangent lines (visual proof of the extrapolation)
Vg_line = np.linspace(Vth1, Vg1.max(), 10)
ax.plot(Vg_line, m1 * (Vg_line - Vth1), '--', color="tab:blue", alpha=0.5, linewidth=1)
Vg_line2 = np.linspace(Vth2, Vg2.max(), 10)
ax.plot(Vg_line2, m2 * (Vg_line2 - Vth2), '--', color="tab:orange", alpha=0.5, linewidth=1)

# Vth markers
ax.axvline(Vth1, color="tab:blue", linestyle=":", linewidth=1)
ax.axvline(Vth2, color="tab:orange", linestyle=":", linewidth=1)
ax.plot(Vth1, 0, 'o', color="tab:blue", markersize=6)
ax.plot(Vth2, 0, 'o', color="tab:orange", markersize=6)
ax.annotate(f"Vth={Vth1:.2f}V", (Vth1, 0), textcoords="offset points",
            xytext=(5, 10), color="tab:blue", fontsize=8)
ax.annotate(f"Vth={Vth2:.2f}V", (Vth2, 0), textcoords="offset points",
            xytext=(5, -15), color="tab:orange", fontsize=8)

ax.set_xlabel("Vgs (V)"); ax.set_ylabel("Id (A/um)")
ax.set_title("Transfer Characteristic (Linear Scale)")
ax.legend()
ax.set_ylim(bottom=min(0, Id1.min()))

plt.tight_layout()
plt.savefig("transfer_char_with_vth.png")
plt.show()