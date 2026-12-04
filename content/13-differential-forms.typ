#import "main-defs.typ": *
#import "statements.typ": *
#section[Дифференциальные формы и когомологии де Рама] <sec:differential-forms>

#theory[
  В этом параграфе внешним произведением векторов $bf(v)_1, dots, bf(v)_p in V$,
  $dim V = n$, называется тензор
  $
    bf(v)_1 and dots and bf(v)_p = sum_(sigma in S_p) (-1)^sigma
    bf(v)_(sigma(1)) times.o dots times.o bf(v)_(sigma(p)),
  $
  где $S_p$~— группа перестановок на $p$ элементах, а $(-1)^sigma$~— знак
  перестановки $sigma$.

  При таком определении значение внешней формы $bf(e)^1 and dots and bf(e)^n$ на
  наборе векторов $bf(v)_1, dots, bf(v)_n$ равно объему параллелепипеда,
  натянутого на векторы $bf(v)_1, dots, bf(v)_n$. Здесь
  $bf(e)^1, dots, bf(e)^n$~— базис сопряженного пространства $V^*$.
]

#problem[Доказать, что если векторы $bf(v)_1, dots, bf(v)_p in V$ линейно
  зависимы, то
  $
    T(bf(v)_1, dots, bf(v)_p) = 0
  $
  для любой формы $T in Lambda^p (V^*)$.] <pr:dependent-vectors-form>

#problem[Доказать, что если формы $phi_1, dots, phi_p in V^*$ линейно зависимы,
  то $phi_1 and dots and phi_p = 0$.] <pr:dependent-covectors-wedge>

#problem[а)~Записать линейную форму $omega = f(x^2 + y^2)(x dd x + y dd y)$ в
  полярных координатах.

  б)~Записать форму $omega = sqrt(x^2 + y^2) dd x and dd y$ в полярных
  координатах.

  в)~Записать форму $omega = x dd x + y dd y + z dd z$ в сферических
  координатах.

  г)~Записать форму
  $
    omega = (x dd y and dd z + y dd z and dd x + z dd x and dd y)
    /(x^2 + y^2 + z^2)^(3\/2)
  $
  в сферических координатах.

  д)~Форму предыдущего пункта записать в цилиндрических координатах.

  е)~Записать форму $omega = dd x and dd y and dd z$ в сферических
  координатах.] <pr:forms-curvilinear>

#problem[Пусть отображение $phi: RR^4 -> RR^4$ задано формулами
  $
    y^1 & = x^1 - x^2 x^3 x^4, quad & y^2 & = x^2 - x^1 x^3 x^4, \
    y^3 & = x^3 - x^1 x^2 x^4, quad & y^4 & = x^4 - x^1 x^2 x^3.
  $
  #source(85)Вычислить форму $phi^* omega$, если:
  #enum(numbering: letter-item)[
    $omega = y^1 dd y^1 + y^2 dd y^2 + y^3 dd y^3
    + y^4 dd y^4$;
  ][
    $omega = dd y^1 and dd y^2 + dd y^3 and dd y^4$;
  ][
    $omega = dd y^1 and dd y^2 and dd y^3 and dd y^4$.
  ]
] <pr:pullback-r4>

#problem[Пусть отображение $phi: RR^2 without {0} -> RR^2 without {0}$ задано
  формулой
  $
    (x, y) |-> (x/sqrt(x^2 + y^2), y/sqrt(x^2 + y^2)).
  $
  Вычислить $phi^* omega$, если:
  #enum(numbering: letter-item)[
    $omega = x dd x + y dd y$;
  ][
    $omega = x dd y - y dd x$;
  ][
    $omega = (x^2 - y^2) dd y - 2 x y dd x$.
  ]
] <pr:pullback-normalization-plane>

#problem[Пусть отображение $phi: RR^n without {0} -> RR^n without {0}$ задано
  формулой
  $
    phi(x) = x/norm(x),
  $
  где $x = (x^1, dots, x^n)$. Для формы
  $
    omega = sum_(k=1)^n (-1)^(k+1) x^k dd x^1 and dots and hat(dd x)^k
    and dots and dd x^n
  $
  найти $phi^* omega$ и доказать, что
  $dd (phi^* omega) = 0$.] <pr:pullback-normalization>

