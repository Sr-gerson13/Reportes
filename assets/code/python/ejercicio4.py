import matplotlib.pyplot as plt
import numpy as np
from spatialmath import SE3

phi = np.deg2rad(30)
theta = np.deg2rad(45)
psi = np.deg2rad(60)

# Marco inicial, primera rotación y rotación final.
T1_0 = SE3.Rx(phi)
T2_0 = T1_0 * SE3.Rz(theta)
T3_0 = SE3.Ry(psi) * T2_0

print("Matriz numérica R (Ej. 4):")
print(T3_0.R)

fig = plt.figure(figsize=(7.2, 5.4), dpi=300, facecolor="w")
ax = fig.add_subplot(111, projection="3d")
SE3().plot(frame="0", color="k", ax=ax)
T1_0.plot(frame="1", color="b", ax=ax)
T2_0.plot(frame="2", color="g", ax=ax)
T3_0.plot(frame="3", color="r", ax=ax)
ax.set_title(r"Ejercicio 4: $\phi=30^\circ$, $\theta=45^\circ$, $\psi=60^\circ$")
ax.view_init(elev=25, azim=135)
ax.grid(True)
plt.tight_layout()
plt.savefig("ejercicio4_2.png", dpi=300)
plt.show()