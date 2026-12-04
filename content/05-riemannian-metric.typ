#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/05-riemannian-metric.typ": *
#section[Риманова метрика] <sec:riemannian-metric>

#problem[Вычислить первую квадратичную форму следующих поверхностей:
  #enum(numbering: letter-item)[$bf(r)(u, v) = (a cos u cos v, a sin u cos v,
      a sin v)$ (сфера, рис.~@fig:first-form-sphere);][$bf(r)(u, v) = (a cos u
      cos v, b sin u cos v, c sin v)$ (эллипсоид,
    рис.~@fig:first-form-ellipsoid);][$bf(r)(u, v) = (a v cos u, b v sin u,
      c v)$ (конус, рис.~@fig:first-form-cone);][$bf(r)(u, v) = (a cos u,
      b sin u, c v)$ (цилиндр, рис.~@fig:first-form-cylinder).]
] <pr:first-form-surfaces>

#figures[
  #fig(sphere-surface(), caption: [Сфера]) <fig:first-form-sphere>
  #fig(ellipsoid-surface(), caption: [Эллипсоид]) <fig:first-form-ellipsoid>
]

#figures[
  #fig(cone-surface(), caption: [Конус]) <fig:first-form-cone>
  #fig(cylinder-surface(), caption: [Цилиндр]) <fig:first-form-cylinder>
]

#problem[Вычислить первую квадратичную форму следующих поверхностей (здесь $s$~—
  натуральный параметр на кривой $bi(rho)(s)$):
  #enum(numbering: letter-item)[$bf(r)(s, lambda) = bi(rho)(s) + lambda bf(e)$,
    $bf(e) = "const"$ (цилиндрическая поверхность,
    рис.~@fig:cylindrical-surface);][$bf(r)(s, v) = v bi(rho)(s)$ (коническая
    поверхность);][$bf(r)(s, lambda) = bi(rho)(s) + lambda bf(e)(s)$
    ($abs(bf(e)(s)) = 1$) (линейчатая поверхность,
    рис.~@fig:ruled-surface);][$bf(r)(s, phi) = bi(rho)(s) + bf(n)(s) cos phi
    + bf(b)(s) sin phi$ (каналовая поверхность,
    рис.~@fig:canal-surface);][$bf(r)(u, v) = (phi(v) cos u, phi(v) sin u,
      psi(v))$ (поверхность вращения);][$bf(r)(u, v) = ((a + b cos v) cos u,
      (a + b cos v) sin u, b sin v)$ (тор);][$bf(r)(u, v) = (u cos v, u sin v,
      a v)$ (геликоид);][$bf(r)(s, lambda) = bi(rho)(s) + lambda bf(n)(s)$
    (поверхность главных нормалей);][#source(39)$bf(r)(s, lambda)
    = bi(rho)(s) + lambda bf(b)(s)$ (поверхность бинормалей);][$bf(r)(z, phi)
    = (a ch z/a cos phi, a ch z/a sin phi, z)$ (катеноид,
    рис.~@fig:catenoid-surface).]
] <pr:first-form-curve-surfaces>

#figures[
  #fig(cylindrical-surface(), caption: [Цилиндрическая
    поверхность]) <fig:cylindrical-surface>
  #fig(ruled-surface(), caption: [Линейчатая поверхность]) <fig:ruled-surface>
]

#fig(canal-surface(), caption: [Каналовая поверхность]) <fig:canal-surface>

#problem[Найдите первую квадратичную форму поверхности (псевдосферы Бельтрами)
  $
    x = a sin u cos v, quad y = a sin u sin v, quad
    z = a (ln tg u/2 + cos u),
  $
  где $u != pi\/2$, $a = "const"$ (см.
  рис.~@fig:beltrami-pseudosphere).] <pr:beltrami-first-form>

#figures[
  #fig(catenoid-surface(), caption: [Катеноид]) <fig:catenoid-surface>
  #fig(beltrami-pseudosphere(), caption: [Псевдосфера
    Бельтрами]) <fig:beltrami-pseudosphere>
]

#problem[Найдите угол между линиями $v = u + 1$ и $v = 3 - u$ на поверхности
  $x = u cos v$, $y = u sin v$, $z = u^2$.] <pr:angle-on-paraboloid>

#source(40)#problem[На плоскости с координатами $(u, v)$ дана метрика
  $dd s^2 = dd u^2 + 2 dd v^2$. Найдите угол между линиями $v = 2 u$ и
  $v = -2 u$.] <pr:angle-plane-metric>

#fig(helicoid-two-lines(), caption: [Две линии на
  геликоиде]) <fig:helicoid-two-lines>

#problem[На поверхности $(u cos v, u sin v, a v)$ найти угол между
  пересекающимися кривыми (см. рис.~@fig:helicoid-two-lines)
  $
    u + v = 0, quad u - v = 0.
  $
] <pr:angle-helicoid-lines>

