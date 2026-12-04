#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:curves>)

#answer[@pr:curvature-examples][В задачах а), б), е), ж) докажите и используйте
  формулу кривизны кривой $bf(r) = bf(r)(t)$:
  $
    k = grow(
      |abs(dot(bf(r)))^2 dot.double(bf(r))
      - (dot(bf(r)), dot.double(bf(r))) dot(bf(r))|
    )/abs(dot(bf(r)))^4
    = abs([dot(bf(r)), dot.double(bf(r))])/abs(dot(bf(r)))^3.
  $

  В задачах в), г), д) докажите и используйте общую формулу для кривизны кривой,
  заданной в полярных координатах уравнением $r = r(phi)$:
  $
    k(phi) = abs(r^2 + 2(r')^2 - r r'')/(r^2 + r'^2)^(3\/2).
  $
  а)~1; б)~$a/y^2$; в)~$(3 r)/a^2$; г)~$3/(4 a abs(cos(phi \/ 2)))$;
  д)~$(2 + phi^2)/(a(1 + phi^2)^(3\/2))$; е)~$1/(3 a abs(sin t cos t))$;
  ж)~$1/(4 a abs(sin(t \/ 2)))$.] <ans:curvature-examples>

#answer[@pr:ellipse-vertices][$a/b^2$ и $b/a^2$.] <ans:ellipse-vertices>

#answer[@pr:implicit-curvature][$k = abs(
    F_x^2 F_(y y) - 2 F_x F_y F_(x y)
    + F_y^2 F_(x x)
  )/(F_x^2 + F_y^2)^(3\/2)$.] <ans:implicit-curvature>

#answer[@pr:pfaff-curvature][$k = grow(
    |P grow(
      (Q (partial Q \/ partial x)
        - P (partial Q \/ partial y))
    ) + Q grow(
      (P (partial P \/ partial y)
        - Q (partial P \/ partial x))
    )|
  )/(P^2 + Q^2)^(3\/2)$.] <ans:pfaff-curvature>

#answer[@pr:polar-curvature][$k(phi) = abs(2(r')^2 - r'' r + r^2)/((r')^2
    + r^2)^(3\/2)$.] <ans:polar-curvature>

#answer[@pr:helix-natural][$bf(r)(s) = (a cos s/sqrt(a^2 + b^2),
    a sin s/sqrt(a^2 + b^2), (b s)/sqrt(a^2 + b^2))$.] <ans:helix-natural>

#source(256)#answer[@pr:exponential-natural][$bf(r)(s) = (s + sqrt(3))/sqrt(3)
  (cos (ln (s + sqrt(3))/sqrt(3)), sin (ln (s + sqrt(3))/sqrt(3)),
    1)$.] <ans:exponential-natural>

#answer[@pr:hyperbolic-natural][$bf(r)(s) = (sqrt((2 + s^2)/2), s/sqrt(2),
    ln (s/sqrt(2) + sqrt((2 + s^2)/2)))$.] <ans:hyperbolic-natural>

#answer[@pr:curvature-torsion-examples][а)~$k = sqrt(2)/(e^t + e^(-t))^2$,
  $kappa.alt = -sqrt(2)/(e^t + e^(-t))^2$; б)~$k = (2 t)/(1 + 2 t^2)^2$,
  $kappa.alt = -(2 t)/(1 + 2 t^2)^2$; в)~$k = sqrt(2)/(3 e^t)$,
  $kappa.alt = -1/(3 e^t)$; г)~$k = kappa.alt = 1/(3(t^2 + 1)^2)$;
  д)~$k = 3/(25 abs(sin t cos t))$,
  $kappa.alt = 4/(25 sin t cos t)$.] <ans:curvature-torsion-examples>

#answer[@pr:quadrics-intersection][$k = 1/sqrt(6)$,
  $kappa.alt = 1$.] <ans:quadrics-intersection>

#answer[@pr:implicit-system-curvature][$k = sqrt(6)/9$,
  $kappa.alt = 1/2$.] <ans:implicit-system-curvature>