#problem[Пусть $omega = (x dd y - y dd x)/(x^2 + y^2)$. Найти $phi^* omega$,
  если отображение $phi$ задается формулой:
  #enum(numbering: letter-item)[
    $phi: (x, y) |-> (e^x cos y, e^x sin y)$;
  ][
    $phi: (x, y) |-> (ch y cos x, -sh y sin x)$;
  ][
    $phi: (x, y) |-> (x^2 - y^2, 2 x y)$.
  ]
] <pr:pullback-angle-form>

#problem[Пусть $phi_1, dots, phi_n in V^*$; $bf(v)_1, dots, bf(v)_n in V$.
  Доказать, что
  $
    (phi_1 and dots and phi_n)(bf(v)_1, dots, bf(v)_n)
    = det norm(phi_i (bf(v)_j)).
  $
] <pr:wedge-determinant>

#problem[Доказать, что на ориентированном многообразии с римановой метрикой,
  заданной в локальных координатах $(x^1, dots, x^n)$ набором функций $g_(i j)$,
  выражение вида $sqrt(det(g_(i j))) dd x^1 and dots and dd x^n$ является
  дифференциальной формой, корректно определенной на всем многообразии. Эта
  форма называется _формой объема_.] <pr:volume-form>

#problem[Показать, что операцию внешнего дифференцирования дифференциальной
  формы можно представить как композицию операции ковариантного градиента и
  альтернирования для произвольной симметрической связности на
  многообразии.] <pr:exterior-derivative-alternation>

#source(86)#problem[Вычислить внешний дифференциал следующих дифференциальных
  форм:
  #enum(numbering: letter-item)[
    $z^2 dd x and dd y + (z^2 + 2 y) dd x and dd z$;
  ][
    $13 x dd x + y^2 dd y + x y z dd z$;
  ][
    $(x + 2 y^3) (dd z and dd x + 1/2 dd y and dd x)$;
  ][
    $(x dd x + y dd y) \/ (x^2 + y^2)$;
  ][
    $(y dd x - x dd y) \/ (x^2 + y^2)$;
  ][
    $f(x^2 + y^2)(x dd x + y dd y)$;
  ][
    $f dd g$, где $f$ и $g$~— гладкие функции;
  ][
    $f(g(x^1, dots, x^n)) dd g(x^1, dots, x^n)$.
  ]
] <pr:exterior-derivative-examples>

#problem[Доказать формулу Картана
  $
    (dd w)(bf(X), bf(Y)) = bf(X) (w(bf(Y))) - bf(Y) (w(bf(X)))
    - w([bf(X), bf(Y)]),
  $
  где $w$~— одномерная дифференциальная форма; $bf(X)$, $bf(Y)$~— векторные
  поля. Как изменится формула, если определить внешнее произведение формулой
  $
    bf(v)_1 and dots and bf(v)_p = 1/(p!) sum_(sigma in S_p) (-1)^sigma
    bf(v)_(sigma(1)) times.o dots times.o bf(v)_(sigma(p))?
  $
] <pr:cartan-one-form>

#problem[Доказать следующие обобщения формулы из предыдущей задачи (они также
  называются формулами Картана).

  а)~Если $omega$~— форма степени 2, то
  #multline[$
    dd omega(bf(X), bf(Y), bf(Z)) = bf(X) omega(bf(Y), bf(Z))
    - bf(Y) omega(bf(X), bf(Z)) + bf(Z) omega(bf(X), bf(Y)) - \
    - omega([bf(X), bf(Y)], bf(Z)) + omega([bf(X), bf(Z)], bf(Y))
    - omega([bf(Y), bf(Z)], bf(X)).
  $]

  б)~Если $omega$~— форма степени $p$, то
  #multline[$
    dd omega(bf(X)_1, dots, bf(X)_(p+1)) = sum_(i=1)^(p+1) (-1)^(i+1)
    bf(X)_i omega(bf(X)_1, dots, hat(bf(X))_i, dots, bf(X)_(p+1)) + \
    + sum_(1 <= i < j <= p+1) (-1)^(i+j) omega(
      [bf(X)_i, bf(X)_j],
      bf(X)_1, dots, hat(bf(X))_i, dots, hat(bf(X))_j, dots, bf(X)_(p+1)
    ).
  $]
] <pr:cartan-formulas>

