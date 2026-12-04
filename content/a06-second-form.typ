#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/a06-second-form.typ": *
#answers-section(<sec:second-form>)

#answer[@pr:second-form-examples][а)~Имеем:
  $
    & bf(r)_u = (-R sin u cos v, -R sin u sin v, R cos u), \
    & bf(r)_v = (-R cos u sin v, R cos u cos v, 0), \
    & bf(r)_u times bf(r)_v
      = (-R^2 cos^2 u cos v, -R^2 cos^2 u sin v, -R^2 cos u sin u), \
    & abs(bf(r)_u times bf(r)_v) = R^2 cos u, \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = (- cos u cos v, - cos u sin v, - sin u), \
    & bf(r)_(u u) = (-R cos u cos v, -R cos u sin v, -R sin u), \
    & bf(r)_(u v) = (R sin u sin v, -R sin u cos v, 0), \
    & bf(r)_(v v) = (-R cos u cos v, -R cos u sin v, 0),
  $
  $
    & L = ⟨ bf(r)_(u u), bf(n) ⟩
      = R(cos^2 u cos^2 v + cos^2 u sin^2 v + sin^2 u) = R, \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩
      = R(- cos u cos v sin u sin v + (- cos u sin v)(- sin u cos v)) = 0, \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩
      = R\((- cos u cos v)(- cos u cos v) + nil \
    & quad quad nil + (- cos u sin v)(- cos u sin v)\) = R cos^2 u.
  $
  Ответ: $R dd u^2 + R cos^2 u dd v^2$.

  б)~Имеем:
  $
    & bf(r)_u = (-a sin u cos v, -a sin u sin v, c cos u), \
    & bf(r)_v = (-a cos u sin v, a cos u cos v, 0), \
    & #source(270)bf(r)_u times bf(r)_v
      = (-a c cos^2 u cos v, -a c cos^2 u sin v, -a^2 cos u sin u), \
    & abs(bf(r)_u times bf(r)_v) = a cos u sqrt(c^2 cos^2 u + a^2 sin^2 u), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = 1/sqrt(c^2 cos^2 u + a^2 sin^2 u)
      (-c cos u cos v, -c cos u sin v, -a sin u), \
    & bf(r)_(u u) = (-a cos u cos v, -a cos u sin v, -c sin u), \
    & bf(r)_(u v) = (a sin u sin v, -a sin u cos v, 0), \
    & bf(r)_(v v) = (-a cos u cos v, -a cos u sin v, 0),
  $
  $
    & L = ⟨ bf(r)_(u u), bf(n) ⟩
      = 1/sqrt(c^2 cos^2 u + a^2 sin^2 u) times nil \
    & quad quad nil times a c(cos^2 u cos^2 v + cos^2 u sin^2 v + sin^2 u)
      = (a c)/sqrt(c^2 cos^2 u + a^2 sin^2 u), \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩
      = 1/sqrt(c^2 cos^2 u + a^2 sin^2 u)
      \(-c cos u cos v a sin u sin v + nil \
    & quad quad nil + (-c cos u sin v)(-a sin u cos v)\) = 0, \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩
      = 1/sqrt(c^2 cos^2 u + a^2 sin^2 u)
      \((-c cos u cos v)(-a cos u cos v) + nil \
    & quad quad nil + (-c cos u sin v)(-a cos u sin v)\)
      = (a c cos^2 u)/sqrt(c^2 cos^2 u + a^2 sin^2 u).
  $
  Ответ: $(a c)/sqrt(c^2 cos^2 u + a^2 sin^2 u) (dd u^2 + cos^2 u dd v^2)$.

  в)~Имеем:
  $
    & bf(r)_u = (-b sin u cos v, -b sin u sin v, b cos u), \
    & bf(r)_v = (-(a + b cos u) sin v, (a + b cos u) cos v, 0), \
    & bf(r)_u times bf(r)_v
      = b(a + b cos u)(- cos u cos v, - cos u sin v, - sin u), \
    & abs(bf(r)_u times bf(r)_v) = b(a + b cos u), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = (- cos u cos v, - cos u sin v, - sin u), \
    & bf(r)_(u u) = (-b cos u cos v, -b cos u sin v, -b sin u), \
    & bf(r)_(u v) = (b sin u sin v, -b sin u cos v, 0), \
    & bf(r)_(v v) = (-(a + b cos u) cos v, -(a + b cos u) sin v, 0),
  $
  $
    & L = ⟨ bf(r)_(u u), bf(n) ⟩
      = b(cos^2 u cos^2 v + cos^2 u sin^2 v + sin^2 u) = b, \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩
      = - cos u cos v b sin u sin v + (- cos u sin v)(-b sin u cos v) = 0, \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩
      = (- cos u cos v)(-(a + b cos u) cos v) + nil \
    & quad quad nil + (- cos u sin v)(-(a + b cos u) sin v)
      = (a + b cos u) cos u.
  $
  Ответ: $b dd u^2 + (a + b cos u) cos u dd v^2$.

  #source(271)г)~Имеем:
  $
    & bf(r)_u = (sh u/a cos v, sh u/a sin v, 1), \
    & bf(r)_v = (-a ch u/a sin v, a ch u/a cos v, 0), \
    & bf(r)_u times bf(r)_v
      = (-a ch u/a cos v, -a ch u/a sin v, a ch u/a sh u/a), \
    & abs(bf(r)_u times bf(r)_v)
      = a ch u/a sqrt(cos^2 v + sin^2 v + sh^2 u/a) = a ch^2 u/a, \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = 1/ch(u \/ a) (- cos v, - sin v, sh u/a), \
    & bf(r)_(u u) = (1/a ch u/a cos v, 1/a ch u/a sin v, 0), \
    & bf(r)_(u v) = (- sh u/a sin v, sh u/a cos v, 0), \
    & bf(r)_(v v) = (-a ch u/a cos v, -a ch u/a sin v, 0),
  $
  $
    & L = ⟨ bf(r)_(u u), bf(n) ⟩
      = 1/(a ch(u \/ a)) (- ch u/a cos^2 v - ch u/a sin^2 v) = -1/a, \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩ = \
    & quad = 1/ch(u \/ a) ((- cos v)(- sh u/a sin v)
        + (- sin v)(sh u/a cos v)) = 0, \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩ = \
    & quad = 1/ch(u \/ a) ((- cos v)(-a ch u/a cos v)
        + (- sin v)(-a ch u/a sin v)) = a.
  $
  Ответ: $-1/a dd u^2 + a dd v^2$.

  д)~Имеем:
  $
    & bf(r)_u = (a cos u cos v, a cos u sin v, -a sin u + a/(sin u)), \
    & bf(r)_v = (-a sin u sin v, a sin u cos v, 0), \
    & bf(r)_u times bf(r)_v = (a^2 sin^2 u cos v - a^2 cos v,
        a^2 sin^2 u sin v - a^2 sin v, a^2 cos u sin u) = \
    & quad quad = (-a^2 cos^2 u cos v, -a^2 cos^2 u sin v, a^2 cos u sin u), \
    & abs(bf(r)_u times bf(r)_v)
      = a^2 cos u sqrt(cos^2 u cos^2 v + cos^2 u sin^2 v + sin^2 u)
      = a^2 cos u, \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = (- cos u cos v, - cos u sin v, sin u), \
    & #source(272)bf(r)_(u u) = (-a sin u cos v, -a sin u sin v,
        -a cos u - (a cos u)/(sin^2 u)), \
    & bf(r)_(u v) = (-a cos u sin v, a cos u cos v, 0), \
    & bf(r)_(v v) = (-a sin u cos v, -a sin u sin v, 0),
  $
  $
    & L = ⟨ bf(r)_(u u), bf(n) ⟩
      = a cos u sin u cos^2 v + nil \
    & quad quad nil + a cos u sin u sin^2 v - a sin u cos u
      - (a cos u sin u)/(sin^2 u) = -a ctg u, \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩
      = (- cos u cos v)(-a cos u sin v) + nil \
    & quad quad nil + (- cos u sin v) a cos u cos v = 0, \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩
      = (- cos u cos v)(-a sin u cos v) + nil \
    & quad quad nil + (- cos u sin v)(-a sin u sin v) = a cos u sin u.
  $
  Ответ: $-a ctg u dd u^2 + a cos u sin u dd v^2$.

  е)~Имеем:
  $
    & bf(r)_u = (cos v, sin v, 0), \
    & bf(r)_v = (-u sin v, u cos v, a), \
    & bf(r)_u times bf(r)_v = (a sin v, -a cos v, u), \
    & abs(bf(r)_u times bf(r)_v) = sqrt(u^2 + a^2), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = ((a sin v, -a cos v, u))/sqrt(u^2 + a^2), \
    & bf(r)_(u u) = (0, 0, 0), quad bf(r)_(u v) = (- sin v, cos v, 0), \
    & bf(r)_(v v) = (-u cos v, -u sin v, 0), \
    & L = ⟨ bf(r)_(u u), bf(n) ⟩ = 0, \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩
      = (a sin v(- sin v) + (-a cos v) cos v)/sqrt(u^2 + a^2)
      = -a/sqrt(u^2 + a^2), \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩
      = (a sin v(-u cos v) + (-a cos v)(-u sin v))/sqrt(u^2 + a^2) = 0.
  $
  Ответ: $(-2 a dd u dd v)/sqrt(u^2 + a^2)$.

  ж)~Выражая $z$ через остальные переменные, имеем $z = f(x, y)$, где
  $f(x, y) = a^3/(x y)$. Тогда
  $
    f_x = -a^3/(x^2 y), quad f_y = -a^3/(x y^2), quad
    f_(x x) = (2 a^3)/(x^3 y), \
    f_(x y) = a^3/(x^2 y^2), quad f_(y y) = (2 a^3)/(x y^3).
  $

  #source(273)По формулам для второй квадратичной формы поверхности
  $z = f(x, y)$ получаем
  $
    & sqrt(1 + f_x^2 + f_y^2) = sqrt(x^4 y^4 + a^6 x^2 + a^6 y^2)/(x^2 y^2), \
    & L = f_(x x)/sqrt(1 + f_x^2 + f_y^2)
      = (2 a^3 y)/(x sqrt(x^4 y^4 + a^6 x^2 + a^6 y^2)), \
    & M = f_(x y)/sqrt(1 + f_x^2 + f_y^2)
      = a^3/sqrt(x^4 y^4 + a^6 x^2 + a^6 y^2), \
    & N = f_(y y)/sqrt(1 + f_x^2 + f_y^2)
      = (2 a^3 x)/(y sqrt(x^4 y^4 + a^6 x^2 + a^6 y^2)).
  $
  Ответ: $(2 a^3)/sqrt(x^4 y^4 + a^6 x^2 + a^6 y^2)
  (y/x dd x^2 + dd x dd y + x/y dd y^2)$.] <ans:second-form-examples>

