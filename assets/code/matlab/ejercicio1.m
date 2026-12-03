%% Ejercicio 1: Invariancia del producto punto
clear; clc; close all;

v1_1 = [1; 2; 0];
v2_1 = [3; -1; 2];
R1_0 = rotz(pi/2); % Matriz de rotación 90 grados en Z

v1_0 = R1_0 * v1_1;
v2_0 = R1_0 * v2_1;

prod_marco1 = v1_1' * v2_1;
prod_marco0 = v1_0' * v2_0;

fprintf('Producto punto en marco {1}: %.4f\n', prod_marco1);
fprintf('Producto punto en marco {0}: %.4f\n', prod_marco0);

% Gráfica de los marcos y vectores
figure; hold on; grid on; axis equal;
trplot(eye(3), 'frame', '0', 'color', 'b', 'length', 3);
trplot(R1_0,   'frame', '1', 'color', 'r', 'length', 2.5);
quiver3(0,0,0, v1_0(1), v1_0(2), v1_0(3), 0, 'k', 'LineWidth', 2);
quiver3(0,0,0, v2_0(1), v2_0(2), v2_0(3), 0, 'm', 'LineWidth', 2);
legend('v_1', 'v_2');
title('Ejercicio 1: Invariancia del producto punto');
view(135, 25);