#answer[@pr:graph-curvature-torsion][$k = sqrt(
    y''^2 + z''^2 + (y' z''
      - y'' z')^2
  )/(1 + y'^2 + z'^2)^(3\/2)$,
  $kappa.alt = (y'' z''' - y''' z'')/(y''^2 + z''^2 + (y' z''
    - y'' z')^2)$;
  $
    bf(v) = ((1, y', z'))/sqrt(1 + y'^2 + z'^2), quad
    bf(b) = ((y' z'' - y'' z', -z'', y''))/sqrt(
      y''^2 + z''^2
      + (y' z'' - y'' z')^2
    ),
  $
  $
    bf(n) = ((-z' z'' - y' y'', y'' - z'(y' z'' - y'' z'), z''
      + y'(y' z'' - y'' z')))/sqrt(
      (z' z'' + y' y'')^2 + grow(
        (y''
          - z'(y' z'' - y'' z'))
      )^2 + grow(
        (z'' + y'(y' z''
            - z' y''))
      )^2
    ).
  $
] <ans:graph-curvature-torsion>

#answer[@pr:cubic-frenet][$bf(v) = ((2 t, -1, 3 t^2))/sqrt(1 + 4 t^2 + 9 t^4)$,
  $bf(n) = ((1 - 9 t^4, 2 t + 9 t^3, 3 t + 6 t^3))/sqrt(
    (1 - 9 t^4)^2 + (2 t
      + 9 t^3)^2 + (3 t + 6 t^3)^2
  )$, $bf(b) = ((-3 t, -3 t^2, 1))/sqrt(1 + 9 t^2 + 9 t^4)$;
  $k = (2(1 + 9 t^2 + 9 t^4)^(1\/2))/(1 + 4 t^2 + 9 t^4)^(3\/2)$,
  $kappa.alt = 3/(1 + 9 t^2 + 9 t^4)$.] <ans:cubic-frenet>

#answer[@pr:helix-frenet][а)~$k = a/(a^2 + h^2)$, $kappa.alt = h/(a^2 + h^2)$;
  б)~при $h = a$; в)~$bf(v) = 1/sqrt(a^2 + h^2) (-a sin t, a cos t, h)$,
  $bf(n) = (-cos t, -sin t, 0)$,
  $bf(b) = 1/sqrt(a^2 + h^2) (h sin t, -h cos t, a)$.] <ans:helix-frenet>

#answer[@pr:helix-center-cylinder][Если длина окружности цилиндра равна шагу
  винтовой линии.] <ans:helix-center-cylinder>

#source(257)#answer[@pr:darboux-vector][#run-in[Указание]
  $
    Y : bf(x) = mat(x^1; x^2; x^3) |-> bf(y) times bf(x)
    & = mat(y^2 x^3 - y^3 x^2; y^3 x^1 - y^1 x^3; y^1 x^2 - y^2 x^1) = \
    & = mat(0, -y^3, y^2; y^3, 0, -y^1; -y^2, y^1, 0) mat(x^1; x^2; x^3)
    = Y dot.c bf(x),
  $
  поэтому оператор $Y$ представляется кососимметрической матрицей
  $
    mat(0, -y^3, y^2; y^3, 0, -y^1; -y^2, y^1, 0).
  $
] <ans:darboux-vector>

#answer[@pr:cross-commutator][#run-in[Указание] Проверьте тождество Якоби:
  $
    bf(x) times (bf(y) times bf(z)) + bf(y) times (bf(z) times bf(x))
    + bf(z) times (bf(x) times bf(y)) = 0.
  $
  Выведите отсюда, что
  $
    (bf(y) times bf(z)) times bf(x) = bf(y) times (bf(z) times bf(x))
    - bf(z) times (bf(y) times bf(x)).
  $
] <ans:cross-commutator>

#answer[@pr:natural-equations][а)~$R^2 + 4 s^2 - 6 a s = 0$ при
  $0 <= t <= pi/2$;

  б)~$(27 s + 8)^2 = (4 + 9 dot.c (36 R^2)/(27 s + 8)^2)^3$;

  в)~$s = 1/4 sqrt(root(3, 4 R^2) - 1) root(3, 2 R)
  + 1/4 ln grow((sqrt(root(3, 4 R^2) - 1) + root(3, 2 R)))$;

  г)~параметрические натуральные уравнения:
  $
    s = sqrt(1 + x^2) + ln (sqrt(1 + x^2) - 1)/x, quad
    k = x/(1 + x^2)^(3\/2);
  $

  д)~$R = a + s^2 \/ a$;

  е)~параметрические натуральные уравнения:
  $
    s = sqrt(1 + e^(2 x)) + ln (sqrt(1 + e^(2 x)) - 1)/e^x, quad
    k = e^x/(1 + e^(2 x))^(3\/2);
  $

  ж)~$R^2 + a^2 = a^2 e^(-2 s \/ a)$; з)~$s^2 + 9 R^2 = 16 a^2$ при
  $0 <= phi <= pi/4$;

  и)~$R^2 = 2 a s$; к)~$R^2 + s^2 - 8 a s = 0$ при $0 <= t <= 2 pi$. Здесь
  $R = 1/k$.] <ans:natural-equations>