#answer[@pr:revolution-curvatures][а)~$bf(r)_u = (x', rho' cos phi,
    rho' sin phi)$, $bf(r)_phi = (0, -rho sin phi, rho cos phi)$. Здесь штрих
  означает дифференцирование по $u$. Матрица первой квадратичной формы
  $
    bf(I) = mat((x')^2 + (rho')^2, 0; 0, rho^2);
  $
  $
    & bf(r)_u times bf(r)_phi = (rho rho', -rho x' cos phi, -rho x' sin phi),
      quad abs(bf(r)_u times bf(r)_phi) = rho sqrt((x')^2 + (rho')^2), \
    & bf(n) = (bf(r)_u times bf(r)_phi)/abs(bf(r)_u times bf(r)_phi)
      = ((rho', -x' cos phi, -x' sin phi))/sqrt((x')^2 + (rho')^2), \
    & bf(r)_(u u) = (x'', rho'' cos phi, rho'' sin phi), quad
      bf(r)_(u phi) = (0, -rho' sin phi, rho' cos phi), \
    & bf(r)_(phi phi) = (0, -rho cos phi, -rho sin phi), quad
      L = ⟨ bf(r)_(u u), bf(n) ⟩
      = (x'' rho' - x' rho'')/sqrt((x')^2 + (rho')^2), \
    & M = ⟨ bf(r)_(u phi), bf(n) ⟩ = 0, quad
      N = ⟨ bf(r)_(phi phi), bf(n) ⟩
      = (rho x')/sqrt((x')^2 + (rho')^2).
  $

  Вторая квадратичная форма: $((x'' rho' - x' rho'') dd u^2 + rho x' dd phi^2)
  /sqrt((x')^2 + (rho')^2)$.

  б)~Найдем гауссову кривизну поверхности вращения:
  $
    K = (L N - M^2)/(E G - F^2)
    = (rho x'(x'' rho' - x' rho''))/(rho^2 ((x')^2 + (rho')^2)^2)
    = (x'(x'' rho' - x' rho''))/(rho((x')^2 + (rho')^2)^2).
  $
  Направление выпуклости меридиана определяется знаком выражения
  $(dd^2 rho)/(dd x^2)$. Вычисляя его по формулам для производной неявной
  функции, #source(274)получаем
  $
    (dd^2 rho)/(dd x^2) = dd/(dd x) ((dd rho)/(dd x))
    = dd/(dd u) (rho'/x') (dd u)/(dd x)
    = (rho'' x' - rho' x'')/(x')^2 1/x'
    = (rho'' x' - rho' x'')/(x')^3.
  $
  Сравнивая полученное выражение с формулой для $K$, находим
  $K = -(x')^4/(rho((x')^2 + (rho')^2)^2) (dd^2 rho)/(dd x^2)$. Отсюда имеем,
  что $K > 0$, когда $(dd^2 rho)/(dd x^2) < 0$, т.~е. когда выпуклость меридиана
  направлена от оси вращения; $K < 0$, когда выпуклость направлена в сторону оси
  вращения; $K = 0$, если меридиан имеет точку перегиба или ортогонален оси
  вращения ($x' = 0$).

  в)~Пусть $rho(u) = u$,
  $
    x(u) = plus.minus (a ln (a + sqrt(a^2 - u^2))/u - sqrt(a^2 - u^2)),
    quad a > 0.
  $
  Тогда $rho' = 1$, $rho'' = 0$,
  $
    & x' = plus.minus (-a/u + a/(a + sqrt(a^2 - u^2)) (-u)/sqrt(a^2 - u^2)
        + u/sqrt(a^2 - u^2)) = \
    & = plus.minus (-a/u + (-a u + u(a + sqrt(a^2 - u^2)))
        /((a + sqrt(a^2 - u^2)) sqrt(a^2 - u^2)))
      = plus.minus (-a/u + u/(a + sqrt(a^2 - u^2))) = \
    & quad quad = plus.minus (-a/u + u/(a^2 - (a^2 - u^2))
        (a - sqrt(a^2 - u^2))) = minus.plus sqrt(a^2 - u^2)/u,
  $
  $
    & x'' = plus.minus (1/sqrt(a^2 - u^2) + sqrt(a^2 - u^2)/u^2), \
    & (x')^2 + (rho')^2 = (x')^2 + 1 = (a^2 - u^2)/u^2 + 1 = a^2/u^2, \
    & x' x'' = -(1/u + (a^2 - u^2)/u^3) = -a^2/u^3, \
    & K = (x' x'')/(u((x')^2 + 1)^2) = (-a^2 \/ u^3)/(u(a^4 \/ u^4))
      = -1/a^2.
  $

  г)~Вычислим среднюю кривизну поверхности вращения:
  $
    H & = (E N + G L - 2 F M)/(E G - F^2)
        = (rho x'((x')^2 + (rho')^2) + rho^2 (x'' rho' - x' rho''))
        /(rho^2 ((x')^2 + (rho')^2)^(3\/2)) = \
      & = (x'((x')^2 + (rho')^2) + rho(x'' rho' - x' rho''))
        /(rho((x')^2 + (rho')^2)^(3\/2)).
  $

  #source(275)д)~Найдем решение уравнения $H = 0$, когда $x = u$. Подставляя
  выражение $x$ в формулу для $H$, получаем
  $H = (1 + (rho')^2 - rho rho'')/(rho(1 + (rho')^2)^(3\/2))$. Из условия
  $H = 0$ получим дифференциальное уравнение $rho'' rho - (rho')^2 - 1 = 0$. Так
  как $rho > 0$, то $rho'' > 0$. После дифференцирования уравнения получим
  $rho''' rho + rho'' rho' - 2 rho'' rho' = 0$. Отсюда
  $rho''' rho - rho'' rho' = 0$, $rho'''/rho'' = rho'/rho$,
  $(ln rho'')' = (ln rho)'$. Таким образом, задача свелась к решению
  дифференциального уравнения $rho'' = C rho$, где $C = k^2 > 0$, $k > 0$,~—
  некоторая постоянная. Общее решение полученного дифференциального уравнения
  имеет вид
  $
    rho(u) = A ch k u + B sh k u.
  $
  Подставляя это решение в исходное уравнение и приводя подобные члены, получаем
  условие на коэффициенты
  $
    1 = rho'' rho - (rho')^2
    = k^2 ((A^2 - B^2) ch^2 k u + (B^2 - A^2) sh^2 k u),
  $
  откуда $k^2 (A^2 - B^2) = 1$. Поскольку $rho(u) > 0$ для всех $u$, то $A > 0$.
  Тогда $A$ и $B$ можно представить в виде
  $
    A = 1/k ch k u_0, quad B = -1/k sh k u_0; \
    rho(u) = 1/k (ch k u_0 ch k u - sh k u_0 sh k u) = 1/k ch(k(u - u_0)).
  $
  Таким образом, решением уравнения $H = 0$, когда $x = u$, являются функции
  $rho(u) = 1/k ch(k(u - u_0))$, где $k > 0$, $u_0$
  произвольное.] <ans:revolution-curvatures>

#answer[@pr:tangent-developable][В этой задаче через $bf(m)$ будем обозначать
  нормаль к поверхности. Пусть $bf(v)$, $bf(n)$, $bf(b)$~— репер Френе данной
  кривой. Тогда $bf(r)_s = bf(v) + k u bf(n)$, $bf(r)_u = bf(v)$. Матрица первой
  квадратичной формы
  $
    bf(I) = mat(1 + k^2 u^2, 1; 1, 1);
  $
  $
    & bf(r)_s times bf(r)_u = k u bf(n) times bf(v) = -k u bf(b), quad
      abs(bf(r)_s times bf(r)_u) = k u, quad
      bf(m) = (bf(r)_s times bf(r)_u)/abs(bf(r)_s times bf(r)_u) = -bf(b), \
    & bf(r)_(s s) = k bf(n) + k_s u bf(n) + k u(-k bf(v) + kappa.alt bf(b))
      = -k^2 u bf(v) + (k + k_s u) bf(n) + u k kappa.alt bf(b), \
    & bf(r)_(s u) = k bf(n), quad bf(r)_(u u) = bf(0),
  $

  $L = ⟨ bf(r)_(s s), bf(m) ⟩ = -k u kappa.alt$,
  $M = ⟨ bf(r)_(s u), bf(m) ⟩ = 0$, $N = ⟨ bf(r)_(u u), bf(m) ⟩ = 0$, где
  $bf(m)$~— нормаль к поверхности.

  #source(276)Отсюда
  $
    K = (L N - M^2)/(E G - F^2) = 0, \
    H = (E N + G L - 2 F M)/(E G - F^2) = (-k u kappa.alt)/(k^2 u^2 + 1 - 1)
    = -kappa.alt/(k u).
  $] <ans:tangent-developable>

#answer[@pr:graph-curvatures][Поверхность, определяемая уравнением
  $z = f(x, y)$, может быть задана параметрически в виде
  $
    bf(r)(x, y) = (x, y, f(x, y)), quad bf(r)_x = (1, 0, f_x), quad
    bf(r)_y = (0, 1, f_y).
  $
  Матрица первой квадратичной формы имеет вид
  $
    bf(I) = mat(1 + f_x^2, f_x f_y; f_x f_y, 1 + f_y^2);
  $
  $
    & bf(r)_x times bf(r)_y = (-f_x, -f_y, 1), quad
      abs(bf(r)_x times bf(r)_y) = sqrt(1 + f_x^2 + f_y^2), \
    & bf(n) = (bf(r)_x times bf(r)_y)/abs(bf(r)_x times bf(r)_y)
      = 1/sqrt(1 + f_x^2 + f_y^2) (-f_x, -f_y, 1), \
    & bf(r)_(x x) = (0, 0, f_(x x)), quad bf(r)_(x y) = (0, 0, f_(x y)), quad
      bf(r)_(y y) = (0, 0, f_(y y)), \
    & L = ⟨ bf(r)_(x x), bf(n) ⟩
      = f_(x x)/sqrt(1 + f_x^2 + f_y^2), \
    & M = ⟨ bf(r)_(x y), bf(n) ⟩
      = f_(x y)/sqrt(1 + f_x^2 + f_y^2), \
    & N = ⟨ bf(r)_(y y), bf(n) ⟩
      = f_(y y)/sqrt(1 + f_x^2 + f_y^2).
  $

  Матрица второй квадратичной формы имеет вид
  $
    bf("II") = 1/sqrt(1 + f_x^2 + f_y^2)
    mat(f_(x x), f_(x y); f_(x y), f_(y y));
  $
  $
    K = (det bf("II"))/(det bf(I)) = (L N - M^2)/(E G - F^2)
    = (f_(x x) f_(y y) - f_(x y)^2)/(1 + f_x^2 + f_y^2)^2,
  $
  $
    H & = tr(bf("II") dot bf(I)^(-1)) = (E N + G L - 2 F M)/(E G - F^2) = \
      & = ((1 + f_x^2) f_(y y) + (1 + f_y^2) f_(x x) - 2 f_x f_y f_(x y))
        /(1 + f_x^2 + f_y^2)^(3\/2).
  $] <ans:graph-curvatures>

#source(277)#answer[@pr:implicit-curvatures][Пусть $F_z != 0$. Тогда по теореме
  о неявной функции в некоторой окрестности поверхность можно задать уравнением
  $z = f(x, y)$, причем $z_x = f_x = -F_x/F_z$, $z_y = f_y = -F_y/F_z$. Найдем
  вторые производные функции $f$:
  $
    f_(x x) & = -partial/(partial x) (F_x/F_z)
              = -(F_(x x) + F_(x z) z_x)/F_z
              + (F_x (F_(x z) + F_(z z) z_x))/F_z^2 = \
            & = -(F_(x x) - F_(x z)(F_x \/ F_z))/F_z
              + (F_x (F_(x z) - F_(z z)(F_x \/ F_z)))/F_z^2 = \
            & = -(F_(x x) F_z^2 - 2 F_(x z) F_x F_z + F_(z z) F_x^2)/F_z^3,
  $
  $
    f_(x y) = -(F_(x y) F_z^2 - F_(x z) F_y F_z - F_(y z) F_x F_z
    + F_(z z) F_x F_y)/F_z^3, \
    f_(y y) = -(F_(y y) F_z^2 - 2 F_(y z) F_y F_z + F_(z z) F_y^2)/F_z^3.
  $
  Воспользуемся результатами задачи~@pr:graph-curvatures для нахождения
  гауссовой и средней кривизны:
  $
    K = (f_(x x) f_(y y) - f_(x y)^2)/(1 + f_x^2 + f_y^2)^2, quad
    H = ((1 + f_x^2) f_(y y) + (1 + f_y^2) f_(x x) - 2 f_x f_y f_(x y))
    /(1 + f_x^2 + f_y^2)^(3\/2),
  $
  $
    1 + f_x^2 + f_y^2 = (F_x^2 + F_y^2 + F_z^2)/F_z^2,
  $
  $
    & f_(x x) f_(y y) - f_(x y)^2 = \
    & = 1/F_z^6 \((F_(x x) F_z^2 - 2 F_(x z) F_x F_z + F_(z z) F_x^2)
      (F_(y y) F_z^2 - 2 F_(y z) F_y F_z + F_(z z) F_y^2) - nil \
    & quad quad nil - (F_(x y) F_z^2 - F_(x z) F_y F_z - F_(y z) F_x F_z
        + F_(z z) F_x F_y)^2\) = \
    & = 1/F_z^6 \(\(F_(x x) F_(y y) F_z^4 + 4 F_(x z) F_(y z) F_x F_y F_z^2
      + F_(z z)^2 F_x^2 F_y^2 - 2 F_(x x) F_(y z) F_y F_z^3 - nil \
    & quad nil - 2 F_(x z) F_(y y) F_x F_z^3 + F_(x x) F_(z z) F_y^2 F_z^2
      + F_(y y) F_(z z) F_x^2 F_z^2 - 2 F_(x z) F_(z z) F_x F_y^2 F_z - nil \
    & quad nil - 2 F_(y z) F_(z z) F_x^2 F_y F_z\) - \(F_(x y)^2 F_z^4
      + F_(x z)^2 F_y^2 F_z^2 + F_(y z)^2 F_x^2 F_z^2
      + F_(z z)^2 F_x^2 F_y^2 - nil \
    & quad nil - 2 F_(x y) F_(x z) F_y F_z^3 - 2 F_(x y) F_(y z) F_x F_z^3
      + 2 F_(x y) F_(z z) F_x F_y F_z^2 - nil \
    & quad nil - 2 F_(x z) F_(z z) F_x F_y^2 F_z
      - 2 F_(y z) F_(z z) F_x^2 F_y F_z
      + 2 F_(x z) F_(y z) F_x F_y F_z^2\)\) = \
    & = 1/F_z^4 \(F_(x x) F_(y y) F_z^2 + F_(x x) F_(z z) F_y^2
      + F_(y y) F_(z z) F_x^2 - F_(x y)^2 F_z^2 - F_(x z)^2 F_y^2
      - F_(y z)^2 F_x^2 + nil \
    & quad #source(278)nil + 2 F_(x z) F_(y z) F_x F_y
      + 2 F_(x y) F_(x z) F_y F_z + 2 F_(x y) F_(y z) F_x F_z - nil \
    & quad nil - 2 F_(x x) F_(y z) F_y F_z - 2 F_(x z) F_(y y) F_x F_z
      - 2 F_(x y) F_(z z) F_x F_y\) = \
    & quad quad = -1/F_z^4 mat(
        delim: "|",
        F_(x x), F_(x y), F_(x z), F_x;
        F_(x y), F_(y y), F_(y z), F_y;
        F_(x z), F_(y z), F_(z z), F_z;
        F_x, F_y, F_z, 0
      ).
  $
  Отсюда
  $
    K = -mat(
      delim: "|",
      F_(x x), F_(x y), F_(x z), F_x;
      F_(x y), F_(y y), F_(y z), F_y;
      F_(x z), F_(y z), F_(z z), F_z;
      F_x, F_y, F_z, 0
    )/(F_x^2 + F_y^2 + F_z^2)^2.
  $
  Пусть $F_z > 0$:
  $
    & (1 + f_x^2) f_(y y) + (1 + f_y^2) f_(x x) - 2 f_x f_y f_(x y) = \
    & = -1/F_z^5 \((F_x^2 + F_z^2)
      (F_(y y) F_z^2 - 2 F_(y z) F_y F_z + F_(z z) F_y^2) + nil \
    & quad nil + (F_y^2 + F_z^2)
      (F_(x x) F_z^2 - 2 F_(x z) F_x F_z + F_(z z) F_x^2) - nil \
    & quad nil - 2 F_x F_y (F_(x y) F_z^2 - F_(x z) F_y F_z
        - F_(y z) F_x F_z + F_(z z) F_x F_y)\) = \
    & = -1/F_z^5 \(F_(y y) F_x^2 F_z^2 - 2 F_(y z) F_x^2 F_y F_z
      + F_(z z) F_x^2 F_y^2 + nil \
    & quad nil + F_(x x) F_y^2 F_z^2 - 2 F_(x z) F_x F_y^2 F_z
      + F_(z z) F_x^2 F_y^2 + nil \
    & quad nil + (F_(x x) + F_(y y)) F_z^4
      - 2 (F_(x z) F_x + F_(y z) F_y) F_z^3
      + F_(z z)(F_x^2 + F_y^2) F_z^2 - nil \
    & quad nil - 2 (F_(x y) F_x F_y F_z^2 - F_(x z) F_x F_y^2 F_z
        - F_(y z) F_x^2 F_y F_z + F_(z z) F_x^2 F_y^2)\) = \
    & = -1/F_z^3 \((F_(y y) + F_(z z)) F_x^2 + (F_(x x) + F_(z z)) F_y^2
      + (F_(x x) + F_(y y)) F_z^2 - nil \
    & quad nil - 2 F_(x y) F_x F_y - 2 F_(x z) F_x F_z
      - 2 F_(y z) F_y F_z\) = \
    & = -1/F_z^3 \((F_(x x) + F_(y y) + F_(z z))(F_x^2 + F_y^2 + F_z^2)
      - \(F_(x x) F_x^2 + F_(y y) F_y^2 + nil \
    & quad quad nil + F_(z z) F_z^2 + 2 F_(x y) F_x F_y
      + 2 F_(x z) F_x F_z + 2 F_(y z) F_y F_z\)\),
  $
  $
    & H = -(F_(x x) + F_(y y) + F_(z z))/sqrt(F_x^2 + F_y^2 + F_z^2) + nil \
    & quad nil + (F_(x x) F_x^2 + F_(y y) F_y^2 + F_(z z) F_z^2
      + 2 F_(x y) F_x F_y + 2 F_(x z) F_x F_z + 2 F_(y z) F_y F_z)
      /(F_x^2 + F_y^2 + F_z^2)^(3\/2).
  $
  #source(279)Среднюю кривизну можно также записать в виде
  $
    H = (bf(H)(grad F, grad F))/abs(grad F)^3 - (tr bf(H))/abs(grad F),
  $
  где $grad F = (F_x, F_y, F_z)$~— градиент функции $F$, буквой $bf(H)$
  обозначена матрица вторых производных (гессиан), а также соответствующая ей
  билинейная форма. Если $F_z < 0$, то выражение для $H$ просто меняет
  знак.] <ans:implicit-curvatures>

#answer[@pr:catenoid-second-form][Имеем:
  $
    & bf(r)_u = ((u cos v)/sqrt(u^2 + a^2), (u sin v)/sqrt(u^2 + a^2),
        a/sqrt(u^2 + a^2)), \
    & bf(r)_v = (-sqrt(u^2 + a^2) sin v, sqrt(u^2 + a^2) cos v, 0), \
    & bf(r)_u times bf(r)_v = (-a cos v, -a sin v, u), \
    & abs(bf(r)_u times bf(r)_v) = sqrt(u^2 + a^2), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = ((-a cos v, -a sin v, u))/sqrt(u^2 + a^2), \
    & bf(r)_(u u) = ((a^2 cos v)/(u^2 + a^2)^(3\/2),
        (a^2 sin v)/(u^2 + a^2)^(3\/2), -(a u)/(u^2 + a^2)^(3\/2)), \
    & bf(r)_(u v) = (-(u sin v)/sqrt(u^2 + a^2), (u cos v)/sqrt(u^2 + a^2),
        0), \
    & bf(r)_(v v) = (- cos v sqrt(u^2 + a^2), - sin v sqrt(u^2 + a^2), 0),
  $
  $
    & L = ⟨ bf(r)_(u u), bf(n) ⟩
      = (-a cos v a^2 cos v + (-a sin v) a^2 sin v + u(-a u))/(u^2 + a^2)^2
      = -a/(u^2 + a^2), \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩
      = (-a cos v(-u sin v) + (-a sin v) u cos v)/(u^2 + a^2) = 0, \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩
      = -a cos v(- cos v) + (-a sin v)(- sin v) = a.
  $
  Ответ: $-a/(u^2 + a^2) dd u^2 + a dd v^2$.] <ans:catenoid-second-form>

#answer[@pr:principal-radii-helicoid][Перейдем к цилиндрическим координатам
  $x = u cos v$, $y = u sin v$, $z = z$. Тогда уравнение поверхности можно
  записать в следующем параметрическом виде: $x = u cos v$, $y = u sin v$,
  $z = a arctg y/x = a v$. Таким образом, поверхность представляет собой прямой
  геликоид. Воспользовавшись результатами задачи~@pr:second-form-examples,
  получаем
  $
    bf(r) = (u cos v, u sin v, a v), quad bf(r)_u = (cos v, sin v, 0), quad
    bf(r)_v = (-u sin v, u cos v, a), \
    E = 1, quad F = 0, quad G = a^2 + u^2, quad L = 0, quad
    M = -a/sqrt(u^2 + a^2), quad N = 0.
  $
  #source(280)Тогда
  $
    K = (L N - M^2)/(E G - F^2) = -a^2/(u^2 + a^2)^2, quad
    H = (E N + G L - 2 F M)/(E G - F^2) = 0.
  $
  Главные кривизны $lambda_(1, 2)$ являются решениями уравнения
  $lambda^2 - H lambda + K = 0$. Так как $H = 0$, то
  $
    lambda_(1, 2) = plus.minus sqrt(-K) = plus.minus a/(u^2 + a^2), \
    R_(1, 2) = 1/lambda_(1, 2) = plus.minus (u^2 + a^2)/a
    = plus.minus (x^2 + y^2 + a^2)/a.
  $
  Ответ: $R_1 = (x^2 + y^2 + a^2)/a$,
  $R_2 = -(x^2 + y^2 + a^2)/a$.] <ans:principal-radii-helicoid>

#answer[@pr:principal-radii-tangents][Имеем:
  $
    & bf(r)(u, v) = (cos v - u sin v, sin v + u cos v, u + v), \
    & bf(r)_u = (- sin v, cos v, 1), quad
      bf(r)_v = (-u cos v - sin v, -u sin v + cos v, 1), \
    & E = ⟨ bf(r)_u, bf(r)_u ⟩ = 2, quad
      F = ⟨ bf(r)_u, bf(r)_v ⟩ = 2, quad
      G = ⟨ bf(r)_v, bf(r)_v ⟩ = 2 + u^2, \
    & bf(r)_u times bf(r)_v = (u sin v, -u cos v, u), quad
      abs(bf(r)_u times bf(r)_v) = u sqrt(2), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = 1/sqrt(2) (sin v, - cos v, 1), \
    & bf(r)_(u u) = (0, 0, 0), quad bf(r)_(u v) = (- cos v, - sin v, 0), \
    & bf(r)_(v v) = (u sin v - cos v, -u cos v - sin v, 0), \
    & L = ⟨ bf(r)_(u u), bf(n) ⟩ = 0, quad
      M = ⟨ bf(r)_(u v), bf(n) ⟩ = 0, quad
      N = ⟨ bf(r)_(v v), bf(n) ⟩ = 1/sqrt(2) u, \
    & K = (L N - M^2)/(E G - F^2) = 0, \
    & H = (E N + G L - 2 F M)/(E G - F^2) = (u sqrt(2))/(2(2 + u^2) - 4)
      = 1/(sqrt(2) u).
  $
  Главные кривизны $lambda_(1, 2)$ являются решениями уравнения
  $lambda^2 - H lambda + K = 0$. Тогда
  $
    lambda^2 - 1/(sqrt(2) u) lambda = 0, quad 1/R_1 = lambda_1 = 0, quad
    1/R_2 = lambda_2 = 1/(sqrt(2) u).
  $
  Ответ: $1/R_1 = 0$, $1/R_2 = 1/(sqrt(2) u)$.] <ans:principal-radii-tangents>

#answer[@pr:screw-curvatures][Имеем:
  $
    & bf(r) = (u cos v, u sin v, u + v), quad bf(r)_u = (cos v, sin v, 1), \
    & bf(r)_v = (-u sin v, u cos v, 1), \
    & E = ⟨ bf(r)_u, bf(r)_u ⟩ = 2, quad
      F = ⟨ bf(r)_u, bf(r)_v ⟩ = 1, quad
      G = ⟨ bf(r)_v, bf(r)_v ⟩ = 1 + u^2, \
    & bf(r)_u times bf(r)_v = (sin v - u cos v, - cos v - u sin v, u), \
    & #source(281)abs(bf(r)_u times bf(r)_v) = sqrt(1 + 2 u^2), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = 1/sqrt(1 + 2 u^2) (sin v - u cos v, - cos v - u sin v, u), \
    & bf(r)_(u u) = (0, 0, 0), quad bf(r)_(u v) = (- sin v, cos v, 0), quad
      bf(r)_(v v) = (-u cos v, -u sin v, 0), \
    & L = ⟨ bf(r)_(u u), bf(n) ⟩ = 0, quad
      M = ⟨ bf(r)_(u v), bf(n) ⟩ = -1/sqrt(1 + 2 u^2), \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩ = u^2/sqrt(1 + 2 u^2), quad
      K = (L N - M^2)/(E G - F^2) = -1/(1 + 2 u^2)^2, \
    & H = (E N + G L - 2 F M)/(E G - F^2) = (2 u^2 + 2)/(1 + 2 u^2)^(3\/2)
      = (2(1 + u^2))/(1 + 2 u^2)^(3\/2).
  $
  Ответ: $K = -1/(1 + 2 u^2)^2$,
  $H = (2(1 + u^2))/(1 + 2 u^2)^(3\/2)$.] <ans:screw-curvatures>

#answer[@pr:enneper-curvatures][Имеем:
  $
    & bf(r) = (3 u + 3 u v^2 - u^3, v^3 - 3 v - 3 u^2 v, 3(u^2 - v^2)), \
    & bf(r)_u = (3 + 3 v^2 - 3 u^2, -6 u v, 6 u), quad
      bf(r)_v = (6 u v, 3 v^2 - 3 u^2 - 3, -6 v), \
    & E = ⟨ bf(r)_u, bf(r)_u ⟩
      = 9((1 + v^2 - u^2)^2 + 4 u^2 v^2 + 4 u^2) = 9(u^2 + v^2 + 1)^2, \
    & F = ⟨ bf(r)_u, bf(r)_v ⟩
      = 9((1 - u^2 + v^2) 2 u v + (-2 u v)(v^2 - u^2 - 1) - 4 u v) = 0, \
    & G = ⟨ bf(r)_v, bf(r)_v ⟩
      = 9(4 u^2 v^2 + (u^2 - v^2 + 1)^2 + 4 v^2) = 9(u^2 + v^2 + 1)^2, \
    & bf(r)_u times bf(r)_v = 9(2 u(u^2 + v^2 + 1), 2 v(u^2 + v^2 + 1),
        (u^2 + v^2)^2 - 1), \
    & abs(bf(r)_u times bf(r)_v) = 9(u^2 + v^2 + 1)^2, \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = 1/(u^2 + v^2 + 1) (2 u, 2 v, u^2 + v^2 - 1), \
    & bf(r)_(u u) = (-6 u, -6 v, 6), quad bf(r)_(u v) = (6 v, -6 u, 0), quad
      bf(r)_(v v) = (6 u, 6 v, -6), \
    & L = ⟨ bf(r)_(u u), bf(n) ⟩
      = 6 (2 u(-u) + 2 v(-v) + (u^2 + v^2 - 1) 1)/(u^2 + v^2 + 1) = -6, \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩
      = 6 (2 u v + 2 v(-u))/(u^2 + v^2 + 1) = 0, \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩
      = 6 (2 u u + 2 v v + (u^2 + v^2 - 1)(-1))/(u^2 + v^2 + 1) = 6, \
    & K = (L N - M^2)/(E G - F^2) = -36/(81(u^2 + v^2 + 1)^4)
      = -4/(9(u^2 + v^2 + 1)^4), \
    & H = (E N + G L - 2 F M)/(E G - F^2)
      = (9(u^2 + v^2 + 1)^2 (-6) + 9(u^2 + v^2 + 1)^2 6)
      /(81(u^2 + v^2 + 1)^4) = 0.
  $
  Ответ: $K = -4/(9(u^2 + v^2 + 1)^4)$, $H = 0$.] <ans:enneper-curvatures>

