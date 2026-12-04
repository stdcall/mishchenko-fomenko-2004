#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:riemannian-metric-more>)

#answer[@pr:hypotenuse-midpoint-perpendicular][Пусть $a$, $b$, $c$, $x$ и
  $beta$~— катеты, гипотенуза, перпендикуляр на катет $a$ и угол, противолежащий
  стороне $b$, соответственно. Тогда по теореме синусов
  $
    sh x = sh c/2 sin beta,
  $
  а с другой стороны,
  $
    sh b = sh c sin beta, quad
    2 sh b/2 ch b/2 = 2 sh c/2 ch c/2 sin beta.
  $
  Таким образом, $(sh x)/(sh (b\/2)) = (ch (b\/2))/(ch (c\/2))$. Остается
  заметить, что функции $ch$ и $sh$ возрастают на
  $RR_+$.] <ans:hypotenuse-midpoint-perpendicular>

#source(336)#answer[@pr:half-plane-triangle-areas][а)~$pi$; б)~$pi\/2$;
  в)~$arcsin 1/4$; г)~$pi\/6$; д)~$pi\/3$; е)~$pi\/2$;
  ж)~$arcsin (b - a)/(sqrt(2) b)$.] <ans:half-plane-triangle-areas>

#answer[@pr:half-plane-triangle-vertices][$4 arcsin 1/sqrt(5)
  - pi/2$.] <ans:half-plane-triangle-vertices>

#answer[@pr:half-plane-quadrilateral-vertices][$arcsin 3/5
  - arcsin (3 sqrt(3))/14$.]
<ans:half-plane-quadrilateral-vertices>

#answer[@pr:klein-model-map][б)~$dd s^2
  = ((1 - y^2) dd x^2 + 2 x y dd x dd y + (1 - x^2) dd y^2)
  /(1 - x^2 - y^2)^2$.

  в)~$Gamma_11^1 = 2 Gamma_12^2 = 2 Gamma_21^2 = (2 x)/(1 - x^2 - y^2)$,
  $Gamma_22^2 = 2 Gamma_12^1 = 2 Gamma_21^1 = (2 y)/(1 - x^2 - y^2)$,
  $Gamma_11^2 = Gamma_22^1 = 0$.

  д)~Хорды и диаметры единичного круга.] <ans:klein-model-map>

#answer[@pr:sphere-circles-angle][Рассмотрим $RR_1^4$ с псевдоевклидовым
  скалярным произведением, заданным формой $dd x^2 + dd y^2 + dd z^2 - dd w^2$.
  Пусть $C$~— конус $x^2 + y^2 + z^2 - w^2 = 0$. Тогда $S^2 = C inter {w = -1}$.
  Окружности на сфере $S^2$~— это сечения ее гиперплоскостями $Pi_i$:
  $a_i x + b_i y + c_i z - d_i w = 0$, $i = 1, 2$. Пусть
  $gamma_i = (a_i, b_i, c_i, d_i)$. Остается проверить, что
  $cos phi = ⟨gamma_1, gamma_2⟩/(abs(gamma_1) abs(gamma_2))$.]
<ans:sphere-circles-angle>