#source(258)#answer[@pr:from-natural-equations][а)~$r = C e^(a phi)$~—
  логарифмическая спираль, где $r$, $phi$~— полярные координаты,
  $C = (a e^(a arctg a))/sqrt(a^2 + 1)$;

  б)~$x(t) = a/2 (b/(a + b) sin ((a + b) t)/b
    + b/(a - b) sin ((a - b) t)/b)$,

  $y(t) = a/2 (-b/(a + b) cos ((a + b) t)/b
    - b/(a - b) cos ((a - b) t)/b)$ при $0 <= t <= pi/2$;

  в)~$bf(r)(s) = (integral_0^s cos(s^2 \/ 2 a^2) dd s,
    integral_0^s sin(s^2 \/ 2 a^2) dd s)$~— клотоида;

  г)~$x(t) = a ln grow((tg grow(|pi/4 + t/2|)))$, $y(t) = a/(cos t)$~— цепная
  линия, $0 <= t < pi/2$;

  д)~$bf(r)(t) = (a(cos t + t sin t), a(sin t - t cos t))$~— эвольвента
  окружности.] <ans:from-natural-equations>

#answer[@pr:abscissa-parameter][$y(s) = "const"$, $z(s) = "const"$.
  #run-in[Указание]
  $sqrt(x'(s)^2 + y'(s)^2 + z'(s)^2) = 1$.] <ans:abscissa-parameter>

#answer[@pr:constant-angle-radius][$r = C e^(plus.minus k phi)$,
  $k = ctg alpha$, $C = "const"$, $r$, $phi$~— полярные
  координаты.] <ans:constant-angle-radius>

#answer[@pr:pedal-curvature][$p = |⟨ bf(r), bf(n) ⟩|$. Предположим, что
  $⟨ bf(r), bf(n) ⟩ > 0$; тогда $p = ⟨ bf(r), bf(n) ⟩$. Отсюда
  $
    (dd p)/(dd s) = ⟨ dot(bf(r)), bf(n) ⟩
    + ⟨ bf(r), dot(bf(n)) ⟩
    = -k ⟨ bf(r), bf(v) ⟩
    = -k ⟨ bf(r), dot(bf(r)) ⟩.
  $
  Заметим, что $⟨ bf(r), bf(r) ⟩ = l^2$. Отсюда
  $⟨ bf(r), dot(bf(r)) ⟩ = l dot(l)$. Таким образом,
  $
    (dd p)/(dd s) = -k l (dd l)/(dd s),
  $
  откуда и получается требуемое соотношение.] <ans:pedal-curvature>

#answer[@pr:osculating-crossing][Уравнение соприкасающейся окружности запишем в
  виде $(bi(rho) - bf(r)_0 - R_0 bf(n)_0)^2 = R_0^2$. Отсюда
  $⟨ bi(rho) - bf(r)_0, bi(rho) - bf(r)_0 ⟩
  - 2 R_0 ⟨ bf(n)_0, bi(rho) - bf(r)_0 ⟩ = 0$. Рассмотрим функцию
  $
    phi(s) = ⟨ bf(r) - bf(r)_0, bf(r) - bf(r)_0 ⟩
    - 2 R_0 ⟨ bf(n)_0, bf(r) - bf(r)_0 ⟩.
  $
  Имеем:
  $
    phi'(s) = 2 ⟨ bf(r) - bf(r)_0, bf(v) ⟩
    - 2 R_0 ⟨ bf(n)_0, bf(v) ⟩, \
    phi''(s) = 2 + 2 k ⟨ bf(n), bf(r) - bf(r)_0 ⟩
    - 2 R_0 k ⟨ bf(n)_0, bf(n) ⟩, \
    phi'''(s) = 2 dot(k) ⟨ bf(n), bf(r) - bf(r)_0 ⟩
    - 2 k^2 ⟨ bf(v), bf(r) - bf(r)_0 ⟩
    - 2 R_0 dot(k) ⟨ bf(n)_0, bf(n) ⟩
    + 2 R_0 k^2 ⟨ bf(n)_0, bf(v) ⟩.
  $
  Таким образом,
  $
    phi'(s_0) = 0, quad phi''(s_0) = 0, quad
    phi'''(s_0) = -2 R_0 dot(k)(s_0) != 0
  $
  и, значит, $phi(s)$ меняет знак при переходе $s$ через $s_0$, что и доказывает
  утверждение.] <ans:osculating-crossing>