#answer[@pr:third-form][$H bf("II") - K bf(I)$. См. решение
  задачи~@pr:parallel-surface-forms.] <ans:third-form>

#source(282)#answer[@pr:ruled-curvature-infinity][Воспользоваться явной формулой
  для гауссовой кривизны поверхности в координатах $(u, s)$, где $u$~—
  координата вдоль прямолинейной образующей, а $s$~— натуральный параметр на
  кривой, по которой скользит прямая.] <ans:ruled-curvature-infinity>

#answer[@pr:helicoid-minimal][Параметрическое уравнение геликоида имеет вид
  $x = u cos v$, $y = u sin v$, $z = a v$. Тогда
  $
    & bf(r)(u, v) = (u cos v, u sin v, a v), \
    & bf(r)_u = (cos v, sin v, 0), quad bf(r)_v = (-u sin v, u cos v, a), \
    & E = 1, quad F = 0, quad G = a^2 + u^2, \
    & bf(r)_u times bf(r)_v = (a sin v, -a cos v, u), quad
      abs(bf(r)_u times bf(r)_v) = sqrt(u^2 + a^2), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = ((a sin v, -a cos v, u))/sqrt(u^2 + a^2), \
    & bf(r)_(u u) = (0, 0, 0), quad bf(r)_(u v) = (- sin v, cos v, 0), quad
      bf(r)_(v v) = (-u cos v, -u sin v, 0), \
    & L = ⟨ bf(r)_(u u), bf(n) ⟩ = 0, \
    & M = ⟨ bf(r)_(u v), bf(n) ⟩
      = (a sin v(- sin v) + (-a cos v) cos v)/sqrt(u^2 + a^2)
      = -a/sqrt(u^2 + a^2), \
    & N = ⟨ bf(r)_(v v), bf(n) ⟩
      = (a sin v(-u cos v) + (-a cos v)(-u sin v))/sqrt(u^2 + a^2) = 0.
  $
  Отсюда получаем
  $H = (E N + G L - 2 F M)/(E G - F^2) = 0$.] <ans:helicoid-minimal>

