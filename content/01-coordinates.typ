#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/01-coordinates.typ": *
#part() <ch:part-1>
#source(9)

#section[Системы координат] <sec:coordinates>

#theory[
  Рассмотрим область $U$ пространства $RR^n$, в котором заданы декартовы
  координаты $(x^1, dots, x^n)$. Предположим, что в другом экземпляре
  пространства $RR^n$ с координатами $(q^1, dots, q^n)$ задана область $V$ и
  установлено взаимно однозначное соответствие между точками областей $U$ и $V$.
  В этом случае для задания точки области $U$ мы можем использовать набор чисел
  $(q^1, dots, q^n)$~— декартовы координаты соответствующей точки области $V$.
  Будем говорить, что $(q^1, dots, q^n)$ являются _криволинейными координатами в
  области $U$_, если:
  + функции
    $
      x^i = x^i (q^1, dots, q^n),
    $
    задающие взаимно однозначное соответствие между точками областей $U$ и $V$,
    имеют непрерывные производные всех порядков в области $V$;
  + якобиан $J = abs((partial x^i)/(partial q^j))$ отличен от 0 во всех точках
    области $V$.
  Заметим, что в подавляющем большинстве случаев достаточно предполагать, что
  функции $x^i (q^1, dots, q^n)$ имеют непрерывные производные до третьего
  порядка включительно.

  Из определения криволинейных координат следует, что обратные функции
  $q^i (x^1, dots, x^n)$ также имеют непрерывные производные всех порядков в
  области $U$, причем якобиан $J' = abs((partial q^i)/(partial x^j))$ отличен от
  нуля (он равен $J^(-1)$).

  Функции $x^i = x^i (q^1, dots, q^n)$ удобно рассматривать одновременно для
  всех $i = 1, dots, n$, используя для этого вектор-функцию
  $
    bf(r) = bf(r)(q^1, dots, q^n), quad "где" quad bf(r) = (x^1, dots, x^n).
  $

  В области $U$ условия $q^i = "const"$ определяют $n$ семейств _координатных
  гиперповерхностей_. Координатные гиперповерхности одного и того же семейства
  не пересекаются.

  Любые $n - 1$ координатных гиперповерхностей, принадлежащих различным
  семействам, пересекаются по некоторой кривой. Такие кривые называются
  _координатными_. Будем также называть их _координатными линиями_.

  #source(10)Векторы $bf(r)_k = (partial bf(r))/(partial q^k)$ имеют направления
  касательных к координатным линиям. В каждой точке области $U$ эти векторы
  линейно независимы. Они определяют в окрестности некоторой точки
  $M(q^1, q^2, dots, q^n)$ бесконечно малый вектор
  $
    dd bf(r) = sum_(i=1)^n bf(r)_i dd q^i.
  $
  Квадрат его длины, выраженный в криволинейных координатах, определяется из
  равенства
  $
    dd s^2 = ⟨ dd bf(r), dd bf(r) ⟩
    = lr(
      ⟨ sum_(i=1)^n bf(r)_i dd q^i,
        sum_(j=1)^n bf(r)_j dd q^j ⟩
    )
    = sum_(i, j=1)^n g_(i j) dd q^i dd q^j,
  $
  где $⟨ thin, ⟩$~— скалярное произведение в $RR^n$.

  Величины $g_(i j) = g_(j i) = ⟨ bf(r)_i, bf(r)_j ⟩$ определяют метрику в
  криволинейной системе координат $(q^1, dots, q^n)$.

  _Ортогональной криволинейной системой координат_ называется такая система
  координат, для которой
  $
    g_(i j) = ⟨ bf(r)_i, bf(r)_j ⟩ = cases(
      0\, quad & i != j\,,
      H_i^2\, quad & i = j.
    )
  $
  Величины $H_i > 0$ называются коэффициентами Ламе. Они равны модулям длин
  векторов $bf(r)_i$:
  $
    H_i = abs(bf(r)_i) = sqrt(
      ((partial x^1)/(partial q^i))^2 + ((partial x^2)/(partial q^i))^2
      + dots + ((partial x^n)/(partial q^i))^2
    ).
  $
  Квадрат линейного элемента в ортогональных криволинейных координатах задается
  выражением
  $
    dd s^2 = H_1^2 (dd q^1)^2 + H_2^2 (dd q^2)^2 + dots + H_n^2 (dd q^n)^2.
  $
]

