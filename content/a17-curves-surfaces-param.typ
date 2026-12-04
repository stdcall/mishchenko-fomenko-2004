#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/a17-curves-surfaces-param.typ": *
#answers-section(<sec:curves-surfaces-param>)

#answer[@pr:analytic-irregular][а)~Например: $x = t^2$, $y = t^3$. См.
  рис.~@fig:semicubical-parabola.] <ans:analytic-irregular>

#answer[@pr:abs-graph][а)~Например: $x = (t abs(t)^(n - 1))/(ln (1\/t^2))$,
  $y = abs(t)^n/(ln (1\/t^2))$.] <ans:abs-graph>

#answer[@pr:power-curve][а)~$k$~— нечетно и $n != m k$, $m in NN$; б)~$k$~—
  нечетно и $n = k m$, $m in NN$; в)~$k$~— четно.] <ans:power-curve>

#answer[@pr:two-plane-arcs][Если кривизна в точке перехода кривой из одной
  плоскости в другую отлична от нуля, то гладкость не выше $C^1$; если же
  кривизна в этой точке может равняться нулю, то $C^oo$.] <ans:two-plane-arcs>

#answer[@pr:lemniscate-analytic][Один из возможных ответов для аналитической
  параметризации:
  $
    x = a cos phi sqrt(1 + cos^2 phi)/sqrt(2), quad
    y = a cos phi (sin phi)/sqrt(2), quad phi in [0, 2 pi].
  $] <ans:lemniscate-analytic>

#source(315)#fig(semicubical-parabola(), caption: [Нерегулярная кривая с
  аналитической параметризацией]) <fig:semicubical-parabola>

#answer[@pr:lemniscate-deform][Нет. Препятствием является число вращения
  регулярной замкнутой кривой.] <ans:lemniscate-deform>

#answer[@pr:constant-segments][а)~$y^2 = 2 a x - 2 C$~— парабола с осью $O X$ и
  параметром $p = abs(a)$. Кривая обращена вогнутостью влево в случае $a < 0$ и
  вправо в случае $a > 0$; б)~$y = C e^(-x\/a)$; в)~$(x - C)^2 + y^2 = a^2$~—
  окружность радиуса $a$ с центром на оси $O X$.] <ans:constant-segments>

#answer[@pr:tractrix][Условие постоянства длины касательной записывается в виде
  $y sqrt(1 + ((dd x)/(dd y))^2) = a$. Мы будем рассматривать кривую лишь в
  верхней полуплоскости и поэтому положим $abs(y) = y > 0$. Рассмотрим угол
  $phi$, $0 < phi < pi$, определяемый из условия $tg phi = dd y\/dd x$. Заменяя
  $dd x\/dd y$ через $ctg phi$, получим $y\/sin phi = a$ или $y = a sin phi$.
  Отсюда $dd y = a cos phi dd phi$. Но из условия, определяющего угол $phi$,
  следует, что $dd x = ctg phi dd y$. Подставив сюда полученное для $dd y$
  выражение, получим $dd x = a (cos^2 phi)/(sin phi) dd phi$, или
  $dd x = a (1/(sin phi) - sin phi) dd phi$. Интегрируя почленно, найдем
  $x = a (ln tg phi/2 + cos phi) + C$. Уравнение этой кривой можно записать
  иначе:
  $
    x = a/2 ln (a + sqrt(a^2 - y^2))/(a - sqrt(a^2 - y^2)) - sqrt(a^2 - y^2).
  $] <ans:tractrix>

#answer[@pr:witch-agnesi][$y = a^3\/(x^2 + a^2)$; $x = a ctg t$,
  $y = a sin^2 t$.] <ans:witch-agnesi>

#answer[@pr:closed-curve-tangent][#run-in[Указание] Применить теорему Ролля к
  функции $⟨bf(a), bf(r)(t) - bf(r)(t_0)⟩$.] <ans:closed-curve-tangent>

#answer[@pr:rigid-distance-velocities][Использовать тот факт, что
  $abs(bf(r)_2 (t) - bf(r)_1 (t))^2 = "const"$, где $bf(r)_1$, $bf(r)_2$~—
  радиус-векторы движущихся точек, $t$~— время.] <ans:rigid-distance-velocities>

#answer[@pr:parallel-derivative][Положим $bf(r)'/bf(r) = lambda$; $lambda(t)$~—
  непрерывная на сегменте $[a, b]$ функция, сохраняющая определенный знак. Имеем
  $bf(r)' - lambda bf(r) = 0$, откуда $bf(r) = bf(a) e^(integral lambda dd t)$.
  #source(316)Так как производная от функции $e^(integral lambda dd t)$ равна
  $lambda e^(integral lambda dd t)$, то она сохраняет знак на сегменте $[a, b]$,
  т.~е. $e^(integral lambda dd t)$~— монотонная и непрерывная функция
  $t$.] <ans:parallel-derivative>

#answer[@pr:parallel-second-derivative][Применяя метод решения предыдущей
  задачи, будем иметь $bf(r)' = bf(a) e^(integral lambda dd t)$, откуда
  $
    bf(r) = bf(a) integral e^(integral lambda dd t) dd t + bf(b).
  $
  Производная от $integral e^(integral lambda dd t) dd t$ равна
  $e^(integral lambda dd t) > 0$; значит,
  $integral e^(integral lambda dd t) dd t$~— монотонно возрастающая функция от
  $t in [a, b]$.] <ans:parallel-second-derivative>

#run-in[Примечание] Через $[bf(r)]$ будем обозначать вектор, полученный из
$bf(r)$ поворотом на угол $+pi/2$.