#source(259)#answer[@pr:osculating-touching][См. решение
  задачи~@pr:osculating-crossing. Имеем:
  $
    phi'(s_0) = phi''(s_0) = phi'''(s_0) = 0,
  $
  $
    & phi^((4)) lr((s))
      = 2 dot.double(k) ⟨ bf(n), bf(r) - bf(r)_0 ⟩
      - 2 k dot(k) ⟨ bf(v), bf(r) - bf(r)_0 ⟩
      - 4 k dot(k) ⟨ bf(v), bf(r) - bf(r)_0 ⟩
      - 2 k^3 ⟨ bf(n), bf(r) - bf(r)_0 ⟩ - nil \
    & quad nil - 2 k^2 - 2 R_0 dot.double(k) ⟨ bf(n)_0, bf(n) ⟩
      + 2 R_0 k dot(k) ⟨ bf(n)_0, bf(v) ⟩
      + 4 R_0 k dot(k) ⟨ bf(n)_0, bf(v) ⟩
      + 2 R_0 k^3 ⟨ bf(n)_0, bf(n) ⟩,
  $
  $
    phi^((4)) lr((s_0)) = -2 k_0^2 - 2 R_0 dot.double(k)_0 + 2 k_0^2
    = -2 R_0 dot.double(k)_0 != 0,
  $
  значит, _степень точки кривой относительно соприкасающейся окружности_ не
  меняет знака при переходе $s$ через $s_0$.] <ans:osculating-touching>

#answer[@pr:angle-with-vector][Будем считать, что вектор $bf(a)$ имеет единичную
  длину и $bf(b)$ другой постоянный вектор, так что $bf(a)$ и $bf(b)$ образуют
  положительно ориентированный ортонормальный базис в плоскости. Пусть $x, y$~—
  координаты точки относительно базиса $bf(a)$, $bf(b)$. В пунктах а), б)
  предполагается, что $(dd alpha)/(dd s) > 0$.

  а)~$(dd alpha)/(dd s) = k = 1/(f(alpha))$, $dd s = f(alpha) dd alpha$,
  $
    x = integral f(alpha) cos alpha dd alpha, quad
    y = integral f(alpha) sin alpha dd alpha;
  $

  б)~$(dd alpha)/(dd s) = 1/R$, $f'(R) (dd R)/(dd s) = 1/R$,
  $dd s = R f'(R) dd R$,
  $
    x = integral R f'(R) cos(f(R)) dd R, quad
    y = integral R f'(R) sin(f(R)) dd R;
  $

  в)~$x = integral f'(alpha) cos alpha dd alpha$,
  $y = integral f'(alpha) sin alpha dd alpha$;

  г)~$x = integral cos(f(s)) dd s$,
  $y = integral sin(f(s)) dd s$.] <ans:angle-with-vector>

#answer[@pr:viviani][Выбирая соответствующим образом систему координат, запишем
  уравнения кривой Вивиани в виде
  $
    x^2 + y^2 + z^2 = a^2, quad (x - a/2)^2 + y^2 = a^2/4.
  $
  Для составления параметрических уравнений положим
  $
    x - a/2 = a/2 cos t, quad y = a/2 sin t.
  $
  Тогда $a^2/4 (1 + cos t)^2 + a^2/4 sin^2 t + z^2 = a^2$. Отсюда
  $z = a sin t/2$ (знак можно опустить, так как если к $t$ прибавить $2 pi$, то
  $x$ и $y$ не изменятся, #source(260)а $z$ изменит знак). Итак:
  $
    bf(r) = (a/2 (1 + cos t), a/2 sin t, a sin t/2).
  $
  Касательная:
  $
    bf(r) = (a/2 (1 + cos t) - lambda sin t, a/2 sin t + lambda cos t,
      a sin t/2 + lambda cos t/2).
  $
  Нормальная плоскость: $x sin t - y cos t - z cos t/2 = 0$.\
  Бинормаль:
  #multline[$
    bf(r) = (a/2 (1 + cos t) + lambda (2 + cos t) sin t/2, \
      a/2 sin t - lambda (1 + cos t) cos t/2, a sin t/2 + 2 lambda).
  $]
  Главная нормаль:
  #multline[$
    bf(r) = (a/2 (1 + cos t) - lambda (2 cos t + (1 + cos t) cos^2 t/2), \
      a/2 sin t - lambda/2 (6 + cos t) sin t, a sin t/2 - lambda sin t/2).
  $]
  Соприкасающаяся плоскость:
  $
    & x(2 + cos t) sin t/2 - y(1 + cos t) cos t/2 + 2 z
      - a/2 (5 + cos t) sin t/2 = 0. \
    & bf(v) = ((-sin t, cos t, cos(t \/ 2)))/sqrt(1 + cos^2(t \/ 2)), \
    & bf(n) = ((-cos^2 t - 6 cos t - 1, -sin t (6 + cos t),
        -2 sin(t \/ 2)))/sqrt(
        (cos^2 t + 6 cos t + 1)^2
        + sin^2 t (6 + cos t)^2 + 4 sin^2(t \/ 2)
      ), \
    & bf(b) = sqrt(2/(13 + 3 cos t))
      ((2 + cos t) sin t/2, -(1 + cos t) cos t/2, 2); \
    & k = 1/a sqrt((13 + 3 cos t)/(2 grow((1 + cos^2(t \/ 2)))^3)), quad
      kappa.alt = (12 cos(t \/ 2))/(a(13 + 3 cos t)).
  $
] <ans:viviani>