#problem[Найдите угол между линиями $v = 2 u + 1$ и $v = -2 u + 1$ на плоскости
  с координатами $(u, v)$, если метрика задается матрично-значной функцией
  $
    G = mat(2, 1; 1, 4).
  $
] <pr:angle-matrix-metric>

#problem[Проверьте, что на плоскости с координатами $(u, v)$ матрично-значная
  функция
  $
    G = R^2/(1 + u^2 + v^2)^2 mat(1 + v^2, -u v; -u v, 1 + u^2)
  $
  задает метрику. Найдите длину кривой $u = v$.] <pr:metric-diagonal-length>

#problem[Проверить, что матрично-значная функция
  $
    G = R^2/(1 - u^2 - v^2) mat(1 - v^2, u v; u v, 1 - u^2)
  $
  задает некоторую метрику в единичном круге на плоскости с координатами
  $(u, v)$:
  #enum(numbering: letter-item)[в этой метрике найти длину кривой $-1 < u < 1$,
    $v = 0$;][#source(41)в этой же метрике найти длину кривой $S_alpha$:
    $u^2 + v^2 = alpha = "const"$. Найти угол, под которым кривая $v = k u$
    пересекает кривые $S_alpha$.]
] <pr:disc-metric-circles>

#problem[Проверить, что матрично-значная функция
  $
    G = R^2/(1 - u^2 - v^2) mat(1 - v^2, -u v; -u v, 1 - u^2)
  $
  на плоскости с координатами $(u, v)$ задает некоторую метрику в единичном
  круге. В этой метрике найти длину кривой $-1 < u < 1$,
  $v = 0$.] <pr:disc-metric-diameter>

#problem[Проверить, что на плоскости с координатами $(x, y)$ матрично-значная
  функция
  $
    G = 1/(x^2 + y^2)^4 mat(
      4 x^2 + (x^2 + y^2)^4, 4 x y;
      4 x y, 4 y^2 + (x^2 + y^2)^4
    )
  $
  задает метрику. Вычислите длину кривой $x^2 + y^2 = alpha$, где $alpha$~—
  некоторое фиксированное число. Вычислить, под каким углом эти линии
  пересекаются с кривыми $y = k x$.] <pr:plane-metric-circles>

#problem[Найдите угол пересечения линий $u + 2 v = 0$ и $4 u - v = 0$ на прямом
  геликоиде
  $
    x = u cos v, quad y = u sin v, quad z = a v.
  $
] <pr:angle-right-helicoid>

#problem[На поверхности
  $
    x = u (3 v^2 - u^2 - 1/3), quad y = v (3 u^2 - v^2 - 1/3), quad
    z = 2 u v
  $
  найти угол между координатными линиями.] <pr:enneper-coordinate-angle>

#figures[
  #fig(paraboloid-bisector()) <fig:paraboloid-bisector>
  #fig(paraboloid-lines(), caption: [Линии на параболоиде
    вращения]) <fig:paraboloid-lines>
]

#problem[Найти уравнения кривых, которые делят пополам углы между координатными
  линиями параболоида вращения (см. рис.~@fig:paraboloid-bisector,
  @fig:paraboloid-lines)
  $
    x = u cos v, quad y = u sin v, quad z = 1/2 u^2.
  $
] <pr:paraboloid-bisectors>

#source(42)#problem[Найти на поверхности
  $
    x = u cos v, quad y = u sin v, quad z = a ln (u + sqrt(u^2 - a^2))
  $
  кривые, пересекающие кривые $v = "const"$ под постоянным углом $theta$ (см.
  рис.~@fig:loxodromes).] <pr:constant-angle-curves>

#problem[Найти кривые, пересекающие прямолинейные образующие гиперболического
  параболоида $x y = a z$ под прямыми углами.] <pr:paraboloid-orthogonal-curves>

#fig(loxodromes(), caption: [Локсодромии]) <fig:loxodromes>

#problem[Кривая, расположенная на сфере и пересекающая все меридианы сферы под
  данным углом, называется локсодромией (см. рис.~@fig:sphere-loxodrome,
  @fig:sphere-loxodrome-poles). Составить уравнение локсодромии. Найти векторы
  $bf(v)$, $bf(n)$, $bf(b)$ репера Френе этой кривой в произвольной точке,
  вычислить ее кривизну и кручение.] <pr:loxodrome>

#figures[
  #fig(sphere-loxodrome(), caption: [Локсодромия на
    сфере]) <fig:sphere-loxodrome>
  #fig(sphere-loxodrome-poles(), caption: [Локсодромия на
    сфере]) <fig:sphere-loxodrome-poles>
]

#source(43)#problem[Написать уравнение локсодромии в полярных координатах
  стереографической проекции сферы на плоскость.] <pr:loxodrome-stereographic>

#problem[Пусть первая квадратичная форма поверхности имеет вид
  $
    dd s^2 = dd u^2 + (u^2 + a^2) dd v^2:
  $
  #enum(numbering: letter-item)[найти периметр криволинейного треугольника,
    образованного пересечением кривых
    $
      u = plus.minus 1/2 a v^2, quad v = 1;
    $
  ][найти углы этого криволинейного треугольника;][вычислить площадь
    треугольника, образованного пересечением кривых
    $
      u = plus.minus a v, quad v = 1.
    $
  ]
] <pr:curvilinear-triangle>