#answer[@pr:fixed-centrode][Радиус-вектор $bi(rho)$ произвольной точки
  неподвижной центроиды может быть определен одним из соотношений:
  $bi(rho) = bf(r)_1 + lambda [bf(r)'_1] = bf(r)_2 + mu [bf(r)'_2]$,
  $bf(r)_1 - bf(r)_2 + lambda [bf(r)'_1] = mu [bf(r)'_2]$,
  $⟨bf(r)_1 - bf(r)_2, bf(r)'_2⟩
  + ⟨lambda [bf(r)'_1], bf(r)'_2⟩ = 0$,
  $lambda = (⟨bf(r)_2 - bf(r)_1, bf(r)'_2⟩)/abs(bf(r)'_1 times bf(r)'_2)$.
  Следовательно, $bi(rho) = bf(r)_1 + (⟨bf(r)_2 - bf(r)_1, bf(r)'_2⟩)/abs(
    bf(r)'_1 times bf(r)'_2
  ) [bf(r)'_1]$.

  В координатах:
  $
     xi & = x_1 - ((x_2 - x_1) x'_2 + (y_2 - y_1) y'_2)/(
          x'_1 y'_2 - x'_2 y'_1
          ) y'_1, \
    eta & = y_1 + ((x_2 - x_1) x'_2 + (y_2 - y_1) y'_2)/(
          x'_1 y'_2 - x'_2 y'_1
          ) x'_1.
  $] <ans:fixed-centrode>

#answer[@pr:moving-centrode][Рассмотрим вектор $lambda [bf(r)'_1]$, где
  $lambda = (⟨bf(r)_2 - bf(r)_1, bf(r)'_2⟩)/abs(bf(r)'_1 times bf(r)'_2)$; если
  этот вектор отложить от конца $M_1$ стержня, то его конец попадет в мгновенный
  центр вращения. Проекции вектора $lambda [bf(r)'_1]$ на векторы
  $bf(r)_2 - bf(r)_1$ и $[bf(r)_2 - bf(r)_1]$ соответственно равны:
  $
    (⟨lambda [bf(r)'_1], bf(r)_2 - bf(r)_1⟩)/abs(
      bf(r)_2 - bf(r)_1
    ) quad "и" quad
    (⟨lambda [bf(r)'_1], [bf(r)_2 - bf(r)_1]⟩)/abs(bf(r)_2 - bf(r)_1).
  $
  Поэтому уравнения подвижной центроиды:
  $
    x = (⟨bf(r)_2 - bf(r)_1, bf(r)'_1⟩)/abs(
      bf(r)'_1 times bf(r)'_2
    ) abs(bf(r)'_1 times (bf(r)_2 - bf(r)_1))/abs(bf(r)_2 - bf(r)_1), quad
    y = (⟨bf(r)_2 - bf(r)_1, bf(r)'_2⟩)/abs(
      bf(r)'_1 times bf(r)'_2
    ) (⟨bf(r)'_1, bf(r)_2 - bf(r)_1⟩)/abs(bf(r)_2 - bf(r)_1),
  $
  #source(317)или
  $
    x = (
    ((x_2 - x_1) x'_1 + (y_2 - y_1) y'_1)
    mat(delim: "|", x'_1, y'_1; x_2 - x_1, y_2 - y_1)
    )/(
    mat(delim: "|", x'_1, y'_1; x'_2, y'_2)
    sqrt((x_2 - x_1)^2 + (y_2 - y_1)^2)
    ), \
    y = (
    ((x_2 - x_1) x'_2 + (y_2 - y_1) y'_2)
    ((x_2 - x_1) x'_1 + (y_2 - y_1) y'_1)
    )/(
    mat(delim: "|", x'_1, y'_1; x'_2, y'_2)
    sqrt((x_2 - x_1)^2 + (y_2 - y_1)^2)
    ).
  $] <ans:moving-centrode>

#answer[@pr:rod-velocity][$bf(R) = bf(r)_1 + xi bf(a) + eta [bf(a)]$, где
  $bf(a) = bf(r)_2 - bf(r)_1$, $xi = "const"$, $eta = "const"$ (точка $M$ жестко
  связана со стержнем); $bf(R)' = bf(r)'_1 + xi bf(a)' + eta [bf(a)']$. Так как
  $abs(bf(a)) = abs(bf(r)_2 - bf(r)_1) = "const"$, то $bf(a)' perp bf(a)$;
  значит, $bf(a)' = s [bf(a)]$, $bf(r)'_2 - bf(r)'_1 = s [bf(r)_2 - bf(r)_1]$,
  $⟨bf(r)'_2 - bf(r)'_1, [bf(r)'_1]⟩
  = s ⟨[bf(r)_2 - bf(r)_1], [bf(r)'_1]⟩$, $⟨[bf(r)'_1], bf(r)'_2⟩
  = ⟨s(bf(r)_2 - bf(r)_1), bf(r)'_1⟩$, $s = abs(bf(r)'_1 times bf(r)'_2)/(
  ⟨bf(r)_2 - bf(r)_1, bf(r)'_1⟩
  ) = 1/lambda$. Итак: $bf(a)' = 1/lambda [bf(a)]$,
  $[bf(a)'] = -1/lambda bf(a)$,
  $bf(R)' = bf(r)'_1 + xi/lambda [bf(a)] - eta/lambda bf(a)
  = 1/lambda (lambda bf(r)'_1 + xi [bf(a)] - eta bf(a))$. С другой стороны,
  $
    bf(r) = bf(R) - bi(rho) = bf(r)_1 + xi bf(a) + eta [bf(a)] - bf(r)_1
    - lambda [bf(r)'_1] = xi bf(a) + eta [bf(a)] - lambda [bf(r)'_1], \
    [bf(r)] = lambda bf(r)'_1 + xi [bf(a)] - eta bf(a),
  $
  значит, $bf(R)' = 1/lambda [bf(r)]$, $omega = 1/lambda$.] <ans:rod-velocity>

#answer[@pr:conjugate-diameters-envelope][$x^2/(a\/sqrt(2))^2
  + y^2/(b\/sqrt(2))^2 = 1$, где $a$ и $b$~— полуоси данного
  эллипса.] <ans:conjugate-diameters-envelope>

#answer[@pr:constant-area-envelope][$x y = plus.minus s\/2$, где $s$~— данная
  площадь.] <ans:constant-area-envelope>

#answer[@pr:parabola-segment-envelope][$y = a x^2 + root(3, (9 a s^2)/16)$, где
  парабола задается уравнением $y = a x^2$, а $s$~— площадь
  сегмента.] <ans:parabola-segment-envelope>

#answer[@pr:perimeter-envelope][$(x - l/(cos (alpha\/2)))^2 + y^2
  = (l tg alpha/2)^2$, где $alpha$~— данный угол, $l$~— полупериметр
  треугольника.] <ans:perimeter-envelope>

#answer[@pr:chord-circles-envelope][$x^2/a^2 + y^2/(2 a^2) = 1$, где $a$~—
  радиус данной окружности.] <ans:chord-circles-envelope>

#answer[@pr:ellipses-axes-sum-envelope][$bf(r) = (l cos^3 v, l sin^3 v)$, где
  $l$~— заданная сумма полуосей.] <ans:ellipses-axes-sum-envelope>

#answer[@pr:circle-mirror-caustic][$x = a/4 (3 cos v - cos 3 v)$,
  $y = a/4 (3 sin v - sin 3 v)$~— эпициклоида.] <ans:circle-mirror-caustic>

#answer[@pr:ellipses-area-envelope][$x y = plus.minus c\/(2 pi)$, где $c$~—
  заданная площадь.] <ans:ellipses-area-envelope>

