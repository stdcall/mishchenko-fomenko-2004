#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:classical-metrics>)

#answer[@pr:sphere-metric-coordinates][а)~Уравнение сферы единичного радиуса
  $x^2 + y^2 + z^2 = 1$:
  $
    z = plus.minus sqrt(1 - x^2 - y^2), quad
    bf(r)(x, y) = (x, y, plus.minus sqrt(1 - x^2 - y^2)), \
    bf(r)'_x = grow((1, 0, (minus.plus x)/sqrt(1 - x^2 - y^2))), quad
    bf(r)'_y = grow((0, 1, (minus.plus y)/sqrt(1 - x^2 - y^2))).
  $
  Отсюда (при любом выборе знака координаты $z$)
  $
    & g_11 = ⟨ bf(r)_x, bf(r)_x ⟩
      = 1 + x^2/(1 - x^2 - y^2) = (1 - y^2)/(1 - x^2 - y^2), \
    & g_12 = g_21 = ⟨ bf(r)_x, bf(r)_y ⟩
      = (x y)/(1 - x^2 - y^2), \
    & g_22 = ⟨ bf(r)_y, bf(r)_y ⟩ = (1 - x^2)/(1 - x^2 - y^2), \
    & dd s^2 = ((1 - y^2) dd x^2 + 2 x y dd x dd y
      + (1 - x^2) dd y^2)
      /(1 - x^2 - y^2).
  $

  б)~Рассмотрим следующую параметризацию сферы:
  $
    x = sin theta cos phi, quad y = sin theta sin phi, quad z = cos theta.
  $
  #source(251)Отсюда
  $
    & bf(r) = grow((x(theta, phi), y(theta, phi), z(theta, phi))), \
    & bf(r)'_theta = (cos theta cos phi, cos theta sin phi, -sin theta), \
    & bf(r)'_phi = (-sin theta sin phi, sin theta cos phi, 0), \
    & g_11 = ⟨ bf(r)'_theta, bf(r)'_theta ⟩ = 1, quad
      g_12 = g_21 = ⟨ bf(r)'_theta, bf(r)'_phi ⟩ = 0, quad
      g_22 = ⟨ bf(r)'_phi, bf(r)'_phi ⟩ = sin^2 theta, \
    & dd s^2 = dd theta^2 + sin^2 theta dd phi^2;
  $
  #letter-columns(
    start: 3,
    $dd s^2 = (4(dd u^2 + dd v^2))/(1 + u^2 + v^2)^2$ + [;],
    $dd s^2 = (4(dd r^2 + r^2 dd phi^2))/(1 + r^2)^2$ + [;],
    $dd s^2 = (4 dd w dd overline(w))/(1 + w overline(w))^2$ + [.],
  )
] <ans:sphere-metric-coordinates>

#answer[@pr:pseudosphere-metric][а)~$t^2 - x^2 - y^2 = 1$,
  $dd s^2 = dd x^2 + dd y^2 - dd t^2$, \
  $dd s^2 = ((y^2 + 1) dd x^2 - 2 x y dd x dd y
  + (x^2 + 1) dd y^2)
  /(1 + x^2 + y^2)$;

  б)~$bf(r) = (x, y, t)$, $t = ch chi$, $x = sh chi cos phi$,
  $y = sh chi sin phi$, $dd s^2 = dd chi^2 + sh^2 chi dd phi^2$;
  #letter-columns(
    start: 3,
    $dd s^2 = (4(dd u^2 + dd v^2))/(1 - u^2 - v^2)^2$ + [;],
    $dd s^2 = (4(dd r^2 + r^2 dd phi^2))/(1 - r^2)^2$ + [;],
    $dd s^2 = (4 dd z dd overline(z))/(1 - z overline(z))^2$ + [;],
    $dd s^2 = (dd z dd overline(z))/(Im z)^2$ + [.],
  )
] <ans:pseudosphere-metric>