#answer[@pr:quadric-first-forms][#enum(numbering: letter-item)[
  #multline[$
    1/4 (v + 1/v)^2 (a^2 sin^2 u + b^2 cos^2 u) dd u^2 + \
    + 1/2 (b^2 - a^2) sin u cos u (v - 1/v^3) dd u dd v + \
    + 1/4 ((1 - 1/v^2)^2 (a^2 cos^2 u + b^2 sin^2 u)
      + c^2 (1 + 1/v^2)^2) dd v^2;
  $]
][
  #multline[$
    1/(u + v)^4 (a^2 (v^2 - 1)^2 + 4 b^2 v^2 + c^2 (v^2 + 1)^2) dd u^2
    + \
    + 2/(u + v)^4 (a^2 (u^2 - 1)(v^2 - 1) - 4 b^2 u v
      + c^2 (u^2 + 1)(v^2 + 1)) dd u dd v + \
    + 1/(u + v)^4 (a^2 (u^2 - 1)^2 + 4 b^2 u^2 + c^2 (u^2 + 1)^2) dd v^2;
  $]
][
  #multline[$
    1/4 (v - 1/v)^2 (a^2 sin^2 u + b^2 cos^2 u) dd u^2 + \
    + 1/2 (b^2 - a^2) sin u cos u (v - 1/v^3) dd u dd v + \
    + 1/4 ((1 + 1/v^2)^2 (a^2 cos^2 u + b^2 sin^2 u)
      + c^2 (1 - 1/v^2)^2) dd v^2;
  $]
][#source(337)$(p sin^2 u + q cos^2 u) v^2 dd u^2
  + 2 (q - p) v sin u cos u dd u dd v +$#rest[$+ (p cos^2 u
    + q sin^2 u + v^2) dd v^2;$]
][$(p + q + 4 v^2) dd u^2 + 2 (p - q + 4 u v) dd u dd v
  + (p + q + 4 u^2) dd v^2$;
][$(a^2 sin^2 u + b^2 cos^2 u) dd u^2 + dd v^2$;
][$(a^2/4 (1 - 1/u^2)^2 + b^2/4 (1 + 1/u^2)^2) dd u^2
  + dd v^2$.]] <ans:quadric-first-forms>

#answer[@pr:revolution-semigeodesic-examples][Сфера:
  $dd s^2 = dd u^2 + R^2 cos^2 (u\/R) dd v^2$.

  Тор: $dd s^2 = dd u^2 + (a + b cos u/b)^2 dd v^2$.

  Катеноид: $dd s^2 = dd u^2 + (a^2 + u^2) dd v^2$.

  Псевдосфера: $dd s^2 = dd u^2 + e^(-2 u\/a) dd v^2$.

  #run-in[Указание]$u$~— натуральный параметр
  меридиана.] <ans:revolution-semigeodesic-examples>

#answer[@pr:pseudosphere-isothermal][$dd s^2
  = dd tilde(u)^2 + e^(-2 tilde(u)\/a) dd tilde(v)^2$. Полагая $u = tilde(v)$,
  $v = a e^(tilde(u)\/a)$, получаем
  $dd s^2 = a^2/v^2 (dd u^2 + dd v^2)$.] <ans:pseudosphere-isothermal>

#answer[@pr:revolution-isothermal-radius][Пусть $r = F(rho)$~— искомая
  зависимость. Имеем:
  #multline[$
    dd s^2 = (f'^2 + g'^2) dd r^2 + f^2 dd phi^2
    = (f'^2 + g'^2) F'^2 dd rho^2 + f^2 dd phi^2 = \
    = Lambda^2 (dd u^2 + dd v^2) = Lambda^2 (dd rho^2 + rho^2 dd phi^2),
  $]
  откуда получаем уравнение $rho/(rho'(r)) = f/sqrt(f'^2 + g'^2)$, решая
  которое, получаем искомую связь
  $
    ln rho = integral sqrt(f'^2 (r) + g'^2 (r))/f(r) dd r.
  $
  Применение к катеноиду этой формулы дает $rho = e^z$ и, положив
  $u = rho cos phi$, $v = rho sin phi$, получаем
  $
    x = 1/2 (u + u/(u^2 + v^2)) = 1/2 Re (w + 1/w), \
    y = 1/2 (v + v/(u^2 + v^2)) = 1/2 Re (-i w + i/w), \
    z = 1/2 ln (u^2 + v^2) = Re ln w, quad w = u + i v, quad
    0 < abs(w) < infinity.
  $
] <ans:revolution-isothermal-radius>