#source(318)#answer[@pr:focal-circles-envelope][$(x - c)^2 + y^2 = 4 a^2$, где
  $a$~— большая полуось эллипса,
  $c = sqrt(a^2 - b^2)$.] <ans:focal-circles-envelope>

#answer[@pr:circles-on-curve-envelope][$bi(rho)
  = bf(r) plus.minus a [bf(r)']/abs(bf(r)')$.] <ans:circles-on-curve-envelope>

#answer[@pr:normals-envelope][$bi(rho) = bf(r) + [bf(r)'] abs(bf(r)')^2/abs(
    bf(r)' times bf(r)''
  )$; в координатах:
  $
    xi = x - y' (x'^2 + y'^2)/(x' y'' - x'' y'), quad
    eta = y + x' (x'^2 + y'^2)/(x' y'' - x'' y').
  $] <ans:normals-envelope>

#answer[@pr:circle-point-caustic][Кардиоида.] <ans:circle-point-caustic>

#answer[@pr:tangent-normal-plane-1][$(x + 1)\/2 = (y - 13)\/3 = z\/6$;
  $2 x + 3 y + 6 z - 37 = 0$.] <ans:tangent-normal-plane-1>

#answer[@pr:tangent-normal-plane-2][Для указанной точки $A$ имеем: $t = -1$.

  Касательная прямая: $(x - 3)\/6 = (y + 7)\/(-17) = (z - 2)\/7$.

  Нормальная плоскость:
  $6 x - 17 y + 7 z - 151 = 0$.] <ans:tangent-normal-plane-2>

#answer[@pr:tangent-normal-plane-3][Для указанной точки $A$ имеем: $t = 1$. Так
  как $bf(r)'(1) = bf(0)$, а $bf(r)''(1) = (2, 2, 12) != bf(0)$, то направление
  касательной определяется этим последним вектором или коллинеарным ему
  $(1, 1, 6)$.

  Касательная прямая: $(x - 2)\/1 = y\/1 = (z + 2)\/6$.

  Нормальная плоскость: $x + y + 6 z + 10 = 0$.] <ans:tangent-normal-plane-3>

#answer[@pr:intersection-tangent][Уравнение касательной:
  $
    X = x + lambda mat(
      delim: "|",
      (partial F_1)/(partial y), (partial F_1)/(partial z);
      (partial F_2)/(partial y), (partial F_2)/(partial z)
    ), quad
    Y = y + lambda mat(
      delim: "|",
      (partial F_1)/(partial z), (partial F_1)/(partial x);
      (partial F_2)/(partial z), (partial F_2)/(partial x)
    ), \
    Z = z + lambda mat(
      delim: "|",
      (partial F_1)/(partial x), (partial F_1)/(partial y);
      (partial F_2)/(partial x), (partial F_2)/(partial y)
    ).
  $
  Нормальная плоскость:
  $
    mat(
      delim: "|",
      X - x, Y - y, Z - z;
      (partial F_1)/(partial x), (partial F_1)/(partial y),
      (partial F_1)/(partial z);
      (partial F_2)/(partial x), (partial F_2)/(partial y),
      (partial F_2)/(partial z)
    ) = 0.
  $] <ans:intersection-tangent>

#answer[@pr:helix-arc-length][$s = 5 a t$.] <ans:helix-arc-length>

#answer[@pr:cycloid-space-length][$s = 8 a sqrt(2)$.] <ans:cycloid-space-length>

#answer[@pr:cubic-arc-length][$s = 9 a$.] <ans:cubic-arc-length>

#source(319)#answer[@pr:closed-curve-length][$s = 10$. Кривая имеет четыре точки
  возврата с изменением знака $dd s\/dd t$ в точках $t = 0$, $pi\/2$, $pi$,
  $3 pi\/2$.] <ans:closed-curve-length>

#answer[@pr:line-family-envelope][Необходимое и достаточное условие:
  $bf(e)' != bf(0)$, $(bi(rho)', bf(e), bf(e)') = 0$. Уравнение огибающей:
  $bf(r) = bi(rho) - (⟨bi(rho)', bf(e)'⟩)/abs(bf(e)')^2
  bf(e)$.] <ans:line-family-envelope>

#answer[@pr:cylinder-param][$bf(r) = bi(rho) + v bf(e)$.] <ans:cylinder-param>

#answer[@pr:cone-param][$bf(r) = v bi(rho)$.] <ans:cone-param>

#answer[@pr:tangent-surface-param][$bf(r) = bi(rho)
  + v bi(rho)'$.] <ans:tangent-surface-param>

#answer[@pr:tube-param][$bf(r)(s, phi) = bi(rho)(s) + a bf(n)(s) cos phi
  + a bf(b)(s) sin phi$, где $bf(n)(s)$ и $bf(b)(s)$~— главная нормаль и
  бинормаль соответственно.] <ans:tube-param>

#answer[@pr:revolution-param][$bf(r)(u, v) = (phi(v) cos u, phi(v) sin u,
    psi(v))$. В частном случае:
  $bf(r) = (f(v) cos u, f(v) sin u, v)$.] <ans:revolution-param>