#answer[@pr:parallel-surface-forms][Имеем:
  $
    & bi(rho)_u = bf(r)_u + a bf(n)_u, quad bi(rho)_v = bf(r)_v + a bf(n)_v, \
    & E^* = ⟨ bi(rho)_u, bi(rho)_u ⟩
      = ⟨ bf(r)_u, bf(r)_u ⟩
      + 2 a ⟨ bf(r)_u, bf(n)_u ⟩
      + a^2 ⟨ bf(n)_u, bf(n)_u ⟩ = \
    & quad quad = E - 2 a L + a^2 ⟨ bf(n)_u, bf(n)_u ⟩.
  $
  Аналогично,
  $
    F^* = ⟨ bi(rho)_u, bi(rho)_v ⟩
    = F - 2 a M + a^2 ⟨ bf(n)_u, bf(n)_v ⟩, \
    G^* = ⟨ bi(rho)_v, bi(rho)_v ⟩
    = G - 2 a N + a^2 ⟨ bf(n)_v, bf(n)_v ⟩.
  $

  Для дальнейших вычислений нам понадобится явное выражение для $bf(n)_u$ и
  $bf(n)_v$. Найдем его. Так как $abs(bf(n)) equiv 1$, то $bf(n)_u perp bf(n)$,
  $bf(n)_v perp bf(n)$. Тогда
  $
    bf(n)_u = b bf(r)_u + c bf(r)_v, quad bf(n)_v = d bf(r)_u + e bf(r)_v, \
    -L = -⟨ bf(n), bf(r)_(u u) ⟩
    = ⟨ bf(n)_u, bf(r)_u ⟩
    = b ⟨ bf(r)_u, bf(r)_u ⟩
    + c ⟨ bf(r)_v, bf(r)_u ⟩ = b E + c F, \
    -M = -⟨ bf(n), bf(r)_(u v) ⟩
    = ⟨ bf(n)_u, bf(r)_v ⟩
    = b ⟨ bf(r)_u, bf(r)_v ⟩
    + c ⟨ bf(r)_v, bf(r)_v ⟩ = b F + c G, \
    mat(-L; -M) = bf(I) mat(b; c),
  $
  #source(283)где $bf(I) = mat(E, F; F, G)$~— матрица первой квадратичной формы;
  $
    mat(b; c) = -bf(I)^(-1) mat(L; M),
  $
  где $bf(I)^(-1) = 1/(E G - F^2) mat(G, -F; -F, E)$.

  Аналогично,
  $
    mat(d; e) = -bf(I)^(-1) mat(M; N).
  $
  Тогда
  $
    & ⟨ bf(n)_u, bf(n)_u ⟩ = (b, c) bf(I) mat(b; c)
      = (L, M) bf(I)^(-1) bf(I) bf(I)^(-1) mat(L; M) = \
    & quad quad = (L, M) bf(I)^(-1) mat(L; M)
      = (E M^2 - 2 F L M + G L^2)/(E G - F^2),
  $
  $
    ⟨ bf(n)_u, bf(n)_v ⟩ = (L, M) bf(I)^(-1) mat(M; N)
    = (E M N - F L N - F M^2 + G L M)/(E G - F^2), \
    ⟨ bf(n)_v, bf(n)_v ⟩ = (M, N) bf(I)^(-1) mat(M; N)
    = (E N^2 - 2 F M N + G M^2)/(E G - F^2).
  $
  С другой стороны,
  $
    & ⟨ bf(n)_u, bf(n)_u ⟩
      = (E M^2 - 2 F L M + G L^2)/(E G - F^2) = \
    & quad = (G L^2 + E L N - 2 F L M + E M^2 - E L N)/(E G - F^2) = \
    & quad quad = (L(G L + E N - 2 F M) - E(L N - M^2))/(E G - F^2)
      = L H - E K, \
    & ⟨ bf(n)_u, bf(n)_v ⟩
      = (E M N - F L N - F M^2 + G L M)/(E G - F^2) = \
    & quad quad = (M(G L + E N - 2 F M) - F(L N - M^2))/(E G - F^2)
      = M H - F K, \
    & ⟨ bf(n)_v, bf(n)_v ⟩
      = (E N^2 - 2 F M N + G M^2)/(E G - F^2) = \
    & quad quad = (N(G L + E N - 2 F M) - G(L N - M^2))/(E G - F^2)
      = N H - G K,
  $
  что соответствует задаче~@pr:third-form.

  #source(284)Следовательно,
  $
    & E^* = ⟨ bi(rho)_u, bi(rho)_u ⟩
      = E - 2 a L + a^2 (L H - E K) = \
    & quad quad = (1 - a^2 K) E + a(a H - 2) L, \
    & F^* = ⟨ bi(rho)_u, bi(rho)_v ⟩
      = F - 2 a M + a^2 (M H - F K) = \
    & quad quad = (1 - a^2 K) F + a(a H - 2) M, \
    & G^* = ⟨ bi(rho)_v, bi(rho)_v ⟩
      = G - 2 a N + a^2 (N H - G K) = \
    & quad quad = (1 - a^2 K) G + a(a H - 2) N.
  $
  Так как векторы $bf(r)_u$, $bf(r)_v$, $bf(n)_u$, $bf(n)_v$ ортогональны
  вектору $bf(n)$, то $bi(rho)_u$, $bi(rho)_v$ ортогональны $bf(n)$ и
  $bf(n)^* = bf(n)$.
  $
    & L^* = ⟨ bi(rho)_(u u), bf(n) ⟩
      = ⟨ bf(r)_(u u), bf(n) ⟩
      + a ⟨ bf(n)_(u u), bf(n) ⟩
      = L - a ⟨ bf(n)_u, bf(n)_u ⟩ = \
    & quad quad = L - a(L H - E K) = a K E + (1 - a H) L, \
    & M^* = ⟨ bi(rho)_(u v), bf(n) ⟩
      = ⟨ bf(r)_(u v), bf(n) ⟩
      - a ⟨ bf(n)_u, bf(n)_v ⟩ = \
    & quad quad = M - a(M H - F K) = a K F + (1 - a H) M, \
    & N^* = ⟨ bi(rho)_(v v), bf(n) ⟩
      = ⟨ bf(r)_(v v), bf(n) ⟩
      - a ⟨ bf(n)_v, bf(n)_v ⟩ = \
    & quad quad = N - a(N H - G K) = a K G + (1 - a H) N.
  $
  Ответ: $E^* = (1 - a^2 K) E + a(a H - 2) L$,
  $F^* = (1 - a^2 K) F + a(a H - 2) M$, $G^* = (1 - a^2 K) G + a(a H - 2) N$,
  $L^* = a K E + (1 - a H) L$, $M^* = a K F + (1 - a H) M$,
  $N^* = a K G + (1 - a H) N$.] <ans:parallel-surface-forms>

