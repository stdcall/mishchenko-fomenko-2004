#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:curves-more>)

#answer[@pr:epicycloid-conchoid-curvature][Радиусы кривизны:
  а)~$(4 a m(1 + m))/(1 + 2 m) abs(sin t/2)$;
  б)~$(a(y^4 + 2 b y^3 + a^2 b^2)^(3\/2))/(y^3
  abs(2 a^2 b - y^3 - 3 b y^2))$.] <ans:epicycloid-conchoid-curvature>

#answer[@pr:plane-curvature-more][а)~$abs(cos x)$; б)~$1/6$; в)~$2/(a pi)$;
  г)~$3/(8 a abs(sin(t \/ 2)))$.] <ans:plane-curvature-more>

#answer[@pr:polar-curvature-more][а)~$(2 + phi^2)/(a(1 + phi^2)^(3\/2))$;
  б)~$(k(k + 1) + phi^2)/(a phi^(k - 1) (k^2 + phi^2)^(3\/2))$;
  в)~$1/sqrt(1 + (ln a)^2)$.] <ans:polar-curvature-more>

#answer[@pr:graph-curvature-functions][а)~$abs(sin x)/(1
    + cos^2 x)^(3\/2)$.] <ans:graph-curvature-functions>

#answer[@pr:space-cycloid-curvature][$k = 1/4
  sqrt(1 + sin^2 t/2)$.] <ans:space-cycloid-curvature>

#answer[@pr:natural-to-parametric][а)~$bf(r) = (a/2 (sin 4 t + 2 sin 2 t),
    -a/2 (cos 4 t + 2 cos 2 t))$;

  б)~$bf(r) = (a(2 t + sin 2 t), a(2 - cos 2 t))$~— циклоида;

  в)~$bf(r) = (a cos t, a ln (tg abs(pi/4 + t/2)) - a sin t)$~—
  трактриса.] <ans:natural-to-parametric>

#answer[@pr:osculating-plane-cubic][$9 x - 27 y - z + 7
  = 0$.] <ans:osculating-plane-cubic>

#answer[@pr:same-osculating-plane][Для соприкасающейся плоскости находим
  уравнение $c x - a y = b c - a d$, не содержащее параметра $u$. Подставляя в
  это уравнение выражение для $x$, $y$ через $u$, получаем тождество, откуда
  заключаем, что кривая действительно лежит в своей соприкасающейся
  плоскости.] <ans:same-osculating-plane>

#answer[@pr:frenet-lines-point][Соприкасающаяся плоскость:
  $6 x - 8 y - z + 3 = 0$. Главная нормаль: $x = 1 - 31 lambda$,
  $y = 1 - 26 lambda$, $z = 1 + 22 lambda$. Бинормаль: $x = 1 + 6 lambda$,
  $y = 1 - 8 lambda$, $z = 1 - lambda$.] <ans:frenet-lines-point>

#source(328)#answer[@pr:normal-segment-curve][$y
  = 1$.] <ans:normal-segment-curve>

#answer[@pr:helix-lines-planes][Касательная:
  $bf(r) = (a cos t - a lambda sin t, a sin t + a lambda cos t, b(lambda + t))$.
  Нормальная плоскость: $a x sin t - a y cos t - b z + b^2 t = 0$. Бинормаль:
  $bf(r) = (a cos t + b lambda sin t, a sin t - b lambda cos t,
    b t + a lambda)$. Соприкасающаяся плоскость:
  $b x sin t - b y cos t + a z - a b t = 0$. Главная нормаль:
  $bf(r) = ((a + lambda) cos t, (a + lambda) sin t,
    b t)$.] <ans:helix-lines-planes>