#answer[@pr:parabolas-plane][Параметризация уравнения кривой:
  $bf(r)(t) = (sqrt(2 a) t, sqrt(2 b) t, t^2)$. Значит, кривая лежит в плоскости
  $x sqrt(b) - y sqrt(a) = 0$.] <ans:parabolas-plane>

#answer[@pr:osculating-plane-sides][Рассмотрим функцию
  $
    phi(s) = ⟨ bf(b)(s_0), bf(r)(s) - bf(r)(s_0) ⟩,
  $
  #source(261)где $bf(r)(s_0) = M$. Имеем:
  $
    phi'(s) = ⟨ bf(b)(s_0), bf(v)(s) ⟩, quad
    phi''(s) = ⟨ bf(b)(s_0), k(s) bf(n)(s) ⟩, \
    phi'''(s) = ⟨ bf(b)(s_0), k'(s) bf(n)(s)
      + k(s)(-k(s) bf(v)(s) + kappa.alt(s) bf(b)(s)) ⟩.
  $
  Таким образом,
  $
    phi(s_0) = phi'(s_0) = phi''(s_0) = 0, quad
    phi'''(s_0) = k(s_0) kappa.alt(s_0) != 0
  $
  и, значит, $phi(s)$ меняет знак при переходе $s$ через $s_0$, что и доказывает
  утверждение.] <ans:osculating-plane-sides>

#answer[@pr:osculating-planes-point][Пусть $k != 0$, т.~е. кривая бирегулярна.
  Пусть все соприкасающиеся плоскости проходят через точку $bf(r)_0$. Имеем:
  $
    ⟨ bf(b), bf(r)_0 - bf(r) ⟩ = 0, quad
    ⟨ -kappa.alt bf(n), bf(r)_0 - bf(r) ⟩
    - ⟨ bf(b), bf(v) ⟩ = 0, quad
    kappa.alt ⟨ bf(n), bf(r)_0 - bf(r) ⟩ = 0.
  $
  Если $kappa.alt != 0$, то
  $
    ⟨ bf(n), bf(r)_0 - bf(r) ⟩ = 0, quad
    ⟨ -k bf(v) + kappa.alt bf(b), bf(r)_0 - bf(r) ⟩
    - ⟨ bf(n), bf(v) ⟩ = 0, \
    ⟨ bf(v), bf(r)_0 - bf(r) ⟩ = 0, quad
    ⟨ k bf(n), bf(r)_0 - bf(r) ⟩
    - ⟨ bf(v), bf(v) ⟩ = 0, quad
    ⟨ k bf(n), bf(r)_0 - bf(r) ⟩ = 1.
  $
  Противоречие. Значит, $kappa.alt = 0$~— кривая плоская, см.
  задачу~@pr:straight-plane-criteria.] <ans:osculating-planes-point>

#answer[@pr:derivatives-frenet][$dd/(dd s) bf(r) = bf(v)$,
  $(dd^2)/(dd s^2) bf(r) = k bf(n)$,
  $(dd^3)/(dd s^3) bf(r) = -k^2 bf(v) + dot(k) bf(n)
  + k kappa.alt bf(b)$.] <ans:derivatives-frenet>

#answer[@pr:torsion-mixed-product][$dot(bf(b)) = -kappa.alt bf(n)$, откуда
  следует требуемое равенство.] <ans:torsion-mixed-product>

#answer[@pr:binormal-mixed-product][$kappa.alt^5 dd/(dd s)
  (k/kappa.alt)$.] <ans:binormal-mixed-product>

#answer[@pr:tangent-mixed-product][См. ответ к задаче~@pr:derivatives-frenet.
  Имеем:
  $
    bf(v)' = bf(r)'' = k bf(n), quad
    bf(v)'' = bf(r)''' = -k^2 bf(v) + k' bf(n) + k kappa.alt bf(b), \
    bf(v)''' = bf(r)^((4)) = -2 k k' bf(v) - k^3 bf(n) + k'' bf(n)
    + k'(-k bf(v) + kappa.alt bf(b)) + k' kappa.alt bf(b)
    + k kappa.alt' bf(b) - k kappa.alt^2 bf(n),
  $
  откуда получаем искомый ответ.] <ans:tangent-mixed-product>

