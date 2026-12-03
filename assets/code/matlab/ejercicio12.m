%% Ejercicio 12: Comprobación de R_{k,theta} con angvec2r
clear; clc; close all;

k = (1/sqrt(3)) * [1; 1; 1];
theta = deg2rad(90);

R_toolbox = angvec2r(theta, k); % Comando RTB para eje-ángulo
R_analitica = [1/3, 1/3-1/sqrt(3), 1/3+1/sqrt(3); ...
               1/3+1/sqrt(3), 1/3, 1/3-1/sqrt(3); ...
               1/3-1/sqrt(3), 1/3+1/sqrt(3), 1/3];

disp('R desde Robotics Toolbox (angvec2r):'); disp(R_toolbox);
disp('Error máximo |R_toolbox - R_analitica|:');
disp(max(max(abs(R_toolbox - R_analitica))));

figure; hold on; grid on; axis equal;
trplot(eye(3),    'frame', '0', 'color', 'b', 'length', 1);
trplot(R_toolbox, 'frame', '1', 'color', 'r', 'length', 1);

% Dibujar el eje de rotación k
quiver3(0, 0, 0, k(1), k(2), k(3), 1.2, 'g', 'LineWidth', 2, 'MaxHeadSize', 0.3);

axis([-1.2 1.2 -1.2 1.2 -1.2 1.2]);
xlabel('X'); ylabel('Y'); zlabel('Z');
title('Ejercicio 12: Rotación Eje-Ángulo R_{k, 90°}');
view(135, 25);