#answer[@pr:analytic-isothermal][Пусть поверхность $M^2 subset RR^3$ задана
  уравнениями $x_i = x_i (p, q)$, $i = 1, 2, 3$, а переменные $p$ и $q$
  изменяются в некоторой области на #source(338)плоскости. Пусть функции
  $x_i = x_i (p, q)$~— вещественно-аналитические. Пару $(p, q)$ можно
  рассматривать как координаты точки на поверхности $M^2$. Кривая $C$ на $M^2$
  задается уравнениями
  $
    p = p(t), quad q = q(t), quad a <= t <= b.
  $
  Элемент длины дуги выражается через вектор $bf(x) = (x_1, x_2, x_3)$:
  $
    dd s^2 = ⟨dd bf(x), dd bf(x)⟩
    = ⟨bf(x)_p dd p + bf(x)_q dd q, bf(x)_p dd p
      + bf(x)_q dd q⟩,
  $
  или
  #multline[$
    dd s^2 = ⟨bf(x)_p, bf(x)_p⟩ dd p^2
    + 2 ⟨bf(x)_p, bf(x)_q⟩ dd p dd q
    + ⟨bf(x)_q, bf(x)_q⟩ dd q^2 = \
    = E dd p^2 + 2 F dd p dd q + G dd q^2,
  $]
  где $E = ⟨bf(x)_p, bf(x)_p⟩$, $F = ⟨bf(x)_p, bf(x)_q⟩$,
  $G = ⟨bf(x)_q, bf(x)_q⟩$.

  В силу того, что элемент длины $dd s^2$ всегда положителен, $W^2 = E G - F^2$
  также положителен. Найдем систему координат $(u, v)$ с элементом дуги
  $dd s^2 = lambda(u, v)(dd u^2 + dd v^2)$. Имеем:
  $
    dd s^2 = (sqrt(E) dd p + (F + i W)/sqrt(E) dd q)
    (sqrt(E) dd p + (F - i W)/sqrt(E) dd q).
  $
  Предположим, что мы можем найти такой интегрирующий множитель
  $sigma = sigma_1 + i sigma_2$, что
  $
    sigma (sqrt(E) dd p + (F + i W)/sqrt(E) dd q) = dd u + i dd v.
  $
  Тогда
  $
    overline(sigma) (sqrt(E) dd p + (F - i W)/sqrt(E) dd q)
    = dd u - i dd v
  $
  и, наконец, $abs(sigma)^2 dd s^2 = dd u^2 + dd v^2$. Полагая
  $abs(sigma)^2 = 1\/lambda$, мы получаем искомые изотермические координаты
  $(u, v)$. Таким образом, мы получили изотермические координаты, найдя
  интегрирующий множитель, который превращает выражение
  $sqrt(E) dd p + (F + i W)/sqrt(E) dd q$ в полный дифференциал. Дифференциал
  $dd u + i dd v$ может быть записан в виде
  $
    dd u + i dd v = ((partial u)/(partial p) + i (partial v)/(partial p))
    dd p + ((partial u)/(partial q) + i (partial v)/(partial q))
    dd q.
  $
  Далее,
  $
    (partial u)/(partial p) + i (partial v)/(partial p) = sigma sqrt(E), quad
    (partial u)/(partial q) + i (partial v)/(partial q)
    = sigma (F + i W)/sqrt(E).
  $
  #source(339)Исключая $sigma$, получим
  $
    E ((partial u)/(partial q) + i (partial v)/(partial q))
    = (F + i W)((partial u)/(partial p) + i (partial v)/(partial p)),
  $
  или
  $
    E (partial u)/(partial q)
    = F (partial u)/(partial p) - W (partial v)/(partial p), quad
    E (partial v)/(partial q)
    = W (partial u)/(partial p) + F (partial v)/(partial p).
  $
  Разрешая эту систему относительно неизвестных $partial v\/partial p$ и
  $partial v\/partial q$, получим #symbolic-display(
    $*$,
    $
      (partial v)/(partial p)
      = (F (partial u\/partial p) - E (partial u\/partial q))/sqrt(E G - F^2),
      quad
      (partial v)/(partial q)
      = (G (partial u\/partial p) - F (partial u\/partial q))/sqrt(E G - F^2).
    $,
  ) <eq:isothermal-system>
  Аналогично,
  $
    (partial u)/(partial p)
    = (E (partial v\/partial q) - F (partial v\/partial p))/sqrt(E G - F^2),
    quad
    (partial u)/(partial q)
    = (F (partial v\/partial q) - G (partial v\/partial p))/sqrt(E G - F^2).
  $
  Следовательно, $u$ удовлетворяет уравнению
  $
    partial/(partial q) ((F (partial u\/partial p)
      - E (partial u\/partial q))/W)
    + partial/(partial p) ((F (partial u\/partial q)
      - G (partial u\/partial p))/W) = 0,
  $
  которое называется уравнением Бельтрами--Лапласа. Если известно второе
  семейство изотермических координат $(x, y)$ в окрестности точки, то
  $dd s^2 = mu (dd x^2 + dd y^2)$. Используя координаты $(x, y)$ вместо
  координат $(p, q)$, получаем $E = G = mu$, $F = 0$ и
  $(partial v)/(partial x) = -(partial u)/(partial y)$,
  $(partial v)/(partial y) = (partial u)/(partial x)$.

  Итак, получены уравнения Коши--Римана, откуда видно, что функции $u$ и $v$
  являются сопряженными гармоническими функциями, а функция $f = u + i v$~—
  аналитической от $z = x + i y$. Уравнение Бельтрами принимает вид известного
  уравнения Лапласа $partial^2 u\/partial x^2 + partial^2 u\/partial y^2 = 0$.
  Говорят, что комплекснозначная функция $f(p, q)$, определенная на $M^2$,
  называется _комплексным потенциалом_ на $M^2$, если ее действительная и мнимая
  части удовлетворяют уравнениям~@eq:isothermal-system. Таким образом,
  действительная и мнимая части комплексного потенциала на многообразии $M^2$
  дают изотермические координаты в окрестности каждой точки $M^2$. Отметим, что
  эти координаты~— локальные: они не определены, вообще говоря, на всем 2-мерном
  многообразии; при переходе от одной точки к другой комплексный потенциал будет
  меняться.] <ans:analytic-isothermal>