#answer[@pr:normals-constant-angle][$⟨ bf(e), bf(n) ⟩ = C$,
  $⟨ bf(e), -k bf(v) + kappa.alt bf(b) ⟩ = 0$, $⟨ bf(e), bf(v) ⟩
  - kappa.alt/k ⟨ bf(e), bf(b) ⟩ = 0$, $⟨ bf(e), bf(n) ⟩ k
  = (kappa.alt/k)' ⟨ bf(e), bf(b) ⟩
  - kappa.alt^2/k ⟨ bf(e), bf(n) ⟩$, $⟨ bf(e), bf(b) ⟩
  = C (k^2 + kappa.alt^2)/(k (kappa.alt \/ k)')$. Дифференцируя еще раз,
  получаем требуемое соотношение. Отметим, что в силу приведенных выше
  соотношений можно считать, что
  $
    bf(e) = kappa.alt/k (k^2 + kappa.alt^2)/(k (kappa.alt \/ k)') bf(v)
    + bf(n) + (k^2 + kappa.alt^2)/(k (kappa.alt \/ k)') bf(b).
  $
  #source(262)Если выполнено соотношение
  $((k^2 + kappa.alt^2)/(k (kappa.alt \/ k)'))' + kappa.alt = 0$, то этот вектор
  постоянный. Этот постоянный вектор $bf(e)$ образует с вектором $bf(n)$ угол,
  косинус которого равен
  $1 \/ abs(bf(e)) = "const"$.] <ans:normals-constant-angle>

#answer[@pr:normal-planes-vector][Пусть кривая бирегулярна. Тогда
  $⟨ bf(e), bf(v) ⟩ = 0$, $k ⟨ bf(e), bf(n) ⟩ = 0$, откуда
  $⟨ bf(e), bf(n) ⟩ = 0$. Если $⟨ bf(e), bf(n) ⟩ = 0$, то
  $⟨ bf(e), -k bf(v) + kappa.alt bf(b) ⟩ = 0$, откуда $kappa.alt = 0$ (линия
  плоская).] <ans:normal-planes-vector>

#answer[@pr:osculating-planes-vector][Пусть кривая бирегулярна. Тогда
  $⟨ bf(e), bf(b) ⟩ = 0$, $kappa.alt ⟨ bf(e), bf(n) ⟩ = 0$; откуда
  $kappa.alt = 0$. Так как если бы было $kappa.alt != 0$, то
  $⟨ bf(e), bf(n) ⟩ = 0$, $⟨ bf(e), -k bf(v) + kappa.alt bf(b) ⟩ = 0$,
  $k ⟨ bf(e), bf(v) ⟩ = 0$, но $⟨ bf(e), bf(v) ⟩ != 0$, значит, $k = 0$~— прямая
  линия.] <ans:osculating-planes-vector>

#answer[@pr:straight-plane-criteria][а)~$dot(bf(v)) = k bf(n) = 0$,
  $bf(v) = "const"$, $bf(r) = bf(r)_0 + bf(v) s$~— прямая линия;

  б)~$⟨ bf(r), bf(b) ⟩' = ⟨ bf(v), bf(b) ⟩
  = 0$, $⟨ bf(r), bf(b) ⟩ = ⟨ bf(r)_0, bf(b)
  ⟩$~— плоская линия;

  в)~$dot(bf(b)) = -kappa.alt bf(n) = 0$,
  $bf(b) = "const"$.] <ans:straight-plane-criteria>

#answer[@pr:osculating-planes-slope][$⟨ bf(b), bf(e) ⟩
  = "const"$, $kappa.alt ⟨ bf(e), bf(n) ⟩ = 0$. Далее см. решение
  задачи~@pr:osculating-planes-vector.] <ans:osculating-planes-slope>

#answer[@pr:plane-for-functions][а)~$f(t) = C_1 e^t + C_2 e^(-t) + C_3$;

  б)~$f(t) = C_1 sin t + C_2 cos t + C_3$.] <ans:plane-for-functions>

