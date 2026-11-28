import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read your data
df = pd.read_csv("/home/cdsllab/Desktop/25EC01010/MOSFET/IdVds at vg 1.2.csv")

# Select a specific VGS
vgs_value = 1.2

# Filter data for that VGS
gd = np.gradient(df["drain TotalCurrent(Idvd_n587_des) Y"],df["drain TotalCurrent(Idvd_n587_des) X"])
rd = 1/gd
# Plot ID vs VDS
plt.plot(df["drain TotalCurrent(Idvd_n587_des) X"], df["drain TotalCurrent(Idvd_n587_des) Y"],color = "magenta")

plt.xlabel("$V_{DS}$ (V)")
plt.ylabel("$I_D$ (A)")
plt.title(f"$I_D$ vs $V_{{DS}}$ for $V_{{GS}}$ = {vgs_value} V")

print(rd)
plt.show()