#answer[@pr:helix-normals-surface][Если уравнение винтовой линии задано в виде
  $
    bi(rho) = (a cos u, a sin u, b u),
  $
  то $bf(n) = (-cos u, -sin u, 0)$~— вектор главной нормали. Отсюда искомое
  уравнение
  $
    bf(r) = bi(rho) - lambda bf(n) = ((a + lambda) cos u, (a + lambda) sin u,
      b u) = (v cos u, v sin u, b u)
  $
  задает прямой геликоид.] <ans:helix-normals-surface>

#answer[@pr:principal-normals-surface][$bf(r) = bi(rho)(s) + lambda bf(n)(s)$,
  где $bf(n)(s)$~— главная нормаль.] <ans:principal-normals-surface>

#answer[@pr:turning-line-surface][Векторы $bf(n) = (cos u, sin u, 0)$ и
  $bf(k) = (0, 0, 1)$ определяют нормальную плоскость к окружности
  $bi(rho) = (a cos u, a sin u, 0)$. Вектор, лежащий в нормальной плоскости и
  наклоненный под углом $u$ к вектору $bf(n)$, есть вектор
  $bi(alpha) = bf(n) cos u + bf(k) sin u$. Поэтому уравнение искомой поверхности
  $
    bf(r) = bi(rho) + v bi(alpha) = (a cos u + v cos^2 u,
      a sin u + v sin u cos u, v sin u).
  $
  Исключая параметры $u$ и $v$, находим
  $
    x = ctg u (a sin u + z cos u), quad y = (a sin u + z cos u), \
    x/y = ctg u, quad y^2/(sin^2 u) = (a + z ctg u)^2, quad
    y^2 (1 + x^2/y^2) = (a + (x z)/y)^2.
  $
  Итак, $y^2 (x^2 + y^2) = (a y + x z)^2$~— поверхность четвертого
  порядка.] <ans:turning-line-surface>

#answer[@pr:translation-surface][$bf(R)(u, v) = 1/2 (bf(r)(u)
    + bi(rho)(v))$.] <ans:translation-surface>

#answer[@pr:conoid-ellipse][Уравнение данной прямой $bf(r)_1 = (u, 0, h)$.
  Уравнение эллипса $bf(r)_2 = (a cos v, b sin v, 0)$. Далее,
  $bf(r)_1 - bf(r)_2 = (u - a cos v, -b sin v, h)$. Отсюда #source(320)при
  $u - a cos v = 0$ имеем $bf(r)_1 - bf(r)_2 = (0, -b sin v, h)$. Искомое
  уравнение коноида:
  $
    bf(r) = (a cos v, b sin v, 0) + lambda (0, -b sin v, h)
    = (a cos v, b(1 - lambda) sin v, lambda h).
  $
  Исключая параметры $lambda$ и $v$, получим уравнение коноида в неявном виде:
  $
    (1 - x^2/a^2) (z/h - 1)^2 - y^2/b^2 = 0.
  $] <ans:conoid-ellipse>

#answer[@pr:conoid-equation][$bf(r)_1 = (a, 0, u)$,
  $bf(r)_2 = (0, v, v^2/(2 p))$, $bf(r)_1 - bf(r)_2 = (a, -v, u - v^2/(2 p))$.
  Если $u - v^2/(2 p) = 0$, то $bf(r)_1 - bf(r)_2 = (a, -v, 0)$. Отсюда
  $
    bf(r) = (0, v, v^2/(2 p)) + lambda (a, -v, 0)
    = (a lambda, v(1 - lambda), v^2/(2 p)),
  $
  или $a^2 y^2 = 2 p z (x - a)^2$.] <ans:conoid-equation>

#answer[@pr:cylindroid-circles][Параметрические уравнения данных окружностей:
  $
    bf(r)_1 = (a(1 + cos u), 0, a sin u), quad
    bf(r)_2 = (0, a(1 + cos v), a sin v).
  $
  Находим: $bf(r)_1 - bf(r)_2 = (a(1 + cos u), -a(1 + cos v),
    a(sin u - sin v))$. Имеем $sin u - sin v = 0$, откуда: 1)~$v = u + 2 k pi$,
  2)~$v = pi - u + 2 k pi$. В первом случае
  $bf(r)_1 - bf(r)_2 = (a(1 + cos u), -a(1 + cos u), 0)$ параллелен
  $(1, -1, 0)$. Таким образом, получаем эллиптический цилиндр
  #multline[$
    bi(rho)(u, lambda) = (a(1 + cos u), 0, a sin u) + lambda (1, -1, 0) = \
    = (a(1 + cos u) + lambda, -lambda, a sin u).
  $]
  Во втором случае $bf(r)_1 - bf(r)_2 = (a(1 + cos u), -a(1 - cos u), 0)$, и
  вторая поверхность, составляющая данный цилиндроид, определяется уравнением
  #multline[$
    bf(R)(u, lambda) = (a(1 + cos u), 0, a sin u)
    + lambda (a(1 + cos u), -a(1 - cos u), 0) = \
    = (a(1 + lambda)(1 + cos u), -a lambda (1 - cos u), a sin u).
  $]
  Исключая параметры $lambda$ и $u$, получим:
  $
    z^4 + z^2 ((x - y)^2 - 2 a(x + y)) + 4 a^2 x y = 0.
  $] <ans:cylindroid-circles>

#answer[@pr:ruled-parabolas][$bf(r)_1 = (u^2/(2 p), u, 0)$,
  $bf(r)_2 = ((-v^2)/(2 p), 0, v)$,
  $bf(r)_1 - bf(r)_2 = ((u^2 + v^2)/(2 p), u, -v)$. Условие коллинеарности
  вектора $bf(r)_1 - bf(r)_2$ и плоскости $y - z = 0$ дает #source(
    321,
  )$u + v = 0$, $v = -u$, $bf(r)_1 - bf(r)_2 = (u^2/p, u, u)$. Искомое
  уравнение:
  $
    bf(r)(u, v) = (u^2/(2 p), u, 0) + v (u^2/p, u, u)
    = (u^2/(2 p) (1 + 2 v), u(1 + v), u v).
  $
  Исключая параметры $u$ и $v$, получим $y^2 - z^2 = 2 p x$~— гиперболический
  параболоид.] <ans:ruled-parabolas>