В задачах~@pr:polar-generalized–@pr:cube-coordinates:

а)~установите формулы, выражающие криволинейные координаты точки плоскости
$RR^2$ через декартовы и обратно;

б)~найдите координатные линии;

в)~подсчитайте определители
$
  mat(
    delim: "|",
    (partial x_1)/(partial u_1), (partial x_1)/(partial u_2);
    (partial x_2)/(partial u_1), (partial x_2)/(partial u_2)
  ), quad
  mat(
    delim: "|",
    (partial u_1)/(partial x_1), (partial u_1)/(partial x_2);
    (partial u_2)/(partial x_1), (partial u_2)/(partial x_2)
  )
$
#source(11)и выясните, в каких точках плоскости $RR^2$ нарушается взаимная
однозначность соответствия между криволинейными и декартовыми координатами точки
на плоскости для следующих криволинейных координат $(u_1, u_2)$.

#problem[Для обобщенной полярной системы координат, определяемой равенством
  $x_1/a_1 + i x_2/a_2 = u_1 e^(i u_2)$, где $0 <= u_1 < oo$, $-pi < u_2 <= pi$,
  $a_1 > 0$, $a_2 > 0$. При каких условиях эти координаты совпадают с обычными
  полярными?] <pr:polar-generalized>

#problem[Для эллиптической системы координат, определяемой равенством
  $x_1 + i x_2 = ch(u_1 + i u_2)$, где $0 <= u_1 < oo$,
  $-pi < u_2 <= pi$.] <pr:elliptic-plane>

#problem[Для параболической системы координат, определяемой равенством
  $x_1 + i x_2 = (u_1 + i u_2)^2$, где $-oo < u_1 < oo$,
  $0 <= u_2 < oo$.] <pr:parabolic-plane>

#problem[Для биполярной системы координат, определяемой равенством
  $x_1 + i x_2 = th((u_1 + i u_2)/2)$, где $-oo < u_1 < oo$, $-pi < u_2 <= pi$,
  без точек $(u_1 = 0, u_2 = pi) = (x_1 = x_2 = oo)$,
  $(u_1 = +oo) = (x_1 = 1, x_2 = 0)$,
  $(u_1 = -oo) = (x_1 = -1, x_2 = 0)$.] <pr:bipolar>

#problem[Для системы координат, определяемой равенством
  $x_1 + i x_2 = (u_1 + i u_2)^3$, где $u_2 >= 0$,
  $u_1 sqrt(3) + u_2 >= 0$.] <pr:cube-coordinates>

В задачах~@pr:cylindrical-generalized–@pr:toroidal:

а)~найдите координатные поверхности и координатные линии;

б)~подсчитайте определители $abs((partial x_i)/(partial u_j))$,
$abs((partial u_i)/(partial x_j))$ и установите, в каких точках пространства
$RR^3$ нарушается взаимная однозначность соответствия между криволинейными и
прямоугольными декартовыми координатами для следующих криволинейных систем
координат $u_1$, $u_2$, $u_3$ пространства $RR^3$;

в)~являются ли эти системы координат ортогональными?

#problem[Для обобщенной цилиндрической системы координат, определяемой
  равенствами
  $
    x_1 = a_1 u_1 cos u_2, quad x_2 = a_2 u_1 sin u_2, quad x_3 = u_3,
  $
  где $u_1 >= 0$, $0 < u_2 <= 2 pi$, $-oo < u_3 < oo$, $a_1 > 0$, $a_2 > 0$ (см.
  рис.~@fig:cylindrical-system).] <pr:cylindrical-generalized>