#answer[@pr:poincare-conformal][#run-in[Указание] Докажите более общее
  утверждение~— о совпадении углов в метриках $dd s^2 = dd x^2 + dd y^2$ и
  $dd l^2 = G(x, y)(dd x^2 + dd y^2)$.] <ans:poincare-conformal>

#answer[@pr:circle-length-disc-area][а)~Будем решать задачу в модели Пуанкаре.
  Воспользуемся результатами задачи~#[@pr:pseudosphere-metric]г:
  $
    R = integral_0^r sqrt(4/(1 - tau^2)^2) dd tau
    = integral_0^r 2/(1 - tau^2) dd tau
    = grow(ln grow(|(1 + tau)/(1 - tau)|) |)_0^r = ln (1 + r)/(1 - r),
  $
  откуда $r = (e^R - 1)/(e^R + 1)$,
  $
    l & = integral_0^(2 pi) sqrt((4 r^2)/(1 - r^2)^2) dd phi
        = integral_0^(2 pi) (2 r)/(1 - r^2) dd phi = \
      & = 4 pi ((e^R - 1)\/(e^R + 1))/(1 - grow(((e^R - 1)\/(e^R + 1)))^2)
        = 2 pi (e^(2 R) - 1)/(2 e^R) = 2 pi sh R,
  $
  #source(252)$
    S & = integral_0^r integral_0^(2 pi) (4 tau)/(1 - tau^2)^2 dd phi dd tau
        = 4 pi integral_0^(r^2) (dd t)/(1 - t)^2 = \
      & = 4 pi grow(grow((1/(1 - t))) |)_0^(r^2) = 4 pi r^2/(1 - r^2)
        = 4 pi (e^R - 1)^2/(4 e^R) = 4 pi sh^2 R/2;
  $

  б)~$l = 2 pi sin R$, $S = 4 pi sin^2 R/2$.] <ans:circle-length-disc-area>

#answer[@pr:half-plane-circle-center][а)~Выведем формулу расстояния для точек
  $(0, y_1)$, $(0, y_2)$:
  $
    l = integral_(y_1)^(y_2) (dd tau)/tau = ln abs(tau) subst(y_1, y_2)
    = ln y_2/y_1, \
    ln 3/y = ln y/1, quad 3/y = y/1, quad y^2 = 3, quad y = sqrt(3).
  $
  Ответ: $(0, sqrt(3))$.

  в)~Используя соображения симметрии, заключаем, что прямая $x = 0$ пересекает
  нашу окружность по диаметру. Осталось найти середину этого диаметра:
  $
    integral_(r_1)^(r_2) sqrt(4/(1 + r^2)^2) dd r
    = 2 arctg r subst(r_1, r_2) = 2 arctg (r_2 - r_1)/(1 + r_1 r_2). \
    2 arctg (3 - r)/(1 + 3 r) = 2 arctg (r - 1)/(1 + r), \
    -r^2 + 3 r - r + 3 = 3 r^2 - 3 r + r - 1, \
    4 r^2 - 4 r - 4 = 0, quad r_(1, 2) = (1 plus.minus sqrt(5))/2.
  $
  Центр окружности имеет координаты
  $grow((0, (1 + sqrt(5))/2))$.] <ans:half-plane-circle-center>