#answer[@pr:cubic-lines-planes][Касательная: $x = 1 + 2 lambda$, $y = -lambda$,
  $z = 1 + 3 lambda$. Нормальная плоскость: $2 x - y + 3 z - 5 = 0$. Бинормаль:
  $x = 1 - 3 lambda$, $y = -3 lambda$, $z = 1 + lambda$. Соприкасающаяся
  плоскость: $3 x + 3 y - z - 2 = 0$. Главная нормаль: $x = 1 - 8 lambda$,
  $y = 11 lambda$, $z = 1 + 9 lambda$.] <ans:cubic-lines-planes>

#answer[@pr:deviation-from-planes][а)~$d tilde 1/6 k_0 kappa.alt_0 s^3$,
  $s -> 0$; б)~$d tilde 1/2 k_0 s^2$, $s -> 0$.] <ans:deviation-from-planes>

#answer[@pr:curvature-torsion-radii][$R = x/2 (x^2/a^2 + a^2/(2 x^2))^2$,
  $r = -x/2 (x^2/a^2 + a^2/(2 x^2))^2$.] <ans:curvature-torsion-radii>

#answer[@pr:cone-constant-angle][$v = C e^((u ctg theta)/sqrt(
    1
    + k^2
  ))$.] <ans:cone-constant-angle>

#answer[@pr:generalized-helix-criteria][а)~Пусть $bf(a)$~— единичный вектор
  фиксированного направления. Тогда $⟨bf(a), bf(v)⟩ = cos v quad (v = "const")$.
  Так как $dd/(dd s) ⟨bf(a), bf(v)⟩
  = ⟨bf(a), dot(bf(v))⟩ = 0$, то $k ⟨bf(a), bf(n)⟩ = 0$. Исключая случай, когда
  $k = 0$ (прямые), получаем $⟨bf(a), bf(n)⟩ = 0$. Следовательно, нормали
  перпендикулярны фиксированному направлению. Обратно, если $bf(n)$
  перпендикулярен фиксированному направлению, то $⟨bf(a), bf(v)⟩ = "const"$.

  б)~Пусть $kappa.alt != 0$. Из $⟨bf(a), bf(n)⟩ = 0$ и третьей формулы Френе
  вытекает $⟨bf(a), dot(bf(b))⟩ = 0$, откуда $⟨bf(a), bf(b)⟩ = "const"$.
  Обратно, дифференцируя это равенство, получаем $⟨bf(a), bf(n)⟩ = 0$.

  в)~Дифференцируя равенство $⟨bf(a), bf(n)⟩ = 0$, получаем $k ⟨bf(a), bf(v)⟩
  = kappa.alt ⟨bf(a), bf(b)⟩$, откуда $k/kappa.alt
  = (⟨bf(a), bf(b)⟩)/(⟨bf(a), bf(v)⟩)
  = "const"$. Обратно, из первой и третьей формул Френе следует
  $dot(bf(v))/k + dot(bf(b))/kappa.alt = bf(0)$, откуда
  $kappa.alt/k dot(bf(v)) + dot(bf(b)) = bf(0)$,
  $kappa.alt/k bf(v) + bf(b) = "const" = bf(a)$. Умножая скалярно на $bf(n)$,
  получаем $⟨bf(a), bf(n)⟩ = 0$.] <ans:generalized-helix-criteria>

#answer[@pr:generalized-helix-integral][Показать, что для этой кривой
  $k/kappa.alt = "const"$, и воспользоваться
  задачей~@pr:generalized-helix-criteria.] <ans:generalized-helix-integral>

#answer[@pr:generalized-helix-example][Показать, что $k/kappa.alt = 1$, и
  воспользоваться задачей~@pr:generalized-helix-criteria. Искомый вектор
  $bf(e) = bf(v) + bf(b) = (1, 0, 1)$.] <ans:generalized-helix-example>

#source(329)#answer[@pr:binormal-image-circle][Согласно
  задаче~@pr:generalized-helix-criteria,
  $(dd/(dd s) bf(b), (dd^2)/(dd s^2) bf(b), (dd^3)/(dd s^3) bf(b)) = 0$, поэтому
  сферическая индикатриса является плоской кривой. А так как она лежит на сфере,
  то она является окружностью.] <ans:binormal-image-circle>

