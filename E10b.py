import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- Load the two CSV files ---
d1 = pd.read_csv("/home/cdsllab/Desktop/25EC01010/Exercises/E10_b_idvg.csv")   # Vds = 0.05 V



Vg1, Id1 = d1["drain TotalCurrent(IdVg_n2_des) X"].values, np.abs(d1["drain TotalCurrent(IdVg_n2_des) Y"].values)


# --- VTH by linear extrapolation (tangent at peak gm) ---
def vth_linear_extrap(Vg, Id):
    gm = np.gradient(Id, Vg)
    i = np.argmax(gm)
    Vg_peak, Id_peak, slope = Vg[i], Id[i], gm[i]
    Vth = Vg_peak - Id_peak / slope
   
    return Vth, Vg_peak, Id_peak, slope

Vth1, Vgp1, Idp1, m1 = vth_linear_extrap(Vg1, Id1)


print(f"Vth (Vds=0.4V): {Vth1:.3f} V   [peak-gm at Vgs={Vgp1:.3f} V]")


# --- Subthreshold slope (mV/decade) ---



# --- Plot: linear scale only, with Vth marked ---
fig, ax = plt.subplots(figsize=(7, 5))

ax.plot(Vg1, Id1, label="Vds=0.4V", color="tab:blue")




# Vth markers

ax.plot(Vth1, 0, 'o', color="tab:blue", markersize=6)

ax.annotate(f"Vth={Vth1:.2f}V", (Vth1, 0), textcoords="offset points",
            xytext=(5, 10), color="tab:blue", fontsize=8)


ax.set_xlabel("Vgs (V)"); ax.set_ylabel("Id (A/um)")
ax.set_title("Transfer Characteristic (Linear Scale)")
ax.legend()
ax.set_ylim(bottom=min(0, Id1.min()))

plt.tight_layout()
plt.savefig("transfer_char_with_vth.png")
plt.show()