#source(340)#answer[@pr:mercator-projection][а)~Рассмотрим на поверхности сферы
  некоторую кривую $phi = phi(theta)$. При движении по этой кривой стрелка
  компаса образует с направлением движения угол $psi$, определяемый
  соотношениями $tg psi = sin theta (dd phi)/(dd theta)$. Здесь угол $psi$
  измеряется от оси $y$ по часовой стрелке. На карте мы получим
  $(dd y)/(dd x) = tg (psi + pi/2) = -1/(tg psi)$. Из этих двух соотношений
  следует
  $
    sin theta (dd phi)/(dd theta) = -(dd x\/dd theta)/(dd y\/dd theta)
    = -(partial x\/partial theta + (partial x\/partial phi)(dd phi\/dd theta))
    /(partial y\/partial theta + (partial y\/partial phi)(dd phi\/dd theta)), \
    ((partial y)/(partial theta)
      + (partial y)/(partial phi) (dd phi)/(dd theta)) (dd phi)/(dd theta)
    sin theta
    = -(partial x)/(partial theta)
    - (partial x)/(partial phi) (dd phi)/(dd theta).
  $
  Поскольку это соотношение должно выполняться в рассматриваемой точке при любом
  значении $dd phi\/dd theta$, то, приравняв коэффициенты при одинаковых
  степенях производной $dd phi\/dd theta$ в правой и левой частях, получим
  $
    (partial y)/(partial phi) = 0, quad y = y(theta), quad
    (partial x)/(partial theta) = 0, quad x = x(phi), \
    -sin theta (partial y)/(partial theta) = (partial x)/(partial phi).
  $
  Из двух предпоследних соотношений следует, что левая часть последнего зависит
  только от $theta$, в то время как правая зависит только от $phi$, поэтому обе
  части этого соотношения должны быть постоянными. Эту постоянную мы положим
  равной единице. Таким образом, в проекции Меркатора отображение задается
  формулами
  $
    x = phi, quad y = -integral (dd theta)/(sin theta) = ln ctg theta/2.
  $

  б)~$dd s^2 = dd theta^2 + sin^2 theta dd phi^2
  = sin^2 theta (dd x^2 + dd y^2)
  = (dd x^2 + dd y^2)/(ch^2 y)$.] <ans:mercator-projection>

