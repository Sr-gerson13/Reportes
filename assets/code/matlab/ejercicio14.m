%% Ejercicio 14: Rotación 90° en y0 y luego 45° en z1
clear; clc; close all;

R = roty(deg2rad(90)) * rotz(deg2rad(45));
disp('Matriz de rotación R (Ej. 14):'); disp(R);

figure; hold on; grid on; axis equal;
trplot(eye(3), 'frame', '0', 'color', 'b');
trplot(R,      'frame', '2', 'color', 'r');
title('Ejercicio 14: R = Ry(90°) * Rz(45°)');
view(135, 25);