#problem[Для обобщенной сферической системы координат, определяемой равенствами
  $
    x_1 = a_1 u_1 sin u_2 cos u_3, quad x_2 = a_2 u_1 sin u_2 sin u_3, quad
    x_3 = a_3 u_1 cos u_2,
  $
  где $u_1 >= 0$, $0 <= u_2 <= pi$, $0 <= u_3 < 2 pi$, $a_1 > 0$, $a_2 > 0$,
  $a_3 > 0$ (см. рис.~@fig:spherical-system).] <pr:spherical-generalized>

#fig(cylindrical-system(), caption: [Цилиндрическая система координат,
  $a_1 = a_2 = 1$]) <fig:cylindrical-system>

#fig(spherical-system(), caption: [Сферическая система координат,
  $a_1 = a_2 = a_3 = 1$]) <fig:spherical-system>

#fig(ellipsoidal-system(), caption: [Эллипсоидальная система
  координат]) <fig:ellipsoidal-system>

#fig(ellipsoidal-system-parts(), caption: [Эллипсоидальная система
  координат]) <fig:ellipsoidal-system-parts>

#source(13)#problem[Для эллипсоидальной системы координат, определяемой
  равенствами
  $
    x_1^2 & = ((a_1 - u_1)(a_1 - u_2)(a_1 - u_3))/((a_2 - a_1)(a_3 - a_1)), \
    x_2^2 & = ((a_2 - u_1)(a_2 - u_2)(a_2 - u_3))/((a_3 - a_2)(a_1 - a_2)), \
    x_3^2 & = ((a_3 - u_1)(a_3 - u_2)(a_3 - u_3))/((a_1 - a_3)(a_2 - a_3)),
  $
  где $a_1 > a_2 > a_3 > 0$, $u_1 < a_3 < u_2 < a_2 < u_3 < a_1$ (см.
  рис.~@fig:ellipsoidal-system,
  @fig:ellipsoidal-system-parts).] <pr:ellipsoidal>

#source(14)#problem[Для параболической системы координат, определяемой
  равенствами $x_1 = u_1 u_2 cos u_3$, $x_2 = u_1 u_2 sin u_3$,
  $x_3 = 1/2 (u_1^2 - u_2^2)$, где $0 <= u_1 < oo$, $0 <= u_2 < oo$,
  $-pi < u_3 <= pi$.] <pr:parabolic-space>

#problem[Для системы вырожденных эллипсоидальных координат, определяемой
  равенствами $x_1 = sh u_1 sin u_2 cos u_3$, $x_2 = sh u_1 sin u_2 sin u_3$,
  $x_3 = ch u_1 cos u_2$, где $0 <= u_1 < oo$, $0 <= u_2 <= pi$,
  $-pi < u_3 <= pi$ (см.
  рис.~@fig:prolate-spheroidal-system).] <pr:prolate-spheroidal>

#fig(prolate-spheroidal-system(), caption: [Вырожденная эллипсоидальная система
  координат]) <fig:prolate-spheroidal-system>

#problem[Для системы вырожденных эллипсоидальных координат, определяемой
  равенствами $x_1 = ch u_1 sin u_2 cos u_3$, $x_2 = ch u_1 sin u_2 sin u_3$,
  $x_3 = sh u_1 cos u_2$, где $0 <= u_1 < oo$, $0 <= u_2 <= pi$,
  $-pi < u_3 <= pi$ (см.
  рис.~@fig:oblate-spheroidal-system).] <pr:oblate-spheroidal>

#problem[Для системы тороидальных координат, определяемой равенствами
  $
    x_1 = (sh u_1 cos u_3)/(ch u_1 - cos u_2), quad
    x_2 = (sh u_1 sin u_3)/(ch u_1 - cos u_2), quad
    x_3 = (sin u_2)/(ch u_1 - cos u_2),
  $
  где $0 <= u_1 < oo$, $-pi < u_2 <= pi$, $-pi < u_3 <= pi$ (см.
  рис.~@fig:toroidal-system).] <pr:toroidal>

#fig(oblate-spheroidal-system(), caption: [Вырожденная эллипсоидальная система
  координат]) <fig:oblate-spheroidal-system>

#fig(toroidal-system(), caption: [Тороидальная система
  координат]) <fig:toroidal-system>