#problem[Дана поверхность $bf(r)(u, v) = (u sin v, u cos v, v)$. Найти:
  #enum(numbering: letter-item)[площадь криволинейного треугольника
    $0 <= u <= sh v$, $0 <= v <= v_0$ (см. рис.~@fig:helicoid-triangle);][длины
    сторон этого треугольника;][углы этого треугольника.]
] <pr:helicoid-triangle>

#figures[
  #fig(helicoid-triangle(), caption: [Треугольник на
    геликоиде]) <fig:helicoid-triangle>
  #fig(spherical-lune(), caption: [Сферический
    двуугольник]) <fig:spherical-lune>
]

#problem[Сферический двуугольник~— это фигура, образованная двумя большими
  полуокружностями, имеющими общие концы (см. рис.~@fig:spherical-lune).
  Вычислить площадь $S$ сферического двуугольника с углом $alpha$ при
  вершине.] <pr:spherical-lune-area>

#problem[Вращением окружности вокруг прямой, лежащей в плоскости окружности,
  образован тор. Радиус окружности $r$, расстояние от прямой до центра
  окружности $R$, $R > r$. Найти площадь тора в индуцированной
  метрике.] <pr:torus-area>

#source(44)#problem[Доказать, что отображение, являющееся конформным и
  сохраняющим площадь, является локальной
  изометрией.] <pr:conformal-area-isometry>

#problem[Зафиксируем на плоскости некоторую точку. Найти все конформные
  преобразования плоскости, оставляющие эту точку на
  месте.] <pr:plane-conformal-fixed-point>

#problem[Написать общий вид конформного отображения сферы $S$:
  $x^2 + y^2 + z^2 = 1$ на себя с условием сохранения ориентации и неподвижности
  северного и южного полюсов.] <pr:sphere-conformal-poles>

#problem[Доказать, что деформация гиперболического параболоида, определяемая
  следующими формулами, сохраняет площадь:
  $
    cases(x = u\,, y = v\,, z = 1/2 (u^2 - v^2)\,) quad |-> quad
    cases(x = u\,, y = v\,, z = (sin t)/2 (u^2 - v^2) + u v cos t.)
  $
] <pr:paraboloid-deformation-area>

#problem[Доказать, что поверхностью вращения, локально изометричной геликоиду
  $
    bf(r)(u, v) = (u sin v, u cos v, a v),
  $
  является катеноид.

  #run-in[Пояснение]На самом деле, верен более общий факт. А именно, после
  разрезания катеноида по меридиану полученная поверхность может быть изогнута,
  как показано на рис.~@fig:catenoid-bending, так, что получится часть
  геликоида.] <pr:helicoid-catenoid>

#fig(catenoid-bending(), caption: [Изгибание катеноида на часть
  геликоида]) <fig:catenoid-bending>

#problem[Показать, что винтовая поверхность (коноид)
  $
    x = rho cos v, quad y = rho sin v, quad z = rho + v
  $
  локально изометрично отображается на гиперболоид вращения
  $
    x = r cos phi, quad y = r sin phi, quad z = sqrt(r^2 - 1),
  $
  если соответствие точек устанавливается уравнениями
  $
    phi = v + arctg rho, quad r^2 = rho^2 + 1.
  $
] <pr:conoid-hyperboloid>

#source(45)#problem[Показать, что винтовая поверхность
  $
    x = rho cos v, quad y = rho sin v, quad z = a (ln rho/a + v)
  $
  локально изометрично отображается на поверхность вращения
  $
    x = r cos phi, quad y = r sin phi, quad
    z = a sqrt(2) ln (r + sqrt(r^2 - a^2)).
  $
] <pr:screw-surface-logarithmic>

#problem[Показать, что всякая винтовая поверхность
  $
    x = u cos v, quad y = u sin v, quad z = F(u) + a v
  $
  локально изометрично отображается на поверхность вращения так, что винтовые
  линии переходят в параллели.] <pr:screw-surface-revolution>

#problem[а)~Доказать, что любая изометрия $RR^n$ (даже локальная) задается
  линейным отображением $x |-> A x + x_0$.

  б)~В условиях пункта~а) доказать, что $A$~— ортогональная
  матрица.] <pr:euclidean-isometry>

#problem[Доказать, что любая цилиндрическая поверхность локально изометрична
  плоскости.] <pr:cylinder-locally-flat>

#problem[Доказать, что любая коническая поверхность локально изометрична
  плоскости.] <pr:cone-locally-flat>

#problem[Существует ли изометрическое отображение области на прямом круговом
  цилиндре, заданной в виде $x^2 + y^2 = R^2$, $0 <= z <= H$, на какую-либо
  область на выпуклой конической поверхности?] <pr:cylinder-cone-isometry>
