%% Ejercicio 8: Rotación pi/2 en X seguida de pi/2 en Y fijo
clear; clc; close all;

R = roty(pi/2) * rotx(pi/2);
disp('Matriz de rotación R (Ej. 8):'); disp(R);

figure; hold on; grid on; axis equal;
trplot(eye(3), 'frame', '0', 'color', 'b');
trplot(R,      'frame', '1', 'color', 'r');
title('Ejercicio 8: Marcos o_0x_0y_0z_0 y o_1x_1y_1z_1');
view(135, 25);