#source(16)#problem[Преобразовать выражение
  $y (partial z)/(partial x) - x (partial z)/(partial y)$ к новым координатам
  $u$, $v$, связанным с $x$, $y$ соотношениями $u = x$, $v = x^2 + y^2$.
  Проверьте, действительно ли предложенная система $u$, $v$ является
  криволинейной системой координат. Укажите ее область определения и область
  значений.] <pr:angular-derivative>

#problem[Преобразовать к полярным координатам $x = r cos phi$, $y = r sin phi$
  выражения:

  а)~$x (partial u)/(partial y) - y (partial u)/(partial x)$;
  б)~$x (partial u)/(partial x) - y (partial u)/(partial y)$;
  в)~$((partial u)/(partial x))^2 + ((partial u)/(partial y))^2$;
  г)~$(partial^2 u)/(partial x^2) + (partial^2 u)/(partial y^2)$ (оператор
  Лапласа).] <pr:polar-expressions>

#problem[Преобразовать выражение
  $(partial^2 z)/(partial x^2) - a^2 (partial^2 z)/(partial y^2)$ к новым
  координатам $u$, $v$, где $u = y + a x$, $v = y - a x$. При каких $a$
  предложенная замена дает регулярную систему координат?] <pr:wave-operator>

#problem[Преобразовать выражение
  $(partial^2 z)/(partial x^2) + (partial^2 z)/(partial y^2) + k^2 z = 0$ к
  новым координатам $u$, $v$, где $x = 1/2 (u^2 - v^2)$,
  $y = u v$.] <pr:helmholtz-parabolic>

#problem[Преобразовать к сферическим координатам $r$, $theta$, $phi$, связанным
  с $x$, $y$, $z$ равенствами $x = r sin theta cos phi$,
  $y = r sin theta sin phi$, $z = r cos theta$, следующие выражения:

  а)~$((partial V)/(partial x))^2 + ((partial V)/(partial y))^2
  + ((partial V)/(partial z))^2$;
  б)~$(partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2)
  + (partial^2 V)/(partial z^2)$.] <pr:spherical-expressions>

#problem[Пусть $x = f(u, v)$, $y = phi(u, v)$~— такая система координат, что
  $(partial f)/(partial u) = (partial phi)/(partial v)$,
  $(partial f)/(partial v) = -(partial phi)/(partial u)$. Докажите, что
  выполнено соотношение
  $
    (partial^2 V)/(partial u^2) + (partial^2 V)/(partial v^2)
    = ((partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2))
    (((partial f)/(partial u))^2 + ((partial f)/(partial v))^2).
  $
] <pr:conformal-laplacian>

#problem[Вычислите оператор Лапласа
  $(partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2)
  + (partial^2 V)/(partial z^2)$ в цилиндрической системе координат $r$, $phi$,
  $z$ такой, что $x = r cos phi$, $y = r sin phi$,
  $z = z$.] <pr:laplacian-cylindrical>

#problem[Покажите, что при переходе от декартовых координат $x$, $y$ к полярным
  координатам $rho$, $phi$ условия Коши--Римана
  $(partial u)/(partial x) = (partial v)/(partial y)$,
  $(partial u)/(partial y) = -(partial v)/(partial x)$ принимают вид
  $(partial u)/(partial rho) = 1/rho (partial v)/(partial phi)$,
  $(partial v)/(partial rho)
  = -1/rho (partial u)/(partial phi)$.] <pr:cauchy-riemann-polar>

#source(17)#problem[Вычислите оператор Лапласа
  $(partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2)$ в системе
  координат $u$, $v$ такой, что $w = z^2$, где $w = x + i y$,
  $z = u + i v$.] <pr:laplacian-square>

#problem[Вычислите оператор Лапласа
  $(partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2)$ в системе
  координат $u$, $v$ такой, что $w = a ch z$, где $w = x + i y$,
  $z = u + i v$.] <pr:laplacian-cosh>

#problem[Вычислите оператор Лапласа
  $(partial^2 V)/(partial x^2) + (partial^2 V)/(partial y^2)$ в системе
  координат $u$, $v$ такой, что $w = e^z$, где $w = x + i y$,
  $z = u + i v$.] <pr:laplacian-exp>