#theory[
  Пусть $omega$~— дифференциальная $p$-форма. Обозначим через $i_(bf(X)) omega$,
  где $bf(X)$~— векторное поле, дифференциальную $(p - 1)$-форму, значение
  которой на векторах $bf(X)_1, dots, bf(X)_(p-1)$ определяется формулой
  $
    i_(bf(X)) omega(bf(X)_1, dots, bf(X)_(p-1))
    = omega(bf(X), bf(X)_1, dots, bf(X)_(p-1)).
  $
  Форма $i_(bf(X)) omega$ называется _внутренним произведением_ формы $omega$ и
  поля $bf(X)$.
]

#source(87)#problem[Пусть $omega$~— $p$-форма, а $bf(X)_0, dots, bf(X)_p$~—
  векторные поля. Доказать, что
  #multline[$
    (i_(bf(X)_0) dd omega)(bf(X)_1, dots, bf(X)_p)
    + (dd i_(bf(X)_0) omega)(bf(X)_1, dots, bf(X)_p) = \
    = bf(X)_0 omega(bf(X)_1, dots, bf(X)_p)
    - sum_i omega(bf(X)_1, dots, [bf(X)_0, bf(X)_i], dots, bf(X)_p).
  $]
] <pr:cartan-homotopy>

#problem[Пусть $bf(X)$~— векторное поле, а $omega_1$ и $omega_2$~—
  дифференциальные формы. Доказать, что
  $
    i_(bf(X)) (omega_1 and omega_2) = (i_(bf(X)) omega_1) and omega_2
    + (-1)^r omega_1 and i_(bf(X)) omega_2,
  $
  где $r$~— степень формы $omega_1$.] <pr:interior-product-derivation>

#theory[
  Пусть в векторном пространстве $RR^n$ задано скалярное произведение. Введем
  следующие две операции. Первая ставит в соответствие каждому вектору $bf(X)$
  такую линейную форму $omega = V(bf(X))$, что
  $⟨ bf(X), bf(Y) ⟩ = V(bf(X))(bf(Y))$. Вторая операция каждой полилинейной
  кососимметрической форме $omega$ степени $p$ ставит в соответствие форму
  $*(omega)$ степени $n - p$ следующим образом. Пусть $omega_1, dots, omega_n$~—
  ортонормированный базис линейных форм,
  $omega = f omega_(i_1) and dots and omega_(i_p)$. Тогда
  $*(omega) = (-1)^sigma f omega_(j_1) and dots and omega_(j_(n-p))$, где
  $sigma$~— четность перестановки
  $
    mat(
      1, dots, p, p + 1, dots, n;
      i_1, dots, i_p, j_1, dots, j_(n-p)
    ).
  $
  Эта операция обычно называется «операцией звездочка».

  Заметим, что первая операция задает хорошо известный линейный изоморфизм между
  пространством $V$ и пространством $V^*$. Вторая операция устанавливает
  изоморфизм между пространством внешних форм степени $p$ и пространством
  внешних форм степени $n - p$.
]

#problem[Выписать в явном виде результат применения операции $*$ к
  дифференциальным $k$-формам ($k = 0, 1, 2, 3$), заданным в $RR^3$ с метрикой
  $dd s^2 = lambda_1 dd x^2 + lambda_2 dd y^2 + lambda_3 dd z^2$, где
  $lambda_i$~— гладкие функции.] <pr:hodge-star-r3>

#problem[Доказать, что $*(*T) = (-1)^(k(n-k)) T$.] <pr:double-star>