#answer[@pr:velocity-space-metric][$dd s^2 = (dd v^2)/(1 - v^2\/c^2)^2
  + (v^2 dd phi^2)/(1 - v^2\/c^2)$.] <ans:velocity-space-metric>

#answer[@pr:velocity-rapidity][$dd s^2
  = dd chi^2 + sh^2 chi dd phi^2$.] <ans:velocity-rapidity>

#answer[@pr:velocity-polar][$dd s^2
  = (4 (dd rho^2 + rho^2 dd phi^2))/(1 - rho^2)^2$.] <ans:velocity-polar>

#answer[@pr:bending-into-four-space][#run-in[Указание]Построить изометрическое
  отображение трехмерного пространства в четырехмерное в виде трехмерной
  цилиндрической поверхности.] <ans:bending-into-four-space>

#source(341)#answer[@pr:general-helicoidal-surfaces][#run-in[Указание]Лучше
  доказывать обратный ход изгибания: поверхность вращения $S$ вида
  $
    x = g(u) cos phi, quad y = g(u) sin phi, quad
    z = -integral sqrt(1 - g'^2) dd u
  $
  с метрикой $dd s^2 = dd u^2 + g^2 (u) dd phi^2$ изгибать в винтовые
  поверхности $S_h$ вида $x = sqrt(g^2 - h^2) cos (phi + h F(u))$,
  $y = sqrt(g^2 - h^2) sin (phi + h F(u))$, $z = h phi + h^2 F(u) + G(u, h)$.

  #run-in[Решение]Пункты а) и б) очевидны. Для доказательства пункта в) вычислим
  сначала метрику общей винтовой поверхности. Получим
  $dd s^2 = (1 + f'^2 (u)) dd u^2 + 2 h f'(u) dd u dd v
  + (h^2 + u^2) dd v^2$. Сделаем замену переменных $u = u(r)$, $v = H(r) + phi$.
  В новых переменных метрика представится в виде
  #multline[$
    dd s^2 = ((1 + f'^2 (u(r))) u'^2 (r) + 2 h f'(r) u'(r) H'(r)
      + (h^2 + u^2 (r)) H'^2 (r)) dd r^2 + \
    + 2 (h f'(r) u'(r) + (h^2 + u^2 (r)) H'(r)) dd r dd phi
    + (h^2 + u^2 (r)) dd phi^2.
  $]
  Чтобы прийти к метрике вращения, достаточно потребовать, чтобы
  $h f'(r) u'(r) + (h^2 + u^2 (r)) H'(r) = 0$ и
  $((1 + f'^2 (u(r))) u'^2 (r) + 2 h f'(r) u'(r) times H'(r)
    + (h^2 + u^2 (r)) H'^2 (r)) = 1$. Получим требуемые замены:
  $
    r(u) = integral sqrt(1 + (u^2 f'^2 (u))/(h^2 + u^2)) dd u, quad
    H(r) = -integral (h f'(u) dd u)/(h^2 + u^2),
  $
  где $u = u(r)$, приводящие к метрике вращения вида
  $dd s^2 = dd r^2 + G^2 (r) dd phi^2$, где $G^2 = h^2 + u^2 (r)$.

  Обратно, имея метрику вида $dd s^2 = dd r^2 + G^2 (r) dd phi^2$, легко так
  подобрать замены $r = r(u)$, $phi = v - H(r)$, чтобы получилась метрика общей
  винтовой поверхности с соответствующей функцией $f(u)$;

  г)~требуемое изгибание дается формулами
  $
    x = sqrt(g^2 (u) - h^2) cos (phi + h F(u)), \
    y = sqrt(g^2 (u) - h^2) sin (phi + h F(u)), \
    z = h phi + h^2 F(u) + G(u, h),
  $
  где
  $
    F(u) = integral (R dd u)/(g (g^2 - h^2)), quad
    G(u) = -integral (g R dd u)/(g^2 - h^2)
  $
  и $R^2 = g^2 - h^2 - g^2 g'^2$, а $h$~— числовой параметр;

  #source(342)д)~так как $x(u, v; t) = u cos (v + t)$,
  $y(u, v; t) = u sin (v + t)$, $z(u, v; t) = h (v + t) + f(u)$, то изгибание
  скольжения порождается винтовым движением всего пространства, состоящим из
  поступательного движения параллельно оси $O z$ с постоянным вектором скорости
  $bf(v) = (0, 0, h)$ и вращательного движения вокруг оси $O z$ с постоянной
  угловой скоростью 1. Выпишите закон перехода от точки $(x, y, z)$ к ее
  положению в момент $t$, выделив в нем поступательную и вращательную
  части.] <ans:general-helicoidal-surfaces>

#answer[@pr:sliding-bending-revolution][Пусть $gamma_0$:
  $bf(u) = bf(u)(t; u_0, v_0)$, $bf(v) = bf(v)(t; u_0, v_0)$~— траектория точки
  $(u_0, v_0)$ при изгибании скольжения. Пусть точка $(u_0, v_0)$ соответствует
  значению $t = 0$. При изометрии, порожденной изгибанием скольжения при данном
  значении параметра $t$, каждая дуга кривой $gamma$, начинающаяся в
  $(u_0, v_0)$, переходит в дугу той же кривой, начинающейся в ее точке,
  соответствующей значению $t$. Проведем через точки кривой $gamma_0$
  ортогональные к ней геодезические $Gamma_t$ и отметим на каждой из них точку
  $M_t (d)$ на некотором одинаковом расстоянии $d$ от соответствующей точки на
  $gamma_0$. Так как окрестность точки $(u_0, v_0)$ изометрична окрестности
  точки
  $
    bf(u) = bf(u)(t; u_0, v_0), quad bf(v) = bf(v)(t; u_0, v_0)
  $
  при любом малом $t$, то при этой изометрии геодезической $Gamma_0$, выходящей
  из точки $(u_0, v_0)$ ортогонально к $gamma_0$, соответствует геодезическая
  $Gamma_t$, тоже выходящая ортогонально к $gamma_0$ в соответствующей точке, и
  в силу сохранения расстояний, точке $M_0 (d) in Gamma_0$ окажется
  соответствующей точка $M_t (d)$. Следовательно, при разных $d$ точки $M_t (d)$
  будут траекториями точек $M_0 (d)$, которые мы обозначим через $gamma_d$. В
  силу соответствия дуг на $gamma_d$ по изометрии, геодезическая кривизна каждой
  кривой $gamma_d$ постоянна. Введем полугеодезическую систему координат, взяв
  за семейство параллельных геодезических линии $Gamma_t$ и за ортогональные к
  ним линии~— кривые $gamma_d$. Для удобства записи оставим за новыми
  координатами прежние обозначения $(u, v)$. Форма длины в полугеодезических
  координатах имеет вид $dd s^2 = dd u^2 + G(u, v) dd v^2$, причем кривым
  $gamma_d$ соответствуют линии $u = "const"$. Вычисляя геодезическую кривизну
  $k_g$ этих линий, получаем, что $k_g = 1/(2 G) (partial G)/(partial u)$. Но
  так как она постоянна вдоль каждой линии $u = "const"$, то выражение
  $(partial ln G)/(partial u)$ от $v$ не зависит, следовательно, на самом деле
  $G(u, v) = G(u)$, а это и означает, что метрика $dd s^2$ является метрикой
  вращения.] <ans:sliding-bending-revolution>
