%% Ejercicio 10: Clase UnitQuaternion en Robotics Toolbox
clear; clc; close all;

% 1) Definición de matrices del Ejercicio 9 y conversión a UnitQuaternion
R2_1 = [1, 0, 0; 0, 1/2, -sqrt(3)/2; 0, sqrt(3)/2, 1/2];
R3_1 = [0, 0, -1; 0, 1, 0; 1, 0, 0];

q2_1 = UnitQuaternion(R2_1);      % También: UnitQuaternion.Rx(pi/3)
q3_1 = UnitQuaternion(R3_1);      % También: UnitQuaternion.Ry(-pi/2)

% 2) Composición para hallar q3_2 = (q2_1)^(-1) * q3_1
q3_2 = q2_1.inv() * q3_1;         % Equivalente a inv(q2_1) * q3_1
R3_2_rec = q3_2.R;                % Recuperación de la matriz 3x3

% Verificación de composición directa: q2_1 * q3_2 == q3_1
q3_1_check = q2_1 * q3_2;

% 3) Composición del Ejercicio 8 con cuaterniones elementales
q_ej8 = UnitQuaternion.Ry(pi/2) * UnitQuaternion.Rx(pi/2);

% Muestras en consola
disp('--- Muestras de UnitQuaternion ---');
disp('q2_1 ='); disp(q2_1);
disp('q3_1 ='); disp(q3_1);
disp('q3_2 = q2_1.inv() * q3_1 ='); disp(q3_2);
disp('Matriz R3_2 recuperada desde q3_2.R:'); disp(R3_2_rec);
disp('Verificación q2_1 * q3_2:'); disp(q3_1_check);
disp('q_ej8 ='); disp(q_ej8);
disp('Matriz R del Ej. 8 desde q_ej8.R:'); disp(q_ej8.R);

% 4) Graficación de marcos asociados a los cuaterniones
figure; hold on; grid on; axis equal;
trplot(eye(3), 'frame', '1', 'color', 'k');
q2_1.plot('frame', '2', 'color', 'b');
q3_1.plot('frame', '3', 'color', 'r');
title('Ejercicio 10: Marcos {1}, {2} y {3} con UnitQuaternion');
view(135, 25);

% Interpolación esférica (SLERP) entre identidad y q3_1 (opcional)
figure;
q_ident = UnitQuaternion();
q_interp = q_ident.interp(q3_1, 20); % 20 muestras intermedias
q_interp.animate('frame', 'I');
title('Interpolación SLERP con UnitQuaternion');