#problem[Показать, что в пространстве $RR^3$ выполнены следующие формулы для
  векторных полей:
  #letter-columns[$grad F = V^(-1) (dd F)$;][$div bf(X) = * dd * V(bf(X))$;]
  #letter-columns(start: 3)[$rot bf(X) = V^(-1) * dd V(bf(X))$.]
] <pr:vector-analysis-forms>

#problem[Рассмотрим $RR^3$ со стандартной евклидовой метрикой. Доказать, что
  значение 2-формы $V(bf(X)_1) and V(bf(X)_2)$ на паре векторов $bf(Y)_1$ и
  $bf(Y)_2$ может быть вычислено по формуле
  $
    V(bf(X)_1) and V(bf(X)_2)(bf(Y)_1, bf(Y)_2)
    = det norm(⟨ bf(X)_i\, bf(Y)_j ⟩).
  $
] <pr:wedge-of-duals>

#problem[Показать, что формулы Грина, Стокса и Гаусса--Остроградского являются
  частными случаями общей формулы Стокса для дифференциальных
  форм.] <pr:classical-stokes>

#source(88)#problem[Вывести формулу интегрирования по объему $V$, ограниченному
  замкнутой поверхностью $Sigma$:
  #enum(numbering: letter-item)[
    $
      integral.triple_V (phi Delta psi + ⟨ grad phi, grad psi ⟩) dd V
      = integral.double_Sigma phi (partial psi)/(partial bf(n)) dd sigma;
    $
  ][
    $
      integral.triple_V (phi Delta psi - psi Delta phi) dd V
      = integral.double_Sigma (phi (partial psi)/(partial bf(n))
        - psi (partial phi)/(partial bf(n))) dd sigma.
    $
  ]
  Здесь $partial \/ partial bf(n)$~— производная вдоль нормали к поверхности
  $Sigma$.] <pr:green-formulas>

#problem[Найти градиенты функций в сферических координатах:
  #enum(numbering: letter-item)[
    $u(r, theta, phi) = r^2 cos theta$;
  ][
    $u(r, theta, phi) = 3 r^2 sin theta + e^r cos phi - r$;
  ][
    $u(r, theta, phi) = cos theta \/ r^2$.
  ]
] <pr:spherical-gradients>

#problem[Доказать, что
  $
    div bf(v) = partial_i v^i + v^i partial_i ln sqrt(abs(g))
    = 1/sqrt(abs(g)) partial_i (sqrt(abs(g)) v^i).
  $
] <pr:divergence-formula>

#problem[Вычислить дивергенцию векторного поля на плоскости в: а)~полярных
  координатах; б)~эллиптических координатах; в)~параболических координатах (см.
  задачи~@pr:polar-generalized, @pr:elliptic-plane,
  @pr:parabolic-plane).] <pr:divergence-plane>

#problem[Вычислить дивергенцию векторного поля в трехмерном пространстве в:
  а)~сферических координатах; б)~цилиндрических
  координатах.] <pr:divergence-space>

#problem[Найти закон преобразования форм связности
  $
    omega_k^i = Gamma_(j k)^i dd u^j
  $
  при переходе от одной карты к другой. Заметим, что формы связности, вообще
  говоря, не образуют глобально определенную дифференциальную
  форму.] <pr:connection-forms-transformation>

#problem[Пусть на многообразии $M$ задана связность. Тогда в каждой системе
  координат определена 1-форма $gamma = Gamma_(k i)^i dd x^k$.

  а)~Доказать, что 2-форма $dd gamma$ корректно определена на всем многообразии,
  т.~е. не зависит от выбора системы координат.

  б)~Доказать, что при замене координат с якобианом $J$ к форме $gamma$
  добавляется слагаемое $dd (ln J)$.

  в)~Доказать, что для римановой связности
  $
    gamma = dd ln sqrt(det(g_(i j))).
  $
] <pr:trace-connection-form>