#answer[@pr:ruled-axis-curve][Уравнение оси $O z$ имеет вид
  $bf(r)_1 = (0, 0, u)$; уравнение данной кривой~—
  $
    bf(r)_2 (v) = (b cos v, b sin v, a^3/(b^2 cos v sin v)).
  $
  Отсюда
  $
    bf(r)_2 - bf(r)_1 = (b cos v, b sin v, a^3/(b^2 cos v sin v) - u), quad
    u = a^3/(b^2 cos v sin v), \
    bf(r)_2 - bf(r)_1 = (b cos v, b sin v, 0),
  $
  тогда
  #multline[$
    bf(r) = (0, 0, a^3/(b^2 cos v sin v)) + lambda (b cos v, b sin v, 0) = \
    = (lambda b cos v, lambda b sin v, a^3/(b^2 cos v sin v)).
  $]
  Исключая параметры $lambda$ и $v$, получим:
  $b^2 x y z = a^3 (x^2 + y^2)$.] <ans:ruled-axis-curve>

#answer[@pr:ruled-line-curve][Из условия
  $⟨bf(a) + u bf(b) - bi(rho), bf(n)⟩ = 0$ находим
  $u = (⟨bf(n), bi(rho) - bf(a)⟩)/(
  ⟨bf(n), bf(b)⟩
  )$. Отсюда
  $
    bf(R) = bi(rho) + lambda (bf(a) + u bf(b) - bi(rho))
    = (1 - lambda) bi(rho) + lambda (bf(a) + (
      ⟨bf(n), bi(rho) - bf(a)⟩
      )/(⟨bf(n), bf(b)⟩) bf(b)).
  $] <ans:ruled-line-curve>

#answer[@pr:ruled-two-ellipses][Возьмем уравнения данных эллипсов в виде
  $
    bf(r)_1 = (a, b cos u, c sin u), quad bf(r)_2 = (-a, c cos v, b sin v).
  $
  Вектор $bf(r)_1 - bf(r)_2 = (2 a, b cos u - c cos v, c sin u - b sin v)$
  параллелен плоскости $x O y$, поэтому $c sin u - b sin v = 0$. Отсюда
  $
    sin v = c/b sin u, quad cos v = plus.minus 1/b sqrt(b^2 - c^2 sin^2 u), \
    bf(r)_1 - bf(r)_2 = (2 a, b cos u plus.minus c/b sqrt(b^2 - c^2 sin^2 u),
      0).
  $
  #source(322)Искомое уравнение:
  $
    bf(R) = (a, b cos u, c sin u) + v (2 a,
      b cos u plus.minus c/b sqrt(b^2 - c^2 sin^2 u), 0)
  $
  или
  $
    bf(R) = (a + 2 a v,
      b cos u + v (b cos u plus.minus c/b sqrt(b^2 - c^2 sin^2 u)),
      c sin u).
  $] <ans:ruled-two-ellipses>

#answer[@pr:ruled-cubic-axis][Уравнение оси $O z$: $bf(p) = (0, 0, v)$. Находим:
  $
    bi(rho) - bf(p) = (u, u^2, u^3 - v), quad u^3 - v = 0, quad
    bf(p) = (0, 0, u^3).
  $
  Искомое уравнение:
  $
    bf(r) = bf(p) + v(bi(rho) - bf(p)) = (0, 0, u^3) + v(u, u^2, 0)
    = (u v, u^2 v, u^3).
  $] <ans:ruled-cubic-axis>

#answer[@pr:ruled-circle-plane][$bf(r) = (b v, a v cos u,
    (b + a cos u)(1 - v) + a sin u)$.] <ans:ruled-circle-plane>

#answer[@pr:ruled-circle-two-lines][Уравнения данных прямых:
  $bi(rho) = (u, 1, 1)$ и $bf(p) = (1, v, 0)$. Уравнение прямой, проходящей
  через две произвольные точки этих прямых, имеет вид
  $bf(r) = (1, v, 0) + lambda (u - 1, 1 - v, 1)$#ed-note[В книге было
    $bf(r) = (1, v, 0) + lambda (u, 1, 1)$; эта прямая не проходит через точку
    $(u, 1, 1)$, и полученная из нее итоговая прямая
    $bf(r) = (1 + psi (1 + tg phi/2), -sin phi - psi (1 + sin phi), -psi)$,
    вообще говоря, не пересекает окружность: при $phi = pi\/2$ она пересекает
    плоскость $x O z$ в точке $(0, 0, 1\/2)$.]. Для точки пересечения этой
  прямой с плоскостью $x O z$ имеем: $v + lambda (1 - v) = 0$,
  $bf(r) = (1 + lambda (u - 1), 0, lambda)$. Эта точка должна лежать на
  окружности $x = cos phi$, $y = 0$, $z = sin phi$. Следовательно,
  $1 + lambda (u - 1) = cos phi$, $lambda = sin phi$, откуда
  $u = 1 - (1 - cos phi)/(sin phi) = 1 - tg phi/2$,
  $v = lambda/(lambda - 1) = -(sin phi)/(1 - sin phi)$. Остается составить
  уравнения прямой, проходящей через точки $(1 - tg phi/2, 1, 1)$ и
  $(1, -(sin phi)/(1 - sin phi), 0)$. В результате получаем:
  #multline[$
    bf(r) = (1, -(sin phi)/(1 - sin phi), 0) + \
    + psi ((1, -(sin phi)/(1 - sin phi), 0) - (1 - tg phi/2, 1, 1)) = \
    = (1 + psi tg phi/2, -(psi + sin phi)/(1 - sin phi), -psi).
  $]] <ans:ruled-circle-two-lines>

#answer[@pr:developable-helicoid][$bf(r) = (a(cos v - u sin v),
    a(sin v + u cos v), b(u + v))$.] <ans:developable-helicoid>

#answer[@pr:lemniscate-cone][$c^2 (x^2 + y^2)^2
  = a^2 (x^2 - y^2)(z + c)^2$.] <ans:lemniscate-cone>