#answer[@pr:tangent-image][а)~$(dd overline(s))/(dd s)
  = grow(|(dd bf(v))/(dd s)|) = abs(k bf(n)) = k$;

  б)~$k != 0$~— бирегулярная кривая;

  в)~пусть $bf(r)' = bf(r)'(s) = bf(v)(s)$~— касательный сферический образ
  замкнутой кривой $bf(r) = bf(r)(s)$. Тогда $bf(r)' = bf(r)'(s)$~— замкнутая
  кривая длины $integral abs(bf(v)'(s)) dd s = integral k dd s$, лежащая на
  сфере единичного радиуса.

  #spaced[Способ] I. Предположим, что $integral k dd s < 2 pi$, т.~е. кривая
  $bf(v)$ имеет длину, меньшую длины большой окружности. Можно показать, что
  такая кривая $bf(v)$ целиком лежит в некоторой полусфере. Значит, для
  подходящего ненулевого вектора $bf(e)$ имеем $⟨ bf(v)(s), bf(e) ⟩ > 0$. Так
  как кривая $bf(r)(s)$ замкнута, то
  $integral bf(v)(s) dd s = integral bf(r)'(s) dd s = 0$, откуда
  $integral ⟨ bf(v)(s), bf(e) ⟩ dd s = 0$~— противоречие.

  #spaced[Способ] II. Так как $integral bf(v)(s) dd s = 0$ и кривая $bf(v)(s)$
  компактна, точка $O$ принадлежит выпуклой оболочке $conv (bf(v))$ кривой
  $bf(v)(s)$. Покажем, что $integral abs(bf(v)'(s)) dd s >= 2 pi$ для любой
  замкнутой кусочно-регулярной кривой $bf(v)(s)$, лежащей на сфере радиуса 1 и
  такой, что $O in conv (bf(v))$. Если $O$ является внутренней точкой этой
  выпуклой оболочки, нетрудно построить новую кусочно-регулярную замкнутую
  кривую $tilde(bf(v))(s)$, длина которой меньше длины $bf(v)(s)$, такую, что
  $O in conv (tilde(bf(v)))$, но $O$ не является внутренней точкой
  $conv (tilde(bf(v)))$. Если $O$ не является внутренней точкой
  $conv (tilde(bf(v)))$, поло#source(263)жим $tilde(bf(v)) = bf(v)$. Покажем,
  что длина кривой $tilde(bf(v))$ не меньше $2 pi$. Так как
  $O in conv (tilde(bf(v)))$, найдутся $0 <= s_0 < s_1 < s_2 < s_3 <= l$ такие,
  что $O in Delta = conv grow(
    (tilde(bf(v))(s_0), tilde(bf(v))(s_1),
      tilde(bf(v))(s_2), tilde(bf(v))(s_3))
  )$. Так как точка $O$ не является внутренней точкой тетраэдра $Delta$, она
  принадлежит одной из граней $Delta$, скажем, грани $Delta_0 = conv grow(
    (tilde(bf(v))(s_1), tilde(bf(v))(s_2),
      tilde(bf(v))(s_3))
  )$. Рассмотрим плоскость, проходящую через точки $tilde(bf(v))(s_1)$,
  $tilde(bf(v))(s_2)$, $tilde(bf(v))(s_3)$ и $O$. Она пересекает сферу по
  большой окружности и, значит, длина ее дуги, заключенной между точками
  $tilde(bf(v))(s_i)$ и $tilde(bf(v))(s_j)$, не больше, чем длина любой кривой,
  соединяющей эти точки. В частности, сумма длин всех трех дуг не больше длины
  кривой $tilde(bf(v))(s)$. Это доказывает неравенство
  $integral abs(tilde(bf(v))'(s)) dd s >= 2 pi$.] <ans:tangent-image>

#answer[@pr:normal-binormal-image][
  $
    (dd s^*)/(dd s) = grow(|(dd bf(n)^*)/(dd s)|)
    = abs(-k bf(v) + kappa.alt bf(b))
    = sqrt(k^2 + kappa.alt^2), quad
    grow(|(dd bf(b))/(dd s)|) = abs(-kappa.alt bf(n)) = abs(kappa.alt).
  $
] <ans:normal-binormal-image>

#answer[@pr:spherical-criterion][Пусть $bf(r)(s)$~— сферическая кривая. Имеем:
  $
    ⟨ bf(r) - bf(m), bf(r) - bf(m) ⟩ = R^2, quad
    ⟨ bf(v), bf(r) - bf(m) ⟩ = 0, quad
    ⟨ k bf(n), bf(r) - bf(m) ⟩
    + ⟨ bf(v), bf(v) ⟩ = 0,
  $
  значит,
  $
    ⟨ bf(n), bf(r) - bf(m) ⟩ = -1/k, quad
    ⟨ dot(k) bf(n) - k^2 bf(v) + k kappa.alt bf(b), bf(r) - bf(m)
    ⟩ + ⟨ k bf(n), bf(v) ⟩ = 0, \
    ⟨ bf(b), bf(r) - bf(m) ⟩ = dot(k)/(k^2 kappa.alt), quad
    ⟨ -kappa.alt bf(n), bf(r) - bf(m) ⟩
    + ⟨ bf(b), bf(v) ⟩
    = dd/(dd s) (dot(k)/(k^2 kappa.alt)).
  $
  Отсюда получаем требуемое соотношение
  $kappa.alt/k = dd/(dd s) (dot(k)/(k^2 kappa.alt))$. Если это соотношение
  выполнено, то вектор
  $bf(m) = bf(r) + 1/k bf(n) - dot(k)/(k^2 kappa.alt) bf(b)$ постоянный. Так как
  вектор $bf(r) - bf(m)$ ортогонален вектору $bf(v)$, его длина постоянна, т.~е.
  $bf(r)(s)$~— сферическая кривая.] <ans:spherical-criterion>

#answer[@pr:centers-of-curvature][Пусть $bf(r)(s)$~— кривая $gamma$,
  параметризованная натуральным параметром. Параметризация кривой $gamma^*$
  имеет вид $bf(r)^* (s) = bf(r)(s) + 1/k bf(n)(s)$. Имеем:
  $
    dd/(dd s) bf(r)^* = bf(v) + 1/k (-k bf(v) + kappa.alt bf(b))
    = kappa.alt/k bf(b), quad
    (dd^2)/(dd s^2) bf(r)^* = dot(kappa.alt)/k bf(b) - kappa.alt^2/k bf(n),
  $
  значит, $[dd/(dd s) bf(r)^*, (dd^2)/(dd s^2) bf(r)^*]
  = kappa.alt^3/k^2 bf(v)$;
  $
    (dd^3)/(dd s^3) bf(r)^* = (dot(kappa.alt)/k)^dot bf(b)
    - (dot(kappa.alt) kappa.alt)/k bf(n) - (kappa.alt^2/k)^dot bf(n)
    - kappa.alt^2/k (-k bf(v) + kappa.alt bf(b)).
  $
  #source(264)Получаем $(dd/(dd s) bf(r)^*, (dd^2)/(dd s^2) bf(r)^*,
    (dd^3)/(dd s^3) bf(r)^*) = kappa.alt^5/k^2$. Кривизна и кручение:
  $
    k^* = display(grow(|[dd/(dd s) bf(r)^*, (dd^2)/(dd s^2) bf(r)^*]|))
    / display(grow(|dd/(dd s) bf(r)^*|)^3) = k, quad
    kappa.alt^* = display(
      (dd/(dd s) bf(r)^*, (dd^2)/(dd s^2) bf(r)^*,
        (dd^3)/(dd s^3) bf(r)^*)
    )
    / display(grow(|[dd/(dd s) bf(r)^*, (dd^2)/(dd s^2) bf(r)^*]|)^2)
    = k^2/kappa.alt.
  $
] <ans:centers-of-curvature>

