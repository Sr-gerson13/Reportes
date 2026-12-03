%% Ejercicio 15: Ángulos de Euler ZYZ (pi/2, 0, pi/4)
clear; clc; close all;

R = eul2r(pi/2, 0, pi/4); % Convención ZYZ en RTB
disp('Matriz de rotación R (Ej. 15):'); disp(R);
disp('Dirección de x_1 respecto al marco inercial:'); disp(R(:,1));

figure; hold on; grid on; axis equal;
trplot(eye(3), 'frame', '0', 'color', 'b');
trplot(R,      'frame', '1', 'color', 'r');
title('Ejercicio 15: Ángulos de Euler ZYZ (\pi/2, 0, \pi/4)');
view(135, 25);