#answer[@pr:segment-midpoint-metrics][а)~Пусть $A = "0,5" + "0,5"i$,
  $B = "0,9" + "0,3"i$. Найдем дробно-линейное преобразование верхней
  полуплоскости в единичный круг, которое $A$ переводит в 0, а $B$~— в точку
  вещественной оси. Нетрудно показать, что в качестве такого преобразования
  можно взять $rho: z |-> ((1 + 3 i) z + (1 - 2 i))/((3 - i) z - (1 - 2 i))$.
  Тогда $rho: A |-> 0$, $rho: B |-> 1/2$.

  Расстояние в метрике Пуанкаре между 0 и $1/2$ равно $ln 3$ (см.
  задачу~@pr:circle-length-disc-area). Тогда середина отрезка $A B$ под
  действием дробно-линейного #source(253)преобразования $rho$ переходит в точку
  вида $c + 0 i$, где $c > 0$. Расстояние от этой точки до 0 должно быть равно
  $1/2 ln 3$. Отсюда (см. задачу~@pr:circle-length-disc-area) получаем условие
  на $c$: $ln (1 + c)/(1 - c) = 1/2 ln 3$. Следовательно,
  $c = (sqrt(3) - 1)/(sqrt(3) + 1)$. Сделав обратное дробно-линейное
  преобразование, получим, что серединой отрезка $A B$ является точка
  $rho^(-1) grow(((sqrt(3) - 1)/(sqrt(3) + 1) + 0 i))
  = (3 + sqrt(3) i)/4$.] <ans:segment-midpoint-metrics>

#answer[@pr:triangle-area-angles][Пусть углы треугольника равны $alpha$, $beta$
  и $gamma$: \
  а)~$S_triangle.stroked.t = -pi + alpha + beta + gamma$;
  б)~$S_triangle.stroked.t
  = pi - alpha - beta - gamma$.] <ans:triangle-area-angles>

#answer[@pr:regular-polygons-angle][а)~При $n >= 2$ (существует правильный
  двуугольник, который при $n = 2$ является окружностью); б)~при $n >= 2$
  (существует правильный $k$-угольник при любом $k > (2 n)/(n - 2)$; при
  $n = 2$~— это окружность).] <ans:regular-polygons-angle>

#answer[@pr:cross-ratio-concyclic][#run-in[Указание] Воспользоваться
  геометрическим критерием существования описанной окружности для
  четырехугольника и выражением для аргумента частного двух комплексных
  чисел.] <ans:cross-ratio-concyclic>

#answer[@pr:right-triangle-sine-circles][#run-in[Указание] Воспользоваться
  формулой синусов и выражениями для длины окружности из
  задачи~@pr:circle-length-disc-area.] <ans:right-triangle-sine-circles>

#answer[@pr:equilateral-triangle-angles][#run-in[Указание] Воспользуйтесь
  результатом
  задачи~@pr:triangle-area-angles.] <ans:equilateral-triangle-angles>

#answer[@pr:half-plane-distance-formulas][а)~Пусть $y_1 = O A$, $y_2 = O B$.
  Тогда
  $
    rho(A, B) = integral_(y_1)^(y_2) sqrt(1/y^2) dd y
    = ln abs(y) subst(y_1, y_2) = grow(|ln (O B)/(O A)|);
  $

  б)~пусть $O$ и $O_1$~— точки пересечения вещественной оси с полуокружностью,
  проходящей через $A$ и $B$ и лежащей на вещественной оси как на диаметре,
  причем $O_1$ лежит левее $O$. Проведя инверсию $I$ с центром в $O$ и радиусом
  $O O_1$, мы отобразим нашу окружность на вертикальную прямую, причем ординаты
  образов $A$ и $B$ при этом будут равны $O O_1 dot.op abs(tg alpha)$ и
  $O O_1 dot.op abs(tg beta)$; далее воспользуемся результатом пункта а) и тем,
  что $I$~— движение метрики плоскости Лобачевского;

  в)~переведем прямую, соединяющую точки $A$ и $B$, в вертикальную прямую с
  помощью подходящего дробно-линейного преобразования из
  задачи~@pr:motion-groups-isomorphic.] <ans:half-plane-distance-formulas>

#answer[@pr:circumscribed-circle-exists][а)~Да, верно; б)~нет, неверно.
  Рассмотрим в модели на верхней полуплоскости точки $1 + i$, $-1 + i$, $2 i$.
  Тогда, с одной стороны, мы знаем, что в данной модели окружности в метрике
  Лобачевского совпадают с «обыч#source(254)ными»; с другой стороны, окружность,
  проходящая через рассматриваемые три точки, имеет «точку касания» на абсолюте
  и, следовательно, не является окружностью в смысле метрики плоскости
  Лобачевского.] <ans:circumscribed-circle-exists>

