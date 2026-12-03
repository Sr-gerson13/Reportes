import matplotlib.pyplot as plt
import numpy as np
from spatialmath import SE3

phi = np.deg2rad(45)
theta = np.deg2rad(30)
psi = np.deg2rad(60)

# La rotación sobre z es fija; la última rotación sobre x es móvil.
T1_0 = SE3.Rx(phi)
T2_0 = SE3.Rz(theta) * T1_0
T3_0 = T2_0 * SE3.Rx(psi)

print("Matriz numérica R (Ej. 5):")
print(T3_0.R)

fig = plt.figure(figsize=(7.2, 5.4), dpi=300, facecolor="w")
ax = fig.add_subplot(111, projection="3d")
SE3().plot(frame="0", color="k", ax=ax)
T1_0.plot(frame="1", color="b", ax=ax)
T2_0.plot(frame="2", color="g", ax=ax)
T3_0.plot(frame="3", color="r", ax=ax)
ax.set_title(r"Ejercicio 5: $\phi=45^\circ$, $\theta=30^\circ$, $\psi=60^\circ$")
ax.view_init(elev=25, azim=135)
ax.grid(True)
plt.tight_layout()
plt.savefig("ejercicio5_2.png", dpi=300)
plt.show()