#problem[Пусть $M^n$~— риманово многообразие с метрикой $g_(i j)$. Доказать, что
  ковариантная производная формы объема
  $
    sqrt(det(g_(i j))) dd x^1 and dots and dd x^n
  $
  относительно римановой связности на $M^n$ равна
  нулю.] <pr:volume-form-parallel>

#source(89)#problem[Пусть $bf(F)$~— векторное поле в 3-мерной области $W$ с
  гладкой границей $partial W$, $bf(n)$~— единичный нормальный вектор к
  $partial W$. Доказать, что
  $
    integral_W (div bf(F)) dd x dd y dd z
    = integral_(partial W) ⟨ bf(n), bf(F) ⟩ dd sigma,
  $
  где $dd sigma$~— элемент площади на $partial W$, а $⟨ bf(n), bf(F) ⟩$~—
  скалярное произведение.] <pr:divergence-theorem>

#problem[В условиях предыдущей задачи доказать, что
  $
    integral_S ⟨ rot bf(F), bf(n) ⟩ dd sigma
    = integral_(partial S) (f_1 dd x_1 + f_2 dd x_2
      + f_3 dd x_3),
  $
  где $S$~— гладкая поверхность с гладкой границей $partial S$ и
  $bf(F) = (f_1, f_2, f_3)$.] <pr:stokes-theorem>

#problem[Вывести из формулы Стокса теорему Коши о вычетах.] <pr:cauchy-residues>

#problem[Пусть $p$ и $q$~— произвольные многочлены от переменных
  $z^1, dots, z^n$; $k$, $l$~— вещественные числа. Пусть существует такая
  дифференциальная форма $w$, что $dd p and w = p dd z$, $dd w = l dd z$,
  $dd q and w = k q dd z$. Доказать, что $dd (p^(-k-l) q w) = 0$. Здесь
  $dd z = dd z^1 and dots and dd z^n$.] <pr:polynomial-form-closed>

#problem[Пусть $omega = omega_(i j) dd x^i and dd x^j$~— невырожденная 2-форма
  на многообразии, $a^(k l)$~— обратный тензор, т.~е.
  $a^(k l) omega_(l i) = delta_i^k$. Доказать, что два следующих условия
  эквивалентны:
  #enum(numbering: letter-item)[
    форма $omega$ замкнута;
  ][
    операция
    $
      {f, g} = a^(k l) (partial f)/(partial x^k) (partial g)/(partial x^l),
    $
    заданная на пространстве гладких функций тензором $a^(k l)$, удовлетворяет
    тождеству Якоби.
  ]
] <pr:poisson-bracket-jacobi>

#problem[Пусть $bf(X)_1, dots, bf(X)_n$~— линейно независимые векторные поля на
  $n$-мерном многообразии, $omega^1, dots, omega^n$~— двойственные 1-формы,
  т.~е. $omega^i (bf(X)_j) = delta_j^i$. Доказать формулу
  $
    dd omega^k = -1/2 c_(i j)^k omega^i and omega^j,
  $
  где гладкие функции $c_(i j)^k$ определяются из соотношения
  $[bf(X)_i, bf(X)_j] = c_(i j)^k bf(X)_k$.] <pr:structure-equations>

#problem[Доказать, что если на многообразии существует невырожденная форма
  максимального ранга, то многообразие ориентируемо.] <pr:volume-orientable>

#problem[Пусть $omega = omega_(i j) dd x^i and dd x^j$~— невырожденная 2-форма
  на многообразии $M$. Доказать, что размерность многообразия $M$ #source(
    90,
  )четна и справедлива следующая формула:
  $
    underbrace(omega and dots and omega, n "раз")
    = plus.minus n! sqrt(det(omega_(i j))) dd x^1 and dots
    and dd x^(2 n).
  $
  Здесь $dim M = 2 n$.] <pr:symplectic-volume>

#problem[Пусть на многообразии существует невырожденная 2-форма. Доказать, что
  многообразие ориентируемо.] <pr:nondegenerate-orientable>

