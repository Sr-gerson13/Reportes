import matplotlib.pyplot as plt
import numpy as np
from spatialmath import SE3

R = SE3.Rz(np.pi / 2) * SE3.Ry(0) * SE3.Rz(np.pi / 4)
print("Matriz de rotación R (Ej. 15):")
print(R.R)
print("Dirección de x_1 respecto al marco inercial:")
print(R.R[:, 0])

fig = plt.figure(figsize=(7.2, 5.4), dpi=300, facecolor="w")
ax = fig.add_subplot(111, projection="3d")
SE3().plot(frame="0", color="b", ax=ax)
R.plot(frame="1", color="r", ax=ax)
ax.set_title(r"Ejercicio 15: ángulos de Euler ZYZ $(\pi/2, 0, \pi/4)$")
ax.view_init(elev=25, azim=135)
ax.grid(True)
plt.tight_layout()
plt.savefig("ejercicio15_2.png", dpi=300)
plt.show()