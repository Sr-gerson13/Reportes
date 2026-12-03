%% Ejercicio 6: Secuencia R = Rz(alpha) * Rx(phi) * Rz(theta) * Rx(psi)
clear; clc; close all;

syms phi theta psi alpha real
R_sym = simplify(rotz(alpha) * rotx(phi) * rotz(theta) * rotx(psi));
disp('Matriz simbólica Ejercicio 6:'); pretty(R_sym);

phi_v = deg2rad(30); theta_v = deg2rad(45);
psi_v = deg2rad(60); alpha_v = deg2rad(20);
R1 = rotx(phi_v);
R2 = R1 * rotz(theta_v);
R3 = R2 * rotx(psi_v);
R4 = rotz(alpha_v) * R3;
disp('Matriz numérica R (Ej. 6):'); disp(R4);

figure; hold on; grid on; axis equal;
trplot(eye(3), 'frame', '0', 'color', 'k');
trplot(R4, 'frame', '4', 'color', 'r');
title('Ejercicio 6: Marco inicial {0} y final {4}');
view(135, 25);