#problem[Пусть $theta$, $phi$~— стандартные координаты на сфере. Являются ли
  гладкими на всей сфере следующие дифференциальные формы:
  $
    dd theta, quad dd phi, quad cos theta dd theta, quad
    sin theta dd theta, quad cos theta dd phi, quad
    sin theta dd phi, quad dd theta and dd phi?
  $
  В каких случаях можно к этим формам применять формулу
  Стокса?] <pr:sphere-forms-smooth>

#problem[Пусть $Omega$~— дифференциальная $p$-форма, $omega$~— дифференциальная
  1-форма, нигде не равная нулю. Показать, что $Omega$ представляется в виде
  $Omega = theta and omega$ тогда и только тогда, когда
  $Omega and omega = 0$.] <pr:divisibility-one-form>

#problem[Пусть на многообразии $M$ задана невырожденная 2-форма. Доказать, что
  на $M$ существует тензорное поле $J$ типа $(1, 1)$, удовлетворяющее условию
  $J^2 = -E$, т.~е. $J_k^i J_m^k = -delta_m^i$. Такое поле $J$ называется _почти
  комплексной_ структурой на $M$.] <pr:almost-complex>

#problem[Показать, что ограничение формы
  $
    omega = (x dd y - y dd x)/z^2
  $
  на любой конус с центром в начале координат является замкнутой
  формой.] <pr:cone-closed-form>

#problem[Вычислить интеграл от формы
  $Omega = x^2 dd y and dd z + y^2 dd z and dd x + z^2 dd x and dd y$
  по области $D = {-1 < u < 1, -1 < v < 1}$ на поверхности $x = u + v$,
  $y = u - v$, $z = u v$. Система координат $u$, $v$ считается положительно
  ориентированной.] <pr:surface-integral>

#problem[Записать внешнюю дифференциальную форму в $RR^3 without {0}$:
  $
    Omega = (x dd y and dd z + y dd z and dd x + z dd x and dd y)
    /(x^2 + y^2 + z^2)^(3\/2)
  $
  в цилиндрических и сферических координатах. Показать, что интеграл от этой
  формы по гладкой поверхности, взаимно-однозначно и гладко проектирующейся из
  начала координат на единичную сферу, равен площади
  проекции.] <pr:solid-angle-form>

#problem[Рассмотрим форму
  $
    omega = (x dd y - y dd x)/(x^2 + y^2).
  $
  #source(91)Вычислить $dd omega$ и $integral_(x^2 + y^2 = 1) omega$. Вывести
  отсюда, что форма $omega$ замкнута, но не точна в
  $RR^2 without {0}$.] <pr:angle-form>

#problem[Пусть
  $
    omega = (x dd y and dd z + y dd z and dd x + z dd x and dd y)
    /(x^2 + y^2 + z^2)^(3\/2).
  $
  Вычислить $dd omega$. Показать, что в полупространстве $z > 0$ существует
  такая 1-форма $theta$, что $dd theta = omega$. Показать, что в
  $RR^3 without {0}$ не существует такой 1-формы $theta$, что
  $dd theta = omega$.] <pr:solid-angle-not-exact>

#problem[Доказать, что ограничение замкнутой (точной) формы многообразия $M$ на
  подмногообразие $N subset M$ является замкнутой (точной)
  формой.] <pr:restriction-closed-exact>

#problem[Доказать, что $H^0 (RR) = RR$ и $H^i (RR) = 0$ при
  $i != 0$.] <pr:cohomology-line>

#problem[Вычислить 0-мерные когомологии де Рама для произвольного гладкого
  многообразия.] <pr:zero-cohomology>

#problem[Показать, что любая форма степени $n$ на $RR^n$
  точна.] <pr:top-forms-exact>