#answer[@pr:parallel-gauss-curvature][Как известно,
  $K^* = (L^* N^* - M^(*2))/(E^* G^* - F^(*2))$. Подставляя в эту формулу явные
  выражения для $E^*$, $F^*$, $G^*$, $L^*$, $M^*$, $N^*$ из
  задачи~@pr:parallel-surface-forms и производя элементарные вычисления,
  получаем ответ: $K^* = K/(1 - a H + a^2 K)$.] <ans:parallel-gauss-curvature>

#answer[@pr:parallel-mean-curvature][Как известно,
  $H^* = (E^* N^* + G^* L^* - 2 F^* M^*)/(E^* G^* - F^(*2))$. Подставляя в эту
  формулу явные выражения для $E^*$, $F^*$, $G^*$, $L^*$, $M^*$, $N^*$ из
  задачи~@pr:parallel-surface-forms и производя элементарные вычисления,
  получаем ответ:
  $
    H^* = (H - 2 a K)/(1 - a H + a^2 K).
  $] <ans:parallel-mean-curvature>

#answer[@pr:parallel-curvature-relation][а)~Пусть данные параллельные
  поверхности $S$ и $S^*$ задаются уравнениями: $bf(r) = bf(r)(u, v)$,
  $bf(r)^* = bf(r)(u, v) + a bf(n)(u, v)$. Тогда согласно #source(
    285,
  )задачам~@pr:parallel-gauss-curvature и~@pr:parallel-mean-curvature имеем
  $K^* = K/(1 - a H + a^2 K)$, $H^* = (H - 2 a K)/(1 - a H + a^2 K)$. Отсюда
  получаем
  $
    & (H^(*2) - 4 K^*)/K^(*2)
      = ((H - 2 a K)^2 - 4 K(1 - a H + a^2 K))/K^2 = \
    & quad = (H^2 - 4 a K H + 4 a^2 K^2 - 4(K - a K H + a^2 K^2))/K^2
      = (H^2 - 4 K)/K^2.
  $

  б)~Минимальная поверхность задается уравнением $H^* = 0$. Согласно
  задаче~@pr:parallel-mean-curvature имеем
  $H^* = (H - 2 a K)/(1 - a H + a^2 K)$. Отсюда видно, что уравнение $H^* = 0$
  равносильно выполнению равенства $2 a = H\/K$. Так как отношение кривизн
  постоянно, то поверхность $S^*$, задаваемая уравнением
  $
    bi(rho)(u, v) = bf(r)(u, v) + H/(2 K) bf(n)(u, v),
  $
  будет минимальной поверхностью.

  в)~Согласно задаче~@pr:parallel-gauss-curvature имеем
  $
    K^* = K/(1 - a H + a^2 K) = K/(1 - H\/H + K\/H^2) = K/(K\/H^2) = H^2
    = "const".
  $

  г)~Согласно задаче~@pr:parallel-mean-curvature имеем
  $
    H^* = (H - 2 a K)/(1 - a H + a^2 K)
    = (H - 2 sqrt(K))/(1 - H\/sqrt(K) + K\/(sqrt(K))^2) = -sqrt(K)
    = "const".
  $
  Ответ: $H^* = -sqrt(K)$.] <ans:parallel-curvature-relation>