#answer[@pr:screw-surface][Будем считать, что в плоскости $pi$ заданы
  прямоугольные декартовы координаты $(xi, eta)$. Тогда уравнение кривой
  $bi(rho) = bi(rho)(u)$ можно записать в координатной форме: $xi = xi(u)$,
  $eta = eta(u)$. Кроме того, предположим, что прямая $A B$ представляет собой
  ось $z$ в пространстве и что по ней скользит ось $eta$ движущейся плоскости
  $pi$. При надлежащем выборе осей $x$, $y$ и положительных направлений на
  координатных осях имеем:
  $
    bf(R)(u, v) = (xi(u) cos v, xi(u) sin v, eta(u) + a v).
  $] <ans:screw-surface>

#source(323)#answer[@pr:tube-surface][$bf(R)(u, v) = bf(r)(u) + a bf(n)(u) cos v
  + a bf(b)(u) sin v$, где $bf(n)$ и $bf(b)$~— главная нормаль и бинормаль
  кривой $bf(r) = bf(r)(u)$; точки $(u, v)$ и $(u, v + 2 pi)$
  отождествляются.] <ans:tube-surface>

#answer[@pr:normals-through-point][Возьмем точку пересечения нормалей за начало
  отсчета радиус-векторов. Тогда $⟨bf(r), bf(r)_u⟩ = 0$, $⟨bf(r), bf(r)_v⟩ = 0$,
  откуда $abs(bf(r))^2 = "const"$. Следовательно, данная поверхность~— сфера или
  часть сферы.] <ans:normals-through-point>

#answer[@pr:tetrahedron-volume][Объем тетраэдра равен
  $9 a^3\/2$.] <ans:tetrahedron-volume>

#answer[@pr:intercepts-squares][Касательная плоскость:
  $x/(u sin v) + y/(u cos v) + z/sqrt(a^2 - u^2) = a^2$. Искомая сумма равна
  $a^6$.] <ans:intercepts-squares>

#answer[@pr:conoid-tangent-ellipse][Уравнения линии пересечения в криволинейных
  координатах: $u = u_1 cos(v + v_1)\/cos 2 v_1$ (кроме образующей $v = v_1$),
  где $u_1$, $v_1$~— координаты точки касания; параметрические уравнения той же
  линии в декартовых координатах:
  $
    x = u_1 (cos (v + v_1))/(cos 2 v_1) cos v, quad
    y = u_1 (cos (v + v_1))/(cos 2 v_1) sin v, quad z = a sin 2 v.
  $
  Уравнение ее проекции на плоскость $x y$:
  $
    x^2 + y^2 = u_1/(cos 2 v_1) (x cos v_1 - y sin v_1).
  $
  Поскольку проекция есть окружность, то сама линия (плоская линия) есть
  эллипс.] <ans:conoid-tangent-ellipse>

#answer[@pr:homogeneous-tangent-planes][Уравнение касательной плоскости:
  $
    Z - x f = (f - y/x f') (X - x) + (Y - y) f'
  $
  или $Z = (f - y/x f') X + Y f'$, т.~е. все касательные плоскости проходят
  через одну точку~— начало координат. Впрочем, это ясно и из того, что данное
  уравнение определяет конус с вершиной в начале координат ($z$~— однородная
  функция от $x$ и $y$).] <ans:homogeneous-tangent-planes>

#answer[@pr:helicoid-tangent-plane][Касательная плоскость:
  $k x sin u - k y cos u + v z - k u v = 0$; нормаль:
  $bf(r) = (v cos u + lambda k sin u, v sin u - lambda k cos u,
    k u + lambda v)$.] <ans:helicoid-tangent-plane>

#answer[@pr:cubic-surface-tangent-plane][$X/x + Y/y + Z/z
  = 3$.] <ans:cubic-surface-tangent-plane>

#answer[@pr:tangent-surface-planes][Пусть уравнение кривой $gamma$ имеет вид
  $bi(rho) = bi(rho)(s)$. Уравнение поверхности:
  $bf(r) = bi(rho) + lambda bf(v)$, где $bf(v)$~— единичный вектор, касательный
  к кривой $gamma$. Находим:
  $
    (partial bf(r))/(partial s) = bf(v) + lambda k bf(n), quad
    (partial bf(r))/(partial lambda) = bf(v), quad
    (partial bf(r))/(partial lambda) times (partial bf(r))/(partial s)
    = lambda k bf(b);
  $
  #source(324)при $s = "const"$ (т.~е. в точках одной и той же касательной) этот
  вектор имеет неизменное направление (ибо тогда $bf(b) = "const"$). Отсюда
  также следует, что касательной плоскостью к такой поверхности во всех точках
  кривой $gamma$ является соприкасающаяся плоскость этой
  кривой.] <ans:tangent-surface-planes>

#answer[@pr:normals-surface-tangent-plane][Уравнение поверхности:
  $bf(r) = bi(rho) + lambda bf(n)$;
  $
    (partial bf(r))/(partial s) = bf(v) + lambda (-k bf(v)
      + kappa.alt bf(b)), quad
    (partial bf(r))/(partial lambda) = bf(n), quad
    (partial bf(r))/(partial s) times (partial bf(r))/(partial lambda)
    = (1 - lambda k) bf(b) - lambda kappa.alt bf(v).
  $
  Уравнение касательной плоскости:
  $⟨bf(R) - bi(rho) - lambda bf(n), bf(b) - lambda k bf(b)
    - lambda kappa.alt bf(v)⟩ = 0$, или
  $⟨bf(R), (1 - lambda k) bf(b) - lambda kappa.alt bf(v)⟩
  - ⟨bi(rho), (1 - lambda k) bf(b) - lambda kappa.alt bf(v)⟩
  = 0$. Уравнение нормали:
  $bf(R) = bi(rho) + lambda bf(n) + xi ((1 - lambda k) bf(b)
    - lambda kappa.alt bf(v))$.] <ans:normals-surface-tangent-plane>

