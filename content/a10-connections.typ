#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/a10-connections.typ": *
#answers-section(<sec:connections>)

#answer[@pr:tangent-submanifolds-transport][
  #run-in[Указание] См. задачу~@pr:induced-connection-projection.
] <ans:tangent-submanifolds-transport>

#answer[@pr:christoffel-polar][Будем считать координату $r$ первой, а координату
  $phi$~— второй. Тогда $Gamma_11^1 = Gamma_12^1 = Gamma_21^1 = 0$,
  $Gamma_22^1 = -r$, $Gamma_11^2 = Gamma_22^2 = 0$,
  $Gamma_12^2 = Gamma_21^2 = 1/r$.] <ans:christoffel-polar>

#answer[@pr:christoffel-conformal][Будем считать, что координата $u$~— первая, а
  координата $v$~— вторая, тогда $Gamma_11^1 = lambda_u/(2 lambda)$,
  $Gamma_12^1 = Gamma_21^1 = lambda_v/(2 lambda)$,
  $Gamma_22^1 = -lambda_u/(2 lambda)$, $Gamma_11^2 = -lambda_v/(2 lambda)$,
  $Gamma_12^2 = Gamma_21^2 = lambda_u/(2 lambda)$,
  $Gamma_22^2 = lambda_v/(2 lambda)$.] <ans:christoffel-conformal>

#answer[@pr:christoffel-sphere][а)~$Gamma_11^1 = Gamma_12^1 = Gamma_21^1 = 0$,
  $Gamma_22^1 = -sin theta cos theta$, $Gamma_11^2 = Gamma_22^2 = 0$,
  $Gamma_21^2 = Gamma_12^2 = ctg theta$. Здесь координата $theta$ считается
  первой, а координата $phi$~— второй;

  б)~$Gamma_11^1 = -(2x)/(1 + x^2 + y^2)$,
  $Gamma_12^1 = Gamma_21^1 = -(2y)/(1 + x^2 + y^2)$,
  $Gamma_22^1 = (2x)/(1 + x^2 + y^2)$, $Gamma_11^2 = (2y)/(1 + x^2 + y^2)$,
  $Gamma_12^2 = Gamma_21^2 = -(2x)/(1 + x^2 + y^2)$,
  $Gamma_22^2 = -(2y)/(1 + x^2 + y^2)$. Здесь координата $x$ считается первой, а
  координата $y$~— второй;

  в)~$Gamma_11^1 = -(2r)/(1 + r^2)$, $Gamma_12^1 = Gamma_21^1 = 0$,
  $Gamma_22^1 = (r^3 - r)/(1 + r^2)$, $Gamma_11^2 = 0$,
  $Gamma_12^2 = Gamma_21^2 = (1 - r^2)/(r(1 + r^2))$, $Gamma_22^2 = 0$. Здесь
  координата $r$ считается первой, а координата $phi$~—
  второй.] <ans:christoffel-sphere>

#answer[@pr:christoffel-lobachevsky][а)~$Gamma_12^1 = Gamma_21^1 = -1/y$,
  $Gamma_11^2 = 1/y$, $Gamma_22^2 = -1/y$,
  $Gamma_11^1 = Gamma_22^1 = Gamma_12^2 = Gamma_21^2 = 0$. Здесь координата $x$
  считается первой, а координата $y$~— второй;

  б)~$Gamma_11^1 = (2x)/(1 - x^2 - y^2)$,
  $Gamma_12^1 = Gamma_21^1 = (2y)/(1 - x^2 - y^2)$,
  $Gamma_22^1 = -(2x)/(1 - x^2 - y^2)$, #source(
    298,
  )$Gamma_11^2 = -(2y)/(1 - x^2 - y^2)$,
  $Gamma_12^2 = Gamma_21^2 = (2x)/(1 - x^2 - y^2)$,
  $Gamma_22^2 = (2y)/(1 - x^2 - y^2)$. Здесь координата $x$ считается первой, а
  координата $y$~— второй;

  в)~$Gamma_11^1 = (2r)/(1 - r^2)$, $Gamma_12^1 = Gamma_21^1 = 0$,
  $Gamma_22^1 = -(r^3 + r)/(1 - r^2)$, $Gamma_11^2 = 0$,
  $Gamma_12^2 = Gamma_21^2 = (1 + r^2)/(r(1 - r^2))$, $Gamma_22^2 = 0$. Здесь
  координата $r$ считается первой, а координата $phi$~—
  второй.] <ans:christoffel-lobachevsky>

#answer[@pr:christoffel-revolution][Будем считать координату $u$ первой, а $v$~—
  второй. Тогда $Gamma_11^1 = (f' f'' + g' g'')/((f')^2 + (g')^2)$,
  $Gamma_12^1 = Gamma_21^1 = 0$, $Gamma_22^1 = -(f' f)/((f')^2 + (g')^2)$,
  $Gamma_11^2 = 0$, $Gamma_12^2 = Gamma_21^2 = f'/f$,
  $Gamma_22^2 = 0$.] <ans:christoffel-revolution>

#answer[@pr:christoffel-pseudosphere][Будем считать координату $u$ первой, а
  координату $v$~— второй. Тогда $Gamma_11^1 = -1/(cos u sin u)$,
  $Gamma_12^1 = Gamma_21^1 = 0$, $Gamma_22^1 = -(sin^3 u)/(cos u)$,
  $Gamma_11^2 = 0$, $Gamma_12^2 = Gamma_21^2 = ctg u$,
  $Gamma_22^2 = 0$.] <ans:christoffel-pseudosphere>

