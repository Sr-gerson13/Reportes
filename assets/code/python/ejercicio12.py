import matplotlib.pyplot as plt
import numpy as np
from spatialmath import SE3, SO3

k = np.array([1.0, 1.0, 1.0]) / np.sqrt(3)
theta = np.deg2rad(90)

R_toolbox = SO3.AngVec(theta, k)
R_analitica = np.array(
    [
        [1 / 3, 1 / 3 - 1 / np.sqrt(3), 1 / 3 + 1 / np.sqrt(3)],
        [1 / 3 + 1 / np.sqrt(3), 1 / 3, 1 / 3 - 1 / np.sqrt(3)],
        [1 / 3 - 1 / np.sqrt(3), 1 / 3 + 1 / np.sqrt(3), 1 / 3],
    ]
)

np.testing.assert_allclose(R_toolbox.R, R_analitica, atol=1e-12)
print("Matriz desde Robotics Toolbox (SO3.AngVec):")
print(R_toolbox.R)
print("Error máximo respecto al resultado analítico:")
print(np.max(np.abs(R_toolbox.R - R_analitica)))

fig = plt.figure(figsize=(7.2, 5.4), dpi=300, facecolor="w")
ax = fig.add_subplot(111, projection="3d")
SO3().plot(frame="0", color="b", ax=ax)
R_toolbox.plot(frame="1", color="r", ax=ax)
ax.set_title(r"Ejercicio 12: rotación de $90^\circ$ sobre $k=(1,1,1)/\sqrt{3}$")
ax.view_init(elev=25, azim=135)
ax.grid(True)
plt.tight_layout()
plt.savefig("ejercicio12_2.png", dpi=300)
plt.show()