#answer[@pr:parallel-umbilics][#run-in[Указание]Согласно
  задаче~@pr:parallel-curvature-relation, для параллельных поверхностей
  выполняется следующее соотношение:
  $(H^2 - 4 K)/K^2 = (H^(*2) - 4 K^*)/K^(*2)$. Заметим, что точка является
  омбилической тогда и только тогда, когда в этой точке $H^2 - 4 K = 0$. Отсюда
  очевидным образом вытекает решение.] <ans:parallel-umbilics>

#answer[@pr:constant-mean-sphere][Воспользуемся
  задачей~@pr:parallel-curvature-relation. Она известна как теорема Бонне.
  Запишем для простоты метрику заданной поверхности в изотермических
  координатах. Отложим по нормалям к поверхности отрезки длины $a = 1/H$. Тогда
  для параллельной поверхности имеем неравенство
  $
    E G - F^2 = (K^2 Lambda^4)/H^4 > 0, quad
    E + G = (1 - (2 K)/H^2) Lambda^2 > 0,
  $
  #source(286)где $Lambda$~— конформный множитель метрики. Получается регулярная
  поверхность с постоянной гауссовой кривизной. Известно, что такая поверхность
  изометрична стандартной сфере. Отметим, что если бы поверхность была
  незамкнутой, то она могла бы быть изометричной части сферы, но не совмещаться
  с ней движением объемлющего пространства. Дело в том, что, например, часть
  сферы допускает нетривиальные изгибания.] <ans:constant-mean-sphere>