#answer[@pr:binormals-surface-tangent-plane][Уравнение поверхности:
  $bf(r) = bi(rho) + lambda bf(b)$;
  $
    (partial bf(r))/(partial s) = bf(v) - lambda kappa.alt bf(n), quad
    (partial bf(r))/(partial lambda) = bf(b), quad
    (partial bf(r))/(partial s) times (partial bf(r))/(partial lambda)
    = -bf(n) - lambda kappa.alt bf(v).
  $
  Уравнение касательной плоскости:
  $⟨bf(R) - bi(rho) - lambda bf(b), bf(n) + lambda kappa.alt bf(v)⟩ = 0$, или
  $⟨bf(R) - bi(rho), bf(n) + lambda kappa.alt bf(v)⟩ = 0$. Уравнение нормали:
  $bf(R) = bi(rho) + lambda bf(b)
  + xi (bf(n) + lambda kappa.alt bf(v))$.] <ans:binormals-surface-tangent-plane>

#answer[@pr:normals-meet-line][Если $bf(a)$~— направляющий вектор заданной
  прямой и начало радиус-векторов взято на этой прямой, то векторы $bf(r)$,
  $bf(a)$ и $(partial bf(r))/(partial u) times (partial bf(r))/(partial v)$
  лежат в одной плоскости и
  $
    ⟨bf(r), bf(a) times ((partial bf(r))/(partial u)
        times (partial bf(r))/(partial v))⟩ = 0.
  $
  Отсюда
  $
    ⟨bf(r), (partial bf(r))/(partial u)⟩
    ⟨bf(a), (partial bf(r))/(partial v)⟩
    - ⟨bf(r), (partial bf(r))/(partial v)⟩
    ⟨bf(a), (partial bf(r))/(partial u)⟩ = 0.
  $
  Но это равенство можно записать в виде равенства нулю функционального
  определителя:
  $
    (partial abs(bf(r))^2)/(partial u)
    (partial ⟨bf(a), bf(r)⟩)/(partial v)
    - (partial abs(bf(r))^2)/(partial v)
    (partial ⟨bf(a), bf(r)⟩)/(partial u) = 0.
  $
  Отсюда следует, что между величинами $abs(bf(r))^2$ и $⟨bf(a), bf(r)⟩$
  существует функциональная зависимость $abs(bf(r))^2 = f(⟨bf(a), bf(r)⟩)$.
  Выбирая ось $O z$ вдоль вектора $bf(a)$, получаем поверхность вращения
  $x^2 + y^2 = f(z)$.] <ans:normals-meet-line>

#answer[@pr:ellipsoids-envelope][Огибающая: $4 z^2 (x^2/a^2 + y^2/b^2) = c^2$;
  ребро возврата мнимо.] <ans:ellipsoids-envelope>

#answer[@pr:chord-spheres-envelope][Огибающая:
  $x^2 + a^2/(a^2 + b^2) y^2 + z^2 = a^2$.] <ans:chord-spheres-envelope>

#answer[@pr:circle-chord-spheres][Огибающая:
  $(x^2 + y^2 + z^2 - x)^2 = x^2 + y^2$; ребро возврата вырождается в точку
  $(0, 0, 0)$.] <ans:circle-chord-spheres>

#source(325)#answer[@pr:two-parabolas-planes][Взяв уравнения парабол в виде
  $y^2 = 2 p x$, $z = 0$ и $y^2 = 2 q z$, $x = 0$, получим уравнение огибающей в
  виде $y^2 = 2 p x + 2 q z$~— параболический цилиндр с параметром
  $sqrt(p^2 + q^2)$.] <ans:two-parabolas-planes>

#answer[@pr:canal-surface-envelope][Дифференцируя выражение
  $abs(bf(R) - bi(rho))^2 = a^2$ по $s$, получим $⟨bf(R) - bi(rho), bf(v)⟩ = 0$.
  Отсюда $bf(R) - bi(rho) = lambda bf(b) + mu bf(n)$. Так как
  $abs(bf(R) - bi(rho))^2 = a^2$, то $lambda^2 + mu^2 = a^2$ и можно положить
  $lambda = a cos phi$, $mu = a sin phi$. Таким образом, уравнение огибающей:
  $
    bf(R) = bi(rho) + a(bf(b) cos phi + bf(n) sin phi).
  $] <ans:canal-surface-envelope>

#answer[@pr:canal-surface-edge][Ребро возврата представляет собой кривую, точки
  которой получаются при пересечении осей кривизны кривой $bi(rho) = bi(rho)(s)$
  с соответствующими сферами данного семейства сфер.] <ans:canal-surface-edge>

#answer[@pr:circle-spheres-envelope][Уравнение семейства:
  $(x - b cos phi)^2 + (y - b sin phi)^2 + z^2 - a^2 = 0$. Огибающая~— тор
  (поверхность четвертого порядка):
  $
    (x^2 + y^2 + z^2 + b^2 - a^2)^2 - 4 b^2 (x^2 + y^2) = 0.
  $
  Это уравнение получается при исключении $phi$ из уравнений $F = 0$ и
  $(partial F)/(partial phi) = 0$. Ребро возврата в случае $a > b$ вырождается в
  две точки $(0, 0, plus.minus sqrt(a^2 - b^2))$, а в случае $a = b$ вырождается
  в одну точку $(0, 0, 0)$.] <ans:circle-spheres-envelope>

#answer[@pr:cubic-spheres-envelope][Уравнение семейства:
  $x^2 + y^2 + z^2 - 2 u^3 x - 2 u^2 y - 2 u z = 0$. Исключая $u$ из этого
  уравнения и уравнения $3 u^2 x + 2 u y + z = 0$, найдем огибающую:
  #multline[$
    3 x(9 x(x^2 + y^2 + z^2) + 2 z y)^2
    + 2 y(9 x(x^2 + y^2 + z^2) + 2 z y) times \
    times (12 x z - 4 y^2) + z(12 x z - 4 y^2)^2 = 0.
  $]
  Ребро возврата найдем, присоединяя к двум указанным выше уравнениям еще
  уравнение $6 u x + 2 y = 0$. Отсюда $u = -y\/3 x$, и уравнение ребра возврата:
  $
    27 x^2 (x^2 + y^2 + z^2) - 4 y^3 + 18 x y z = 0, quad y^2 - 3 x z = 0.
  $
  Ребро возврата можно получить и в параметрической форме:
  $
    bf(r) = ((2 u^3)/(9 u^4 + 9 u^2 + 1), (-6 u^4)/(9 u^4 + 9 u^2 + 1),
      (6 u^5)/(9 u^4 + 9 u^2 + 1)).
  $] <ans:cubic-spheres-envelope>

