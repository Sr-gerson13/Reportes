%% Ejercicio 4: Secuencia R = Ry(psi) * Rx(phi) * Rz(theta)
clear; clc; close all;

% Desarrollo simbólico
syms phi theta psi real
R_sym = simplify(roty(psi) * rotx(phi) * rotz(theta));
disp('Matriz simbólica Ejercicio 4:'); pretty(R_sym);

% Evaluación numérica con ángulos propuestos
phi_v = deg2rad(30); theta_v = deg2rad(45); psi_v = deg2rad(60);
R1 = rotx(phi_v);
R2 = R1 * rotz(theta_v);
R3 = roty(psi_v) * R2;
disp('Matriz numérica R (Ej. 4):'); disp(R3);

% Gráfica de los marcos
figure; hold on; grid on; axis equal;
trplot(eye(3), 'frame', '0', 'color', 'k');
trplot(R1, 'frame', '1', 'color', 'b');
trplot(R2, 'frame', '2', 'color', 'g');
trplot(R3, 'frame', '3', 'color', 'r');
title('Ejercicio 4: \phi=30°, \theta=45°, \psi=60°');
view(135, 25);