#answer[@pr:bertrand-properties][а)~Пусть $bf(r) = bf(r)(s)$~— уравнение кривой
  $gamma$ в натуральном параметре. Тогда кривую $gamma^*$ можно задать в виде
  $bf(r)^* = bf(r)(s) + a(s) bf(n)(s)$, где $bf(n)(s)$~— главная нормаль к
  кривой $gamma$, а $a(s)$~— некоторая скалярная функция. Ясно, что, вообще
  говоря, $s$ не является натуральным параметром на кривой $gamma^*$. Имеем
  $dd/(dd s) bf(r)^* = bf(v) + bf(n) dd/(dd s) a
  + a(-k bf(v) + kappa.alt bf(b))$. Далее, из условия вытекает, что
  $⟨dd/(dd s) bf(r)^*, bf(n)⟩
  = ⟨dd/(dd s) bf(r)^*, bf(n)^*⟩$. Так как вектор $dd/(dd s) bf(r)^*$ параллелен
  вектору $bf(v)^*$, то $⟨dd/(dd s) bf(r)^*, bf(n)^*⟩ = 0$. Итак, доказано, что
  $⟨dd/(dd s) bf(r)^*, bf(n)⟩ = 0$. Подставляя выражение для
  $dd/(dd s) bf(r)^*$, получаем, что $dd/(dd s) a = 0$, т.~е. $a = "const"$.

  б)~Из решения предыдущего пункта следует, что
  $
    dd/(dd s) bf(r)^* = bf(v)(1 - a k) + a kappa.alt bf(b).
  $
  Продифференцируем это равенство по $s$ и воспользуемся формулой Френе. Получим
  $
    (dd^2)/(dd s^2) bf(r)^* = k bf(n)(1 - a k) + bf(v) dd/(dd s) (1 - a k)
    + a (dd/(dd s) kappa.alt) bf(b) - a kappa.alt^2 bf(n).
  $
  Заметим, что в соприкасающейся плоскости кривой $gamma^*$ лежат векторы
  $dd/(dd s) bf(r)^*$, $(dd^2)/(dd s^2) bf(r)^*$, $bf(n)^*$. Но по условию
  $bf(n) = plus.minus bf(n)^*$, поэтому векторы
  $(dd/(dd s) bf(r)^*) times bf(n) = (1 - a k) bf(b) - a kappa.alt bf(v)$,
  $((dd^2)/(dd s^2) bf(r)^*) times bf(n)
  = (dd/(dd s) (1 - a k)) bf(b) - a (dd/(dd s) kappa.alt) bf(v)$ коллинеарны.
  Следовательно, координаты этих векторов пропорциональны, т.~е.
  $((dd \/ dd s)(1 - a k))/(1 - a k)
  = (a (dd \/ dd s) kappa.alt)/(a kappa.alt)$, что эквивалентно равенству
  $dd/(dd s) ((1 - a k)/kappa.alt) = 0$. Отсюда
  $(1 - a k)/kappa.alt = b = "const"$, т.~е. $a k + b kappa.alt = 1$, где $a$ и
  $b$~— некоторые постоянные.] <ans:bertrand-properties>