#problem[#run-in[Лемма Пуанкаре]Доказать, что
  $
    H^* (RR^(n+1)) = H^* (RR^n).
  $
  Доказательство можно провести по следующей схеме. Пусть
  $i: RR^n -> RR^n times RR^1$ задано формулой $i: x |-> (x, 0)$, а
  $p: RR^n times RR^1 -> RR^n$ формулой $p: (x, t) |-> x$. Так как
  $p compose i = 1: RR^n -> RR^n$, то
  $i^* compose p^* = 1: H^* (RR^n) -> H^* (RR^n)$. Если показать, что
  $p^* compose i^*: H^* (RR^(n+1)) -> H^* (RR^(n+1))$ также является
  тождественным, то отсюда будет следовать, что
  $p^*: H^* (RR^n) -> H^* (RR^(n+1))$ и $i^*: H^* (RR^(n+1)) -> H^* (RR^n)$
  являются взаимно обратными изоморфизмами. Определим отображение
  $S: Omega^p (RR^n times RR^1) -> Omega^(p-1) (RR^n times RR^1)$ следующим
  образом. Форма $omega in Omega^p (RR^n times RR^1)$ однозначно представляется
  в виде суммы $omega = omega_1 + omega_2$, где форма $omega_1$ не содержит
  $dd t$, а $omega_2$~— содержит. Форма $omega_2$ имеет вид
  $p^* theta dot.c f(x, t) dd t$, где $theta in Omega^(p-1) (RR^n)$. Положим
  $S(omega) = p^* theta integral_0^t f(x, t) dd t$.

  а)~Показать, что
  $(dd S - S dd) omega = (-1)^(p-1) (1 - p^* compose i^*) omega$, где $p$~—
  степень формы $omega$.

  б)~Показать, что отображение
  $
    1 - p^* compose i^*: Omega^* (RR^n times RR^1)
    -> Omega^* (RR^n times RR^1)
  $
  переводит замкнутые формы в точные. Вывести отсюда, что
  $p^* compose i^*: H^* (RR^n times RR^1) -> H^* (RR^n times RR^1)$
  является тождественным отображением.] <pr:poincare-lemma>

#source(92)#problem[Пусть $f_t: X times [0, 1] -> Y$~— гладкое отображение,
  $omega$~— дифференциальная форма на $Y$, $dd omega = 0$. Доказать, что
  $
    f_0^* (omega) - f_1^* (omega) = dd Omega
  $
  для подходящей формы $Omega$ на $X$.] <pr:homotopy-formula>

#problem[Доказать, что если $f: X -> Y$ гомотопическая эквивалентность, т.~е.
  существует такое отображение $g: Y -> X$, что $f compose g tilde.op "id"_Y$ и
  $g compose f tilde.op "id"_X$, то $f^*: H^* (Y) -> H^* (X)$~—
  изоморфизм.] <pr:homotopy-invariance>

#problem[Доказать, что если многообразие $X$ стягиваемо, то для любой замкнутой
  формы $omega$ (т.~е. $dd omega = 0$) разрешимо уравнение
  $dd Omega = omega$.] <pr:contractible-exact>

#problem[Доказать, что $n$-мерные когомологии гладкого замкнутого $n$-мерного
  ориентируемого многообразия нетривиальны.] <pr:top-cohomology-nontrivial>

#problem[Пусть $M$~— замкнутое компактное симплектическое многообразие, т.~е. на
  нем существует невырожденная замкнутая 2-форма
  $omega = omega_(i j) dd x^i and dd x^j$. Доказать, что вторая группа
  когомологий многообразия $M$ нетривиальна.] <pr:symplectic-h2>

#problem[Пусть $M = M_1 union M_2$~— несвязная сумма двух многообразий
  одинаковой размерности. Доказать, что для всех $p$ имеется разложение в прямую
  сумму $H^p (M) = H^p (M_1) plus.o H^p (M_2)$.] <pr:disjoint-union-cohomology>

#problem[Пусть $M = M_1 union M_2$, где $M_1$ и $M_2$~— открытые
  подмногообразия, причем пересечение $M_1 inter M_2$ диффеоморфно $RR^n$.
  Доказать, что $H^p (M) = H^p (M_1) plus.o H^p (M_2)$ при
  $p > 0$.] <pr:mayer-vietoris-cell>

