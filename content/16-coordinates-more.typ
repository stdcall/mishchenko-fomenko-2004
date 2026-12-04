#import "main-defs.typ": *
#import "statements.typ": *
#part() <ch:part-2>
#source(109)

#section[Системы координат (дополнительные задачи)] <sec:coordinates-more>

В задачах~@pr:bipolar-cylindrical–@pr:oblate-spheroidal-jacobian:

а)~найдите координатные поверхности и координатные линии;

б)~вычислите определители
$
  abs((partial x_i)/(partial u_j)), quad abs((partial u_i)/(partial x_j))
$
и установите, в каких точках пространства $RR^3$ нарушается взаимная
однозначность соответствия между криволинейными и прямоугольными декартовыми
координатами для перечисленных ниже криволинейных систем координат $u_1$, $u_2$,
$u_3$ пространства $RR^3$;

в)~являются ли эти системы координат ортогональными?

#problem[Для биполярной системы координат, определяемой равенствами
  $
    x_1 = (a sh u_1)/(ch u_1 - cos u_2), quad
    x_2 = (a sin u_2)/(ch u_1 - cos u_2), quad
    x_3 = u_3,
  $
  где $a$~— постоянный множитель.] <pr:bipolar-cylindrical>

#problem[Для бисферической системы координат, определяемой равенствами
  $
    x_1 = (c sin u_1 cos u_3)/(ch u_2 - cos u_1), quad
    x_2 = (c sin u_1 sin u_3)/(ch u_2 - cos u_1), quad
    x_3 = (c sh u_2)/(ch u_2 - cos u_1),
  $
  где $c$~— постоянный множитель, $0 <= u_1 < pi$, $-oo < u_2 < oo$,
  $-pi < u_3 <= pi$.] <pr:bispherical>

#problem[Для системы вытянутых сфероидальных координат, определяемой равенствами
  $
    x_1 = c u_1 u_2, quad x_2 = c sqrt((u_1^2 - 1)(1 - u_2^2)) cos u_3, \
    x_3 = c sqrt((u_1^2 - 1)(1 - u_2^2)) sin u_3,
  $
  где $abs(u_1) >= 1$, $-1 <= u_2 <= 1$, $0 <= u_3 < 2 pi$, $c$~— постоянный
  множитель.] <pr:prolate-spheroidal-jacobian>

#source(110)#problem[Для системы сплюснутых сфероидальных координат,
  определяемой равенствами
  $
    x_1 = c u_1 u_2 sin u_3, quad
    x_2 = c sqrt((u_1^2 - 1)(1 - u_2^2)), quad
    x_3 = c u_1 u_2 cos u_3,
  $
  где $abs(u_1) >= 1$, $-1 <= u_2 <= 1$,
  $0 <= u_3 < 2 pi$.] <pr:oblate-spheroidal-jacobian>

#problem[Преобразовать выражение
  $
    y^2 (partial^2 V)/(partial x^2) - 2 x y (partial^2 V)/(partial x partial y)
    + x^2 (partial^2 V)/(partial y^2) - x (partial V)/(partial x)
    - y (partial V)/(partial y) + V
  $
  к полярным координатам $r$, $phi$, т.~е. $x = r cos phi$,
  $y = r sin phi$.] <pr:polar-operator-transform>

#problem[Преобразовать выражение
  $
    (partial^2 V)/(partial x^2) + 2 x y^2 (partial V)/(partial x)
    + 2(y - y^3) (partial V)/(partial y) + x^2 y^2 V = 0
  $
  к новым координатам $u$, $v$ таким, что $x = u v$, $y = 1/v$. Найти область
  определения и область значения этой системы
  координат.] <pr:uv-equation-transform>

#problem[Вычислите оператор Лапласа
  $(partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2)$ в системе
  координат $(u, v)$ такой, что $w = ln ln z$, где $w = x + i y$,
  $z = u + i v$.] <pr:laplacian-log-log>

#problem[Вычислите оператор Лапласа
  $(partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2)$ в системе
  координат $(u, v)$ такой, что $w = ln ln (z - z_1)/(z - z_2)$, где
  $w = x + i y$, $z = u + i v$.] <pr:laplacian-log-log-ratio>

#problem[Вычислите оператор Лапласа
  $(partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2)$ в системе
  координат $(u, v)$ такой, что $w = z^3 - 3 z^2 + 1$, где $w = x + i y$,
  $z = u + i v$.] <pr:laplacian-cubic>
