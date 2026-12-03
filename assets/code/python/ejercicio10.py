import matplotlib.pyplot as plt
import numpy as np
from spatialmath import SE3, UnitQuaternion

# Matrices de rotación del Ejercicio 9.
R2_1 = np.array(
    [[1, 0, 0], [0, 1 / 2, -np.sqrt(3) / 2], [0, np.sqrt(3) / 2, 1 / 2]],
    dtype=float,
)
R3_1 = np.array([[0, 0, -1], [0, 1, 0], [1, 0, 0]], dtype=float)

q2_1 = UnitQuaternion(R2_1)
q3_1 = UnitQuaternion(R3_1)

# R3_2 = R2_1^T R3_1, por lo que q3_2 = q2_1^-1 * q3_1.
q3_2 = q2_1.inv() * q3_1
R3_2_rec = q3_2.R
R3_2 = np.array(
    [[0, 0, -1], [np.sqrt(3) / 2, 1 / 2, 0], [1 / 2, -np.sqrt(3) / 2, 0]],
    dtype=float,
)
np.testing.assert_allclose(R3_2_rec, R3_2, atol=1e-12)
np.testing.assert_allclose((q2_1 * q3_2).R, R3_1, atol=1e-12)

# Composición del Ejercicio 8.
q_ej8 = UnitQuaternion.Ry(np.pi / 2) * UnitQuaternion.Rx(np.pi / 2)

print("q2_1 =")
print(q2_1)
print("q3_1 =")
print(q3_1)
print("q3_2 = q2_1.inv() * q3_1 =")
print(q3_2)
print("Matriz R3_2 recuperada:")
print(R3_2_rec)
print("q_ej8 =")
print(q_ej8)
print("Matriz R del Ejercicio 8 desde q_ej8:")
print(q_ej8.R)

fig = plt.figure(figsize=(7.2, 5.4), dpi=300, facecolor="w")
ax = fig.add_subplot(111, projection="3d")
SE3().plot(frame="1", color="k", ax=ax)
q2_1.plot(frame="2", color="b", ax=ax)
q3_1.plot(frame="3", color="r", ax=ax)
ax.set_title("Ejercicio 10: marcos con UnitQuaternion")
ax.view_init(elev=25, azim=135)
ax.grid(True)
plt.tight_layout()
plt.savefig("ejercicio10_2.png", dpi=300)
plt.show()