#answer[@pr:mean-gauss-inequality][Напомним, что если $lambda_1$ и $lambda_2$~—
  главные кривизны поверхности и $H = lambda_1 + lambda_2$,
  $K = lambda_1 lambda_2$, то $lambda_i$ являются корнями уравнения
  $lambda^2 - H lambda + K = 0$. Так как $lambda_i$~— вещественные числа, то
  дискриминант уравнения неотрицателен: $D = H^2 - 4 K >= 0$. Равенство
  $H^2 = 4 K$ (т.~е. $D = 0$) равносильно равенству $lambda_1 = lambda_2$. Таким
  образом, квадрат средней кривизны равняется учетверенной гауссовой кривизне в
  омбилических точках, т.~е. в точках, где $lambda_1 = lambda_2$ (см.
  рис.~@fig:ellipsoid-umbilics).]
<ans:mean-gauss-inequality>

#figures[
  #fig(ellipsoid-umbilics(), caption: [Омбилические точки на
    эллипсоиде]) <fig:ellipsoid-umbilics>
  #fig(intersecting-surfaces()) <fig:intersecting-surfaces>
]

#answer[@pr:mean-second-form-trace][Согласно известной формуле
  $H = tr bf("II") dot bf(I)^(-1)$, где $bf(I)$~— первая квадратичная форма, а
  след берется от произведения соответствующих матриц. Тогда средняя кривизна
  равняется следу оператора $bf(A)$, канонически сопряженного форме $bf("II")$
  относительно метрики, задаваемой формой $bf(I)$. Оператор $bf(A)$ и форма
  $bf("II")$ связаны соотношением
  $bf("II")(bf(e)_1, bf(e)_2) = ⟨ bf(A) bf(e)_1, bf(e)_2 ⟩$, где скалярное
  произведение $⟨ dot, dot ⟩$ задается симметрической матрицей $bf(I)$. След
  оператора в произвольном ортонормированном базисе $bf(e)_1$, $bf(e)_2$
  вычисляется по формуле $tr bf(A) = ⟨ bf(A) bf(e)_1, bf(e)_1 ⟩
  + ⟨ bf(A) bf(e)_2, bf(e)_2 ⟩$. Тогда
  $
    H = (⟨ bf(A) bf(e)_1, bf(e)_1 ⟩
      + ⟨ bf(A) bf(e)_2, bf(e)_2 ⟩)
    = bf("II")(bf(e)_1, bf(e)_1) + bf("II")(bf(e)_2, bf(e)_2),
  $
  что и требовалось доказать.] <ans:mean-second-form-trace>