#answer[@pr:line-through-angle][Например, можно рассмотреть в модели на верхней
  полуплоскости прямые $Re z = 0$ и $z overline(z) = 1$ и точку $5 + i$ вместе с
  пучком прямых, проходящих через нее.] <ans:line-through-angle>

#answer[@pr:hexagon-side-circumradius][а)~Пусть $a$~— сторона правильного
  шестиугольника, а $R$~— радиус описанной около него окружности. Тогда по
  задаче~@pr:cosine-laws-lobachevsky
  $
    ch a = ch^2 R - cos pi/3 sh^2 R, \
    2 ch a = 2 ch^2 R - sh^2 R = 1 + ch^2 R, \
    ch a = (1 + ch^2 R)/2 > ch R quad (R != 0), quad a > R;
  $

  б)~решение аналогично пункту а). Ответ:
  $a < R$.] <ans:hexagon-side-circumradius>

#answer[@pr:regular-triangle-area][а)~По~#[@pr:cosine-laws-lobachevsky]б,
  косинус угла треугольника равен $(ch a)/(ch a + 1)$.
  По~#[@pr:triangle-area-angles]б,
  $S_triangle.stroked.t = pi - 3 arccos (ch a)/(1 + ch a)$;

  б)~решение аналогично. Ответ: $S_triangle.stroked.t
  = -pi + 3 arccos (cos a)/(cos a + 1)$.] <ans:regular-triangle-area>

#answer[@pr:circle-area-length-models][а)~Ясно, что центр окружности лежит на
  прямой $x = -1$. Пусть он имеет координаты $(-1, 4 + a)$. Так как расстояния
  от центра окружности до точек $(-1, 4)$ и $(-1, 6)$ должны быть равны, то
  получаем уравнение
  $
    ln 6/(4 + a) = ln (4 + a)/4.
  $
  Решим его:
  $
    (4 + a)^2 = 24, quad a = 2 sqrt(6) - 4.
  $
  Таким образом, центр окружности имеет координаты $(-1, 2 sqrt(6))$. Отсюда
  легко найти радиус окружности в смысле метрики Лобачевского. Остается
  воспользоваться задачей~#[@pr:circle-length-disc-area]а. \
  Ответ: $S = 4 pi sh^2 grow((1/4 ln 3/2)) = grow((5/sqrt(6) - 2)) pi$,
  $l = 2 pi sh grow((1/2 ln 3/2)) = pi/sqrt(6)$;

  б)~используя соображения симметрии, заключаем, что прямая $5 x + y = 0$
  пересекает нашу окружность по диаметру, длина которого равна расстоянию между
  точками $grow((-1 + 1/sqrt(26), 5 - 5/sqrt(26)))$ и
  $grow((-1 - 1/sqrt(26), 5 + 5/sqrt(26)))$ #source(255)в смысле метрики из
  задачи~#[@pr:sphere-metric-coordinates]в, т.~е. равна
  $
    integral_(-1 - 1/sqrt(26))^(-1 + 1/sqrt(26))
    sqrt((4(1^2 + 5^2))/(1 + x^2 + 25 x^2)^2) dd x
    & = 2 arctg (x sqrt(26)) subst(-1 - 1/sqrt(26), -1 + 1/sqrt(26)) = \
    & = 2 arctg (1 - sqrt(26) + 1 + sqrt(26))
    /(1 - (1 + sqrt(26))(1 - sqrt(26))) = 2 arctg 1/13.
  $
  Итак, окружность имеет радиус $R = arctg 1/13$. По
  задаче~#[@pr:circle-length-disc-area]б, получаем
  $S = 4 pi sin^2 R/2 = 2 pi grow((1 - 13/sqrt(170)))$,
  $l = 2 pi sin R = (2 pi)/sqrt(170)$.] <ans:circle-area-length-models>
