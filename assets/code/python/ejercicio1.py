import matplotlib.pyplot as plt
import numpy as np
from spatialmath import SE3

# Vectores en el marco {1}
v1_1 = np.array([1.0, 2.0, 0.0])
v2_1 = np.array([3.0, -1.0, 2.0])

# Transformación homogénea 4x4 (rotación de pi/2 en Z) y matriz de rotación 3x3
T1_0 = SE3.Rz(np.pi / 2)
R1_0 = T1_0.R

# Expresar vectores en el marco {0}
v1_0 = R1_0 @ v1_1
v2_0 = R1_0 @ v2_1

# Producto punto en ambos marcos
prod_marco1 = float(np.dot(v1_1, v2_1))
prod_marco0 = float(np.dot(v1_0, v2_0))

print("--- EJERCICIO 1 ---")
print(f"Producto punto en marco {{1}}: {prod_marco1:.4f}")
print(f"Producto punto en marco {{0}}: {prod_marco0:.4f}")

# Gráfica 3D
fig = plt.figure(figsize=(7.2, 5.4), dpi=300, facecolor="w")
ax = fig.add_subplot(111, projection="3d")

SE3().plot(frame="0", color="b", length=2.8, ax=ax)
T1_0.plot(frame="1", color="r", length=2.2, ax=ax)

h1 = ax.quiver(0, 0, 0, v1_0[0], v1_0[1], v1_0[2], color="k", linewidth=2.2, label="v_1")
h2 = ax.quiver(0, 0, 0, v2_0[0], v2_0[1], v2_0[2], color="m", linewidth=2.2, label="v_2")

ax.set_xlim([-3, 3.5])
ax.set_ylim([-2, 3.5])
ax.set_zlim([-0.5, 3.5])
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title(r"Ejercicio 1: Invariancia del producto punto ($\mathbf{v}_1 \cdot \mathbf{v}_2 = 1$)")
ax.view_init(elev=25, azim=135)
ax.legend(handles=[h1, h2], loc="upper right")
ax.grid(True)

plt.tight_layout()
plt.savefig("ejercicio1_2.png", dpi=300)
plt.show()