#problem[а)~Доказать, что замкнутая форма $omega$ на $M^n times RR^m$ точна
  тогда и только тогда, когда для некоторой точки $t in RR^m$ ограничение формы
  $omega$ на $M^n times {t}$ является точной формой.

  б)~Привести пример многообразия $M^n$ и дифференциальной формы
  $omega in Omega^p (M^n times RR^m)$ такой, что для всех $t in RR^m$
  ограничение $omega$ на $M^n times {t}$ замкнуто, но сама форма $omega$
  незамкнута.] <pr:product-exactness>

#problem[а)~Показать, что форма $omega in Omega^1 (S^1)$ точна тогда и только
  тогда, когда $integral_(S^1) omega = 0$.

  б)~Показать, что форма $omega in Omega^n (S^n)$ точна тогда и только тогда,
  когда $integral_(S^n) omega = 0$.] <pr:sphere-exact-criterion>

#problem[Доказать, что формула $omega |-> integral_(S^n) omega$ задает
  изоморфизм $H^n (S^n) = RR$.] <pr:sphere-top-cohomology>

#problem[Вычислить когомологии $S^n$.] <pr:sphere-cohomology>

#problem[Вычислить когомологии:
  #enum(numbering: letter-item)[
    тора $T^2$;
  ][
    плоскости $RR^2$ без $k$ точек;
  ][
    бутылки Клейна;
  ][
    проективной плоскости $RR P^2$;
  ][
    пространства $RR^n$ без $k$ точек.
  ]
] <pr:cohomology-examples>

#source(93)#problem[Доказать, что на сфере $S^n$, где $n > 1$, не существует
  замкнутых 1-форм, ненулевых в каждой точке
  сферы.] <pr:sphere-no-closed-nonvanishing>

#problem[Пусть $M$~— замкнутое многообразие, на котором существует невырожденная
  замкнутая 2-форма. Доказать, что
  $dim H^2 (M) > 0$.] <pr:symplectic-h2-positive>

#problem[а)~Пусть $bf(X)_1$, $bf(X)_2$, $bf(X)_3$~— попарно коммутирующие
  векторные поля на сфере $S^3$. Доказать, что они не могут быть линейно
  независимыми во всех точках сферы.

  б)~Привести пример двух векторных полей на сфере $S^3$, линейно независимых в
  каждой точке и коммутирующих друг с другом.] <pr:commuting-fields-s3>

#problem[#run-in[Теорема Брауэра]

  а)~Доказать, что не существует непрерывного отображения
  $r: overline(D)^n -> partial overline(D)^n = S^(n-1)$, неподвижного на точках
  сферы $S^(n-1)$. Для этого рассмотреть композицию $r$ и
  $i: S^(n-1) -> overline(D)^n$ (вложение $S^(n-1)$ на граничную сферу шара
  $D^n$) и отображение, которое оно индуцирует в когомологиях сферы. Здесь
  $overline(D)^n$~— замкнутый шар.

  б)~Доказать, что у всякого непрерывного отображения шара $overline(D)^n$ в
  себя обязательно существует неподвижная точка.] <pr:brouwer>

#problem[Рассмотрим сферу $S^2$ и экватор $S^1$ на ней. Доказать, что не
  существует непрерывного отображения $S^2 -> S^1$, неподвижного на
  $S^1$.] <pr:equator-no-retraction>

#problem[а)~Доказать, что не существует непрерывного отображения $f: S^2 -> S^1$
  такого, что $f(-x) = -f(x)$ для всех $x in S^2$.

  б)~Пусть $f: S^2 -> RR^2$~— непрерывное отображение такое, что $f(-x) = -f(x)$
  для всех $x in S^2$. Доказать, что существует точка $x in S^2$, в которой
  $f(x) = 0$.] <pr:borsuk-ulam-plane>

#problem[Пусть $M$~— компактное ориентируемое многообразие с границей
  $partial M$. Доказать, что не существует непрерывного отображения
  $M -> partial M$, неподвижного на границе. Доказательство можно провести по
  аналогии с теоремой Брауэра.] <pr:boundary-no-retraction>