#answer[@pr:bertrand-linear-relation][Пусть исходная кривая задана в виде
  $bf(r) = bf(r)(s)$. Покажем, что в качестве кривой, составляющей с исходной
  пару Бертрана, можно взять кривую $bi(rho)(s) = bf(r)(s) + a bf(n)(s)$, где
  $bf(n)(s)$~— вектор нормали к исходной кривой.

  #source(330)Легко показать, что
  $dd/(dd s) bi(rho) = (1 - a k) bf(v)(s) + a kappa.alt bf(b)(s)$
  перпендикулярен $bf(n)(s)$. Далее, легко проверить, что
  $
    (dd^2)/(dd s^2) bi(rho) = (1 - a k) k bf(n) - a (dd/(dd s) k) bf(v)
    + a dd/(dd s) kappa.alt bf(b) - a kappa.alt^2 bf(n).
  $
  Для доказательства того факта, что $bi(rho)(s) = bf(r)(s) + a bf(n)(s)$
  составляет с исходной кривой пару Бертрана, достаточно показать, что векторы
  $dd/(dd s) bi(rho)$, $(dd^2)/(dd s^2) bi(rho)$ и $bf(n)$ компланарны, т.~е.
  параллельны одной плоскости. Для этого достаточно проверить, что векторы
  $(dd/(dd s) bi(rho)) times bf(n)$ и $((dd^2)/(dd s^2) bi(rho)) times bf(n)$
  пропорциональны. Легко показать, что
  $
    (dd/(dd s) bi(rho)) times bf(n) = (1 - a k) bf(b) - a kappa.alt bf(v), quad
    ((dd^2)/(dd s^2) bi(rho)) times bf(n)
    = -a (dd/(dd s) k) bf(b) - (dd/(dd s) kappa.alt) a bf(v).
  $

  Так как $(1 - a k)/kappa.alt = b = "const"$, то
  $dd/(dd s) ((1 - a k)/kappa.alt) = 0$. Это равенство можно переписать в виде
  $(-a (dd \/ dd s) k)/(1 - a k) = (a (dd \/ dd s) kappa.alt)/(a kappa.alt)$.
  Отсюда следует, что векторы $(dd/(dd s) bi(rho)) times bf(n)$ и
  $((dd^2)/(dd s^2) bi(rho)) times bf(n)$
  пропорциональны.] <ans:bertrand-linear-relation>

#answer[@pr:bertrand-constant-curvature][Воспользоваться
  задачей~@pr:bertrand-linear-relation. Положить $b = 0$,
  $a = 1\/k$.] <ans:bertrand-constant-curvature>

#answer[@pr:common-binormals][Пусть кривая $gamma$ задана в натуральной
  параметризации $bf(r) = bf(r)(s)$. Тогда кривая $gamma^*$ задается в виде
  $bi(rho)(s) = bf(r)(s) + lambda bf(b)(s)$. Так как бинормаль кривой $gamma^*$
  параллельна $bf(b)$, то $⟨bf(b), dd/(dd s) bi(rho)⟩ = 0$. Отсюда
  $dd/(dd s) lambda = 0$, т.~е. $lambda$~— постоянная величина. Поэтому
  $dd/(dd s) bi(rho) = bf(v) - lambda kappa.alt bf(n)$ и
  $(dd^2)/(dd s^2) bi(rho) = k bf(n) - dot(lambda) kappa.alt bf(n)
  - lambda dot(kappa.alt) bf(n) + lambda kappa.alt k bf(v)
  - lambda kappa.alt^2 bf(b)$. Заметим теперь, что
  $⟨(dd^2)/(dd s^2) bi(rho), bf(b)⟩ = 0$, поэтому $lambda kappa.alt^2 = 0$. Так
  как кривые $gamma$ и $gamma^*$ различны, то
  $kappa.alt = 0$.] <ans:common-binormals>