#source(287)#answer[@pr:intersection-normal-curvatures][Пусть $bf(v)(s)$~—
  вектор касательной к кривой $gamma$, а $bf(n)(s)$~— единичный вектор нормали к
  кривой $gamma$ (см. рис.~@fig:intersecting-surfaces). Тогда
  $(dd bf(v))/(dd s) = k bf(n)$, $lambda_i = k ⟨ bf(n), bf(n)_i ⟩$, где
  $bf(n)_i$~— нормаль к поверхности $M_i$, и $bf(v) perp bf(n)$. Так как
  $bf(v)$~— вектор, касательный к поверхностям $M_1$ и $M_2$, то
  $bf(v) perp bf(n)_1$, $bf(v) perp bf(n)_2$. Следовательно, $bf(n)_1$,
  $bf(n)_2$, $bf(n)$ лежат в одной плоскости.
  #enum[$theta = 0$. Тогда $bf(n)_1 = bf(n)_2$, $lambda_1 = lambda_2$ и
    $
      lambda_1^2 + lambda_2^2 - 2 lambda_1 lambda_2 cos theta
      = (lambda_1 - lambda_2)^2 = 0 = k^2 sin^2 theta;
    $
  ][$theta = pi$. Тогда $bf(n)_1 = -bf(n)_2$, $lambda_1 = -lambda_2$ и приходим
    к тождеству $0 = 0$;
  ][$0 < theta < pi$. Тогда $bf(n)_1$ и $bf(n)_2$ образуют базис пространства,
    ортогонального $bf(v)$, и $bf(n) = a bf(n)_1 + b bf(n)_2$. Следовательно,
    $
      lambda_1 = k a ⟨ bf(n)_1, bf(n)_1 ⟩
      + k b ⟨ bf(n)_2, bf(n)_1 ⟩ = k a + k b cos theta, \
      lambda_2 = k a ⟨ bf(n)_1, bf(n)_2 ⟩
      + k b ⟨ bf(n)_2, bf(n)_2 ⟩ = k a cos theta + k b,
    $
    $
      & lambda_1^2 + lambda_2^2 - 2 lambda_1 lambda_2 cos theta
        = (k a + k b cos theta)^2 + (k a cos theta + k b)^2 - nil \
      & quad nil - 2(k a + k b cos theta)(k a cos theta + k b) cos theta
        = k^2 \(a^2 (1 + cos^2 theta - 2 cos^2 theta) + nil \
      & quad quad nil + 2 a b(2 cos theta - (1 + cos^2 theta) cos theta)
        + b^2 (1 + cos^2 theta - 2 cos^2 theta)\) = \
      & quad quad quad = k^2 sin^2 theta (a^2 + 2 a b cos theta + b^2)
        = k^2 sin^2 theta,
    $
    так как $1 = ⟨ bf(n), bf(n) ⟩
    = ⟨ a bf(n)_1 + b bf(n)_2, a bf(n)_1 + b bf(n)_2 ⟩
    = a^2 + 2 a b cos theta + b^2$.
  ]] <ans:intersection-normal-curvatures>

#answer[@pr:constant-curvature-isometric][#run-in[Указание]Считая, что метрика
  поверхности имеет вид $dd u^2 + G dd v^2$, выразить $G$ через гауссову
  кривизну $K$.] <ans:constant-curvature-isometric>

#answer[@pr:equal-curvature-nonisometric][Рассмотрим следующие поверхности
  вращения:
  $
    x = r cos phi, quad y = r sin phi, \
    z = 1/2 (arctg sqrt(-(1 + C + 2 r)/(C + 2 r))
      - sqrt(-(C + 2 r)(1 + C + 2 r))).
  $
  У этих поверхностей $K = 1/r$, $dd s^2 = -1/(C + 2 r) dd r^2 + r^2 dd phi^2$.
  Отсюда видно, что, меняя число $C$, мы получаем однопараметрическое семейство
  попарно неизометричных поверхностей с одинаковой гауссовой кривизной в
  соответствующих точках.] <ans:equal-curvature-nonisometric>

#answer[@pr:three-ruling-families][Показать, что каждая точка поверхности
  является точкой уплощения. Иными словами, в каждой точке обе главные кривизны
  равны нулю.] <ans:three-ruling-families>
