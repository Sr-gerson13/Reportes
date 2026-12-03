%% Ejercicio 5: Secuencia R = Rz(theta) * Rx(phi) * Rx(psi)
clear; clc; close all;

syms phi theta psi real
R_sym = simplify(rotz(theta) * rotx(phi) * rotx(psi));
disp('Matriz simbólica Ejercicio 5:'); pretty(R_sym);

phi_v = deg2rad(45); theta_v = deg2rad(30); psi_v = deg2rad(60);
R1 = rotx(phi_v);
R2 = rotz(theta_v) * R1;
R3 = R2 * rotx(psi_v);
disp('Matriz numérica R (Ej. 5):'); disp(R3);

figure; hold on; grid on; axis equal;
trplot(eye(3), 'frame', '0', 'color', 'k');
trplot(R1, 'frame', '1', 'color', 'b');
trplot(R2, 'frame', '2', 'color', 'g');
trplot(R3, 'frame', '3', 'color', 'r');
title('Ejercicio 5: \phi=45°, \theta=30°, \psi=60°');
view(135, 25);
