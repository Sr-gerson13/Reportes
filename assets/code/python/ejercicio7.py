import matplotlib.pyplot as plt
import numpy as np
from spatialmath import SE3

phi = np.deg2rad(25)
theta = np.deg2rad(40)
psi = np.deg2rad(35)
alpha = np.deg2rad(50)

# Se agrupan las rotaciones sucesivas alrededor de los mismos ejes.
T1_0 = SE3.Rx(phi)
T2_0 = SE3.Rz(theta) * T1_0
T3_0 = T2_0 * SE3.Rx(psi)
T4_0 = SE3.Rz(alpha) * T3_0

print("Matriz numérica R (Ej. 7):")
print(T4_0.R)

fig = plt.figure(figsize=(7.2, 5.4), dpi=300, facecolor="w")
ax = fig.add_subplot(111, projection="3d")
SE3().plot(frame="0", color="k", ax=ax)
T4_0.plot(frame="4", color="r", ax=ax)
ax.set_title("Ejercicio 7: marcos inicial {0} y final {4}")
ax.view_init(elev=25, azim=135)
ax.grid(True)
plt.tight_layout()
plt.savefig("ejercicio7_2.png", dpi=300)
plt.show()