#answer[@pr:christoffel-sh-metric][Будем считать координату $u$ первой, а
  координату $v$~— второй. Тогда
  $Gamma_11^1 = Gamma_12^1 = Gamma_21^1 = Gamma_11^2 = Gamma_22^2 = 0$,
  $Gamma_22^1 = -sh u ch u$,
  $Gamma_12^2 = Gamma_21^2 = cth u$.] <ans:christoffel-sh-metric>

#answer[@pr:christoffel-catenoid][Будем считать координату $u$ первой, а
  координату $v$~— второй. Тогда $Gamma_11^1 = 1/a th u/a$,
  $Gamma_12^2 = Gamma_21^2 = 1/a th u/a$,
  $Gamma_12^1 = Gamma_21^1 = Gamma_11^2 = Gamma_22^2 = 0$,
  $Gamma_22^1 = -a th u/a$.] <ans:christoffel-catenoid>

#answer[@pr:christoffel-helicoid][Будем считать, что координата $u$~— первая, а
  $v$~— вторая. Метрика имеет вид $dd s^2 = dd u^2 + (u^2 + h^2) dd v^2$.
  Символы Кристоффеля равны
  $Gamma_11^1 = Gamma_12^1 = Gamma_21^1 = Gamma_11^2 = Gamma_22^2 = 0$,
  $Gamma_22^1 = -u$,
  $Gamma_12^2 = Gamma_21^2 = u/(u^2 + h^2)$.] <ans:christoffel-helicoid>

#answer[@pr:sphere-transport-equations][а)~Параметризация линии
  $theta = theta_0$, $phi = t$. Уравнения параллельного переноса:
  $
    (dd xi^1)/(dd t) - sin theta_0 cos theta_0 xi^2 = 0, quad
    (dd xi^2)/(dd t) + ctg theta_0 xi^1 = 0.
  $
  Общее решение уравнений:
  $
    xi^1 = -C_1 sin theta_0 cos(t cos theta_0 + C_2), quad
    xi^2 = C_1 sin(t cos theta_0 + C_2);
  $

  б)~параметризация линии $theta = t$, $phi = phi_0$. Уравнения параллельного
  переноса:
  $
    (dd xi^1)/(dd t) = 0, quad (dd xi^2)/(dd t) = -xi^2 ctg t.
  $
  Общее решение уравнений: $xi^1 = C_1$,
  $xi^2 = C_2 1/(sin t)$.] <ans:sphere-transport-equations>

#source(299)#answer[@pr:sphere-parallel-holonomy][#run-in[Указание] См.
  задачу~@pr:cone-holonomy, см. также рис.~@fig:cone-sphere-transport; либо
  воспользоваться результатом предыдущей задачи.] <ans:sphere-parallel-holonomy>

#fig(cone-sphere-transport()) <fig:cone-sphere-transport>

#answer[@pr:revolution-parallel-holonomy][Пусть поверхность образована вращением
  графика функции $f$. Тогда угол $alpha$ между начальным и конечным векторами
  определяется равенством
  $cos alpha = cos (2 pi)/sqrt(1 + f'^2)$.] <ans:revolution-parallel-holonomy>

#answer[@pr:revolution-meridian-transport][а)~#run-in[Указание] Ковариантно
  продифференцировать векторное поле, состоящее из векторов, касательных к
  параллелям.] <ans:revolution-meridian-transport>

#answer[@pr:helicoid-helix-transport][Угол поворота равен
  $(2 pi a)/sqrt(a^2 + h^2)$.] <ans:helicoid-helix-transport>

#answer[@pr:lobachevsky-transport-equations][а)~Параметризация кривой:
  $x(t) = x_0$, $y(t) = t$, $t in (0, +oo)$. Уравнения параллельного переноса:
  $(dd xi^1)/(dd t) - 1/t xi^1 = 0$, $(dd xi^2)/(dd t) - 1/t xi^2 = 0$. Общее
  решение уравнений: $xi^1 = C_1 t$, $xi^2 = C_2 t$;

  б)~параметризация кривой: $x(t) = t$, $y(t) = y_0$, $t in (-oo, +oo)$.
  Уравнения параллельного переноса: $(dd xi^1)/(dd t) - 1/y_0 xi^2 = 0$,
  $(dd xi^2)/(dd t) + 1/y_0 xi^1 = 0$. Общее решение уравнений:
  $
    xi^1 = C_1 sin(t/y_0 + C_2), quad xi^2 = C_1 cos(t/y_0 + C_2).
  $
] <ans:lobachevsky-transport-equations>

#answer[@pr:sphere-closed-curve-holonomy][а)~#run-in[Указание] Заменить сферу на
  конус и воспользоваться результатом задачи~@pr:cone-holonomy.

  б)~#run-in[Указание] Заменить сферу на цилиндр.

  в)~Воспользоваться результатами предыдущих двух
  пунктов.] <ans:sphere-closed-curve-holonomy>

#answer[@pr:sphere-holonomy-area][
  $S = alpha$.
] <ans:sphere-holonomy-area>

#answer[@pr:lobachevsky-holonomy-area][
  $-S = alpha$.
] <ans:lobachevsky-holonomy-area>