#answer[@pr:normals-are-binormals][Пусть $bf(r) = bf(r)(s)$~— натуральная
  параметризация кривой $gamma$. Запишем уравнение кривой $gamma^*$ в виде
  $bi(rho)(s) = bf(r)(s) + lambda(s) bf(n)(s)$, где $bf(n)(s)$~— вектор главной
  нормали кривой $gamma$, а $lambda(s)$~— некоторая скалярная функция. Имеем
  $dd/(dd s) bi(rho) = bf(v) + lambda(-k bf(v) + kappa.alt bf(b))
  + dot(lambda) bf(n)$. Так как $⟨dd/(dd s) bi(rho), bf(b)^*⟩ = 0$, то
  $⟨dd/(dd s) bi(rho), bf(n)⟩ = 0$. Отсюда $lambda = "const"$ и
  $dd/(dd s) bi(rho) = bf(v) + lambda(-k bf(v) + kappa.alt bf(b))$. Далее,
  #source(331)вектор $(dd^2)/(dd s^2) bi(rho) = -lambda dot(k) bf(v)
  + (k - lambda k^2 - lambda kappa.alt^2) bf(n)
  + lambda dot(kappa.alt) bf(b)$ ортогонален вектору $bf(b)^* = bf(n)$.
  Следовательно, $k - lambda k^2 - lambda kappa.alt^2 = 0$, т.~е.
  $k = lambda(k^2 + kappa.alt^2)$.] <ans:normals-are-binormals>

#answer[@pr:involute-curvature-torsion][Пусть $k$ и $kappa.alt$~— соответственно
  кривизна и кручение исходной кривой, параметризованной натуральным параметром
  $s$, а $k^*$ и $kappa.alt^*$~— соответственно кривизна и кручение ее
  эвольвенты. Тогда
  $
    k^* = sqrt(k^2 + kappa.alt^2)/abs(s k), quad
    kappa.alt^* = kappa.alt^2/(s k(k^2 + kappa.alt^2)) dd/(dd s) (k/kappa.alt).
  $
] <ans:involute-curvature-torsion>

#answer[@pr:slope-line-involute][У линий откоса отношение $k/kappa.alt$
  постоянно. Отсюда по задаче~@pr:involute-curvature-torsion получаем
  требуемое.] <ans:slope-line-involute>

#answer[@pr:pedal-equation][Уравнение подеры будем искать в виде
  $bi(rho)(t) = bf(r)(t) + lambda(t) bf(r)'(t)$. Скалярную функцию $lambda$
  найдем из условия $⟨bi(rho), bf(r)'⟩ = 0$. Имеем
  $lambda = -(⟨bf(r), bf(r)'⟩)/abs(bf(r)')^2$. Отсюда $bi(rho)(t)
  = bf(r) - bf(r)' (⟨bf(r), bf(r)'⟩)/abs(bf(r)')^2$.] <ans:pedal-equation>

#answer[@pr:helix-pedal][$x = a(cos t + (h^2 t)/(a^2 + h^2) sin t)$,
  $y = a(sin t - (h^2 t)/(a^2 + h^2) cos t)$,
  $z = (a^2 h t)/(a^2 + h^2)$.] <ans:helix-pedal>

#answer[@pr:osculating-circle-examples][а)~Единичный вектор бинормали
  $bf(b) = (-1, 0, 0)$ параллелен оси $O x$. Соприкасающаяся плоскость кривой в
  рассматриваемой точке совпадает с плоскостью $y O z$. Центр соприкасающейся
  окружности находится в точке $(0, 1, 0)$. Радиус этой окружности равен 1.
  Соприкасающуюся окружность можно задать уравнениями $(y - 1)^2 + z^2 = 1$,
  $x = 0$;

  б)~$(x - 1/2)^2 + (y + 3)^2 + (z - 4)^2 = 81/4$,
  $2 x - 2 y - z - 3 = 0$.] <ans:osculating-circle-examples>

#answer[@pr:cubic-osculating-sphere][Воспользуемся
  задачей~@pr:osculating-sphere-formula. Радиус кривизны кривой равен
  $
    R = (1 + 4 t^2 + 9 t^4)^(3\/2)/(36 t^4 + 36 t^2 + 4)^(1\/2).
  $
  Далее,
  $
    dot(R) = (dd R)/(dd s) = (dd R)/(dd t) (dd t)/(dd s), quad
    (dd s)/(dd t) = (1 + 4 t^2 + 9 t^4)^(1\/2).
  $
  Отсюда получаем, что радиус соприкасающейся сферы
  равен~$1/2$.] <ans:cubic-osculating-sphere>