#answer[@pr:contact-derivatives][
  $
    & c(s) = ⟨ bf(r)(s) - bf(m), bf(r)(s) - bf(m) ⟩, \
    & c'(s) = 2 ⟨ bf(v)(s), bf(r)(s) - bf(m) ⟩, \
    & c''(s) = 2 k(s) ⟨ bf(n)(s), bf(r)(s) - bf(m) ⟩ + 2, \
    & c'''(s) = 2 ⟨ k'(s) bf(n)(s) - k(s)^2 bf(v)(s)
        + k(s) kappa.alt(s) bf(b)(s), bf(r)(s) - bf(m) ⟩.
  $
] <ans:contact-derivatives>

#answer[@pr:second-order-contact][См. решение задачи~@pr:contact-derivatives.
  Условие $c'(s_0) = c''(s_0) = 0$ равносильно следующему:
  $
    bf(r)(s_0) - bf(m) = -1/(k(s_0)) bf(n)(s_0) - lambda bf(b)(s_0),
  $
  где $lambda$~— произвольное число.] <ans:second-order-contact>

#answer[@pr:third-order-contact][См. решение задачи~@pr:second-order-contact.
  Условие $c'(s_0) = c''(s_0) = c'''(s_0) = 0$ равносильно следующему:
  $
    bf(r)(s_0) - bf(m) = -1/(k(s_0)) bf(n)(s_0)
    + (dot(k)(s_0))/(k^2 lr((s_0)) kappa.alt(s_0)) bf(b)(s_0).
  $
  Из условия $sqrt(c(s_0)) = R^*$ следует соотношение для радиуса
  $R^*$.] <ans:third-order-contact>

#answer[@pr:spherical-zero-torsion][Пусть $bf(r) = bf(r)(s)$~— замкнутая кривая
  на сфере. В силу задачи~@pr:second-order-contact, кривизна кривой всюду
  положительна. Если $kappa.alt != 0$, то функция $(kappa.alt(s))/(k(s))$ не
  меняет знака, а значит, по задаче~@pr:spherical-criterion функция
  $1/(kappa.alt k^2) (dd k)/(dd s)$ строго монотонна, что противоречит
  замкнутости кривой $bf(r) = bf(r)(s)$. Таким образом, существует точка кривой,
  в которой кручение равно 0.] <ans:spherical-zero-torsion>