#answer[@pr:ellipsoids-sum-envelope][$x^(2\/3) + y^(2\/3) + z^(2\/3)
  = l^(2\/3)$.] <ans:ellipsoids-sum-envelope>

#answer[@pr:intercepts-squares-surface][$x^(2\/3) + y^(2\/3) + z^(2\/3)
  = a^(2\/3)$.] <ans:intercepts-squares-surface>

#answer[@pr:tetrahedron-surface][$x y z = 2 a^3\/9$.] <ans:tetrahedron-surface>

#answer[@pr:planes-envelope-quadratic][Огибающая: $y^2 = 4 x z$; ребро возврата
  вырождается в точку, совпадающую с началом
  координат.] <ans:planes-envelope-quadratic>

#source(326)#answer[@pr:planes-envelope-trig][Ребро возврата~— винтовая линия:
  $
    x = C cos alpha, quad y = C sin alpha, quad z = C alpha.
  $] <ans:planes-envelope-trig>

#answer[@pr:osculating-planes-envelope][Пусть $bi(rho) = bi(rho)(s)$~— уравнение
  данной кривой. Уравнение семейства соприкасающихся плоскостей
  $⟨bf(r) - bi(rho), bf(b)⟩ = 0$. Дифференцируя по $s$, получим
  $⟨bf(r) - bi(rho), bf(n)⟩ = 0$. Характеристикой является касательная:
  $⟨bf(r) - bi(rho), bf(b)⟩ = 0$, $⟨bf(r) - bi(rho), bf(n)⟩ = 0$. Огибающая:
  $bf(r) = bi(rho) + lambda bf(v)$~— поверхность, образованная касательными к
  данной кривой. Дифференцируя соотношение $⟨bf(r) - bi(rho), bf(n)⟩ = 0$ еще
  раз, получим $⟨bf(r) - bi(rho), bf(v)⟩ = 0$. Отсюда и из соотношений
  $⟨bf(r) - bi(rho), bf(b)⟩ = 0$, $⟨bf(r) - bi(rho), bf(n)⟩ = 0$ имеем
  $bf(r) = bi(rho)$, т.~е. ребром возврата является данная
  кривая.] <ans:osculating-planes-envelope>

#answer[@pr:normal-planes-envelope][Характеристики~— оси кривизны данной кривой.
  Огибающая~— поверхность, образованная осями кривизны. Ребро возврата~— кривая,
  описываемая центрами соприкасающихся сфер данной
  кривой.] <ans:normal-planes-envelope>

#answer[@pr:planes-family-envelope][$⟨bf(r), bf(n)'⟩ + D'
  = 0$, $bf(r) = alpha bf(n) + beta bf(n)' + lambda bf(n) times bf(n)'$,
  $alpha = ⟨bf(r), bf(n)⟩ = -D$, $beta = (⟨bf(r), bf(n)'⟩)/abs(bf(n)')^2
  = -D'/abs(bf(n)')^2$. Уравнение огибающей:
  $bf(r) = -D bf(n) - (D' bf(n)')/abs(bf(n)')^2 + lambda bf(n) times bf(n)'$
  (параметры $u$ и $lambda$). Характеристики~— прямые $u = "const"$. Ребро
  возврата определим, разрешая уравнения $⟨bf(r), bf(n)⟩ + D = 0$,
  $⟨bf(r), bf(n)'⟩ + D' = 0$, $⟨bf(r), bf(n)''⟩ + D'' = 0$ относительно $bf(r)$:
  #multline[$
    bf(r) = (
    ⟨bf(r), bf(n)⟩ (bf(n)' times bf(n)'')
    + ⟨bf(r), bf(n)'⟩ (bf(n)'' times bf(n))
    + ⟨bf(r), bf(n)''⟩ (bf(n) times bf(n)')
    )/((bf(n), bf(n)', bf(n)'')) = \
    = -(D bf(n)' times bf(n)'' + D' bf(n)'' times bf(n)
    + D'' bf(n) times bf(n)')/((bf(n), bf(n)', bf(n)'')).
  $]] <ans:planes-family-envelope>

#answer[@pr:developable-two-parabolas][Огибающая семейства плоскостей,
  касательных к обеим параболам. Уравнение семейства:
  $
    X alpha - 2 a Y - (alpha^2/(2 b) + (4 a^3)/(b alpha)) Z
    + (4 a^3)/alpha = 0,
  $
  где $alpha$~— параметр семейства.] <ans:developable-two-parabolas>

#answer[@pr:developable-check-1][Вектор нормали
  $bf(n) = (u + v)(bf(i) sin v - bf(j) cos v + bf(k))$ параллелен вектору
  $bf(i) sin v - bf(j) cos v + bf(k)$, который не меняется, если параметр $v$
  сохраняет постоянное значение. Отсюда линии $v = "const"$~— прямолинейные
  образующие поверхности, а линия $u + v = 0$~— ребро возврата, так как во
  всякой ее точке модуль вектора $bf(n)$ обращается в
  нуль.] <ans:developable-check-1>

#source(327)#answer[@pr:paraboloid-constant-angle][Уравнение кривой:
  $u = "const"$; ребро возврата:
  $
    x = 2(a - b) u cos^3 v, quad y = 2(b - a) u sin^3 v, \
    z = 2 u^2 ((a - 2 b) cos^2 v + (b - 2 a) sin^2 v).
  $] <ans:paraboloid-constant-angle>

#answer[@pr:developable-along-cylinder][$x = 3 t$, $y = -3 t^2\/b$,
  $z = -t^3\/a b$.] <ans:developable-along-cylinder>

#answer[@pr:developable-two-circles][Искомая развертывающаяся поверхность
  огибает семейство плоскостей
  $
    X x + Y sqrt(a^2 - x^2) + Z sqrt(a^4/b^2 - x^2) = a^2,
  $
  где $x$~— параметр семейства.] <ans:developable-two-circles>