#answer[@pr:osculating-sphere-examples][а)~$(a^2 + h^2)/a$;
  б)~$(e^t + e^(-t))^2 sqrt(1/2 + (e^t - e^(-t))^2)$;
  в)~$3 sqrt(2) e^t$.] <ans:osculating-sphere-examples>

#answer[@pr:helix-sphere-centers][Винтовая линия, которая лежит на цилиндре
  $x^2 + y^2 = h^4/a^2$ и имеет шаг $2 pi h$.] <ans:helix-sphere-centers>

#source(332)#answer[@pr:third-order-plane-contact][Пусть рассматриваемая кривая
  имеет параметризацию $x = x(t)$, $y = y(t)$, $z = z(t)$. Рассмотрим функцию
  $
    phi(t) = mat(
      delim: "|",
      x(t) - x(t_0), y(t) - y(t_0), z(t) - z(t_0);
      x'(t_0), y'(t_0), z'(t_0);
      x''(t_0), y''(t_0), z''(t_0)
    ).
  $
  Разложим $x(t)$, $y(t)$ и $z(t)$ в ряды Тейлора и в выражении для функции
  $phi(t)$ коэффициент при $(t - t_0)^3$ приравняем к нулю. Получим
  $
    mat(
      delim: "|",
      x'''(t_0), y'''(t_0), z'''(t_0);
      x''(t_0), y''(t_0), z''(t_0);
      x'(t_0), y'(t_0), z'(t_0)
    ) = 0.
  $
  Следовательно, кручение рассматриваемой кривой равно
  0.] <ans:third-order-plane-contact>

#answer[@pr:caustic-point-source][$bf(R) = bf(r)
  + (⟨bf(r), bf(n)⟩)/(2 k abs(bf(r))^2
  + ⟨bf(r), bf(n)⟩)
  (⟨bf(r), bf(n)⟩ bf(n)
    - ⟨bf(r), bf(v)⟩ bf(v))$.] <ans:caustic-point-source>

#answer[@pr:caustic-point-source-parameter][$bf(R) = bf(r)
  + (bf(r)' times bf(r))/(2 abs(bf(r))^2 (bf(r)' times bf(r)'')
  + (bf(r)' times bf(r)) abs(bf(r)')^2)
  ((bf(r)' times bf(r)) [bf(r)']
    - ⟨bf(r), bf(r)'⟩ bf(r)')$.] <ans:caustic-point-source-parameter>

#answer[@pr:caustic-parallel-rays][$bf(R) = bf(r)
  + (⟨bf(e), bf(n)⟩)/(2 k)
  (bf(n) ⟨bf(e), bf(n)⟩
    - bf(v) ⟨bf(e), bf(v)⟩)$. Если кривая задана уравнением $bf(r) = bf(r)(t)$,
  то
  $
    bf(R) = bf(r) + (bf(r)' times bf(e))/(2 (bf(r)' times bf(r)''))
    ((bf(r)' times bf(e)) [bf(r)']
      - ⟨bf(r)', bf(e)⟩ bf(r)').
  $
  Если кривая задана уравнением $y = f(x)$, то
  $
    X = x - (m - l f'(x))^2/(2 f''(x)) f'(x)
    - ((m - l f'(x))(l + m f'(x)))/(2 f''(x)), \
    Y = f(x) + (m - l f'(x))^2/(2 f''(x))
    - ((m - l f'(x))(l + m f'(x)))/(2 f''(x)) f'(x),
  $
  где $bf(e) = (l, m)$.] <ans:caustic-parallel-rays>

#answer[@pr:evolutes-involutes][а)~Пусть эллипс задан в параметрическом виде:
  $x(t) = a cos t$, $y(t) = b sin t$. Тогда эволюта эллипса задается в виде
  $
    x(t) = (a^2 - b^2)/a cos^3 t, quad y(t) = (b^2 - a^2)/b sin^3 t.
  $

  #source(333)Радиус кривизны равен $(a^2 sin^2 t + b^2 cos^2 t)^(3\/2)/(a b)$.
  Чтобы найти уравнение эвольвенты эллипса, запишем выражение для длины дуги
  эллипса:
  $
    s(t) = integral sqrt(a^2 sin^2 t + b^2 cos^2 t) dd t.
  $
  Заметим, что этот интеграл в элементарных функциях не берется. Отсюда получаем
  уравнение эвольвенты:
  $
    x = a cos t + (s(t) - C) (a sin t)/(s'(t)), quad
    y = b sin t - (s(t) - C) (b cos t)/(s'(t)).
  $
  Здесь $C$~— произвольная постоянная.

  б)~Пусть гипербола параметризована следующим образом: $x(t) = a ch t$,
  $y(t) = b sh t$. Тогда уравнение эволюты имеет вид
  $
    x = (a^2 + b^2)/a ch^3 t, quad y = -(a^2 + b^2)/b sh^3 t.
  $
  Радиус кривизны гиперболы равен $(a^2 sh^2 t + b^2 ch^2 t)^(3\/2)/(a b)$.

  в)~Параметризуем параболу следующим образом: $x(t) = t$, $y(t) = t^2/(2 p)$.
  Эволюта задается в виде $x = -t^3/p^2$, $y = p + (3 t^2)/(2 p)$. Радиус
  кривизны параболы равен $p (1 + t^2/p^2)^(3\/2)$.

  г)~Эволюта этой кривой задается в виде $x = -a pi + a(t' - sin t')$,
  $y = -2 a + a(1 - cos t')$, $t' = t + pi$. Радиус кривизны данной кривой равен
  $R = 4 a abs(sin t/2)$.

  д)~#run-in[Указание]Перейти к декартовым координатам.

  Уравнение эволюты имеет следующий вид: $x = a/3 (cos phi - cos^2 phi + 2)$,
  $y = a/3 (1 - cos phi) sin phi$. Эта кривая является кардиоидой. Чтобы
  убедиться в этом, достаточно сделать замену $phi = pi - t$ и произвести замену
  координат $X = -(x - 2/3 a)$, $Y = y$. Радиус кривизны исходной кривой равен
  $4/3 a abs(cos phi/2)$.

  е)~Эволюта: $x = x - a sh x/a ch x/a$, $y = 2 a ch x/a$. Радиус кривизны:
  $a ch^2 x/a$. Эвольвента цепной линии, проходящая через ее вершину, задается в
  виде $(a(ln tg t/2 + cos t), a sin t)$, т.~е. является трактрисой.

  #source(334)ж)~Эволюта:
  $
    x = (a phi cos phi)/(phi^2 + 2) - (a(phi^2 + 1))/(phi^2 + 2) sin phi, quad
    y = (a phi sin phi)/(phi^2 + 2) + (a(phi^2 + 1))/(phi^2 + 2) cos phi.
  $
  Радиус кривизны: $(a(1 + phi^2)^(3\/2))/(2 + phi^2)$.

  Эвольвента:
  $
    x & = a phi cos phi - (C + s) (cos phi - phi sin phi)/sqrt(1 + phi^2), \
    y & = a phi sin phi - (C + s) (sin phi + phi cos phi)/sqrt(1 + phi^2),
  $
  где $s = a/2 (phi sqrt(1 + phi^2) + ln (phi + sqrt(1 + phi^2)))$, а $C$~—
  произвольная постоянная.] <ans:evolutes-involutes>

#answer[@pr:logarithmic-spiral-evolute][Эволюта логарифмической спирали задается
  в виде
  $
    x = -a^phi ln a sin phi, quad y = a^phi ln a cos phi.
  $
  Легко проверить, что эти формулы можно переписать следующим образом:
  $
    x & = (a^(-pi\/2) ln a) a^(pi\/2 + phi) cos (pi/2 + phi), \
    y & = (a^(-pi\/2) ln a) a^(pi\/2 + phi) sin (pi/2 + phi).
  $
  Теперь легко проверить, что эти уравнения задают логарифмическую спираль с тем
  же самым параметром $a$, повернутую относительно исходной на
  угол~$pi/2 - (ln ln a)/(ln a)$ при $a > 1$ и на угол~$-pi/2 - (ln(-ln a))/(ln
  a)$ при $0 < a < 1$.] <ans:logarithmic-spiral-evolute>

#answer[@pr:circle-involute][$x = a cos t + (a t - C) sin t$,
  $y = a sin t - (a t - C) cos t$, где $C$~— произвольная
  постоянная.] <ans:circle-involute>

#answer[@pr:steiner-curvature-radius][
  $8 r abs(sin t/2)$.
] <ans:steiner-curvature-radius>

#answer[@pr:astroid-evolute][Зададим астроиду параметрически: $x = R cos^3 t/4$,
  $y = R sin^3 t/4$.

  Эволюта:
  $
    x = R cos t/4 (cos^2 t/4 + 3 sin^2 t/4), quad
    y = R sin t/4 (sin^2 t/4 + 3 cos^2 t/4).
  $
  Ортогональным преобразованием $X = 1/sqrt(2) (x - y)$,
  $Y = 1/sqrt(2) (x + y)$, т.~е. поворотом на угол $pi/4$, уравнения эволюты
  приводятся к виду
  $
    x = 2 R cos^3 (t/4 + pi/4), quad y = 2 R sin^3 (t/4 + pi/4).
  $
] <ans:astroid-evolute>

#source(335)#answer[@pr:curvature-equals-evolute][Натуральные уравнения таких
  кривых: $k = 1/(-s + C)$, где $C$~— произвольная
  постоянная.] <ans:curvature-equals-evolute>

#answer[@pr:evolute-natural-equation][$rho = phi(s) phi'(s)$ и
  $sigma = phi(s) + "const"$.] <ans:evolute-natural-equation>

#answer[@pr:curvature-centers-curve][Пусть кривая $gamma$ задана в натуральном
  параметре уравнением $bf(r) = bf(r)(s)$. В этом случае кривая $gamma^*$
  задается уравнением $bi(rho)(s) = bf(r)(s) + 1/k bf(n)(s)$, где $bf(n)(s)$~—
  вектор главной нормали к кривой $gamma$. Заметим, что, вообще говоря, $s$ не
  является натуральным параметром на кривой $gamma^*$. Имеем:
  $
    bi(rho)' = kappa.alt/k bf(b), quad
    bi(rho)'' = dd/(dd s) (kappa.alt/k) bf(b) - kappa.alt^2/k bf(n), quad
    bi(rho)' times bi(rho)'' = kappa.alt^3/k^2 bf(v).
  $
  Отсюда $k^* = k$,
  $kappa.alt^* = k^2/kappa.alt$.] <ans:curvature-centers-curve>

#answer[@pr:osculating-plane-distance][$1/6
  abs((bf(r)', bf(r)'', bf(r)'''))/abs(bf(r)' times bf(r)'')$; в частном случае:
  $1/6 k abs(kappa.alt)$.] <ans:osculating-plane-distance>

#answer[@pr:closed-asymptotic-lines][Показать, что асимптотическое направление
  не может быть перпендикулярно оси вращения.] <ans:closed-asymptotic-lines>

#answer[@pr:total-torsion-any][Надо взять произвольную дугу винтовой линии с
  параллельными касательными в концевых точках и соединить эти точки плоской
  кривой. Концы дуги винтовой линии, конечно, сначала надо немного продлить так,
  чтобы кручение непрерывно перешло в нуль.] <ans:total-torsion-any>

#answer[@pr:jacobi-theorem][Воспользоваться формулой Гаусса--Бонне и формулой
  для прообраза формы площади сферы при гауссовом
  отображении.] <ans:jacobi-theorem>
