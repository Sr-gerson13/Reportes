import matplotlib.pyplot as plt
import numpy as np
from spatialmath import SE3

R = SE3.Ry(np.deg2rad(90)) * SE3.Rz(np.deg2rad(45))
print("Matriz de rotación R (Ej. 14):")
print(R.R)

fig = plt.figure(figsize=(7.2, 5.4), dpi=300, facecolor="w")
ax = fig.add_subplot(111, projection="3d")
SE3().plot(frame="0", color="b", ax=ax)
R.plot(frame="2", color="r", ax=ax)
ax.set_title(r"Ejercicio 14: $R=R_y(90^\circ)R_z(45^\circ)$")
ax.view_init(elev=25, azim=135)
ax.grid(True)
plt.tight_layout()
plt.savefig("ejercicio14_2.png", dpi=300)
plt.show()