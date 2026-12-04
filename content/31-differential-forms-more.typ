#import "main-defs.typ": *
#import "statements.typ": *
#section[Дифференциальные формы] <sec:differential-forms-more>

#problem[Вычислить геодезическую кривизну $k_g$ кривой $x = x(s)$, $y = y(s)$,
  $z = z(s)$, расположенной на сфере радиуса $R$, и вывести отсюда следующую
  формулу для нахождения площади $S$ области на сфере, ограниченной замкнутой
  линией $L$:
  $
    S = (2 pi plus.minus integral.cont_L sqrt(k^2 - 1/R^2) dd s)
    R^2.
  $
  Здесь $k$~— кривизна кривой. Обратим внимание, что при интегрировании следует
  учитывать знак геодезической кривизны $k_g = sqrt(k^2 - 1/R^2)$. А именно,
  если вектор геодезической кривизны направлен внутрь области, то берется знак
  «$-$»; в противном случае #source(205)берется знак «$+$». Впрочем, это правило
  автоматически учитывается формулой для геодезической кривизны
  $k_g = ((bf(r)', bf(r)'', bf(n)))/abs(bf(r)')^3$ (см.
  задачу~@pr:geodesic-curvature-formula).] <pr:spherical-area-formula>

#problem[Найти $integral_M omega$ в следующих случаях:
  #enum(numbering: letter-item)[
    $omega = (x + y) dd x + (x - y) dd y$, $M: x^2/a^2 + y^2/b^2 = 1$;
  ][
    $omega = (2 a - y) dd x + x dd y$, $M: x = a(t - sin t)$,
    $y = a(1 - cos t)$, $0 <= t <= 2 pi$;
  ][
    $omega = (y^2 - z^2) dd x + 2 y z dd y - x^2 dd z$, $M: x = t$, $y = t^2$,
    $z = t^3$, $0 <= t <= 1$;
  ][
    $omega = y dd x + z dd y + x dd z$, $M: x = a cos t$, $y = a sin t$,
    $z = b t$, $0 <= t <= 2 pi$;
  ][
    $omega = (y + z) dd x + (x + z) dd y + (x + y) dd z$, $M: x = a sin^2 t$,
    $y = 2 a cos t sin t$, $z = a cos^2 t$, $0 <= t <= 2 pi$;
  ][
    $omega = (y - z) dd x + (z - x) dd y + (x - y) dd z$, $M: x^2 + y^2 = a^2$,
    $x/a + z/h = 1$;
  ][
    $omega = (y^2 + z^2) dd x + (x^2 + z^2) dd y
    + (x^2 + y^2) dd z$, $M: x^2 + y^2 + z^2 = 2 R x$, $x^2 + y^2 = R x$;
  ][
    $omega = (y - z) dd y and dd z + (z - x) dd z and dd x
    + (x - y) dd x and dd y$, $M: x^2 + y^2 + z^2 = 1$;
  ][
    $omega = x dd y and dd z + y dd z and dd x + z dd x and dd y$,
    $M: x^2 + y^2 + z^2 = a^2$;
  ][
    $omega = (dd y and dd z)/x + (dd z and dd x)/y + (dd x and dd y)/z$,
    $M: x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$.
  ]
  Поверхности ориентировать внешней нормалью. В пункте а) кривая ориентирована
  против часовой стрелки, в е) и ж)~— против часовой стрелки, если смотреть с
  положительного направления оси $O x$.] <pr:form-integrals>

#problem[Вычислить поверхностный интеграл
  $integral.double phi (partial psi)/(partial n) dd sigma$ для следующих
  замкнутых поверхностей $Sigma$:
  #enum(numbering: letter-item)[
    для $phi = z^2$, $psi = x^2 + y^2 - z^2$, если $Sigma$ ограничивает область
    $x^2 + y^2 + z^2 <= 1$ и $y >= 0$;
  ][
    для $phi = 2 x^2$, $psi = x^2 + z^2$, если $Sigma$ ограничивает область
    $x^2 + y^2 <= 1$ и $0 <= z <= 1$;
  ][
    для $phi = psi = (x + y + z)/sqrt(3)$, если $Sigma$ есть сфера
    $x^2 + y^2 + z^2 = r^2$;
  ][
    #source(206)для $phi = 1$, $psi = e^x sin y + e^y sin x + z$, если $Sigma$
    есть трехосный эллипсоид $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$.
  ]

  Здесь через $partial/(partial n)$ обозначена производная в направлении внешней
  нормали к поверхности.] <pr:normal-derivative-integrals>

#problem[Найти градиенты следующих функций в цилиндрических координатах:
  #enum(numbering: letter-item)[
    $u = rho^2 + 2 rho cos phi - e^z sin phi$;
  ][
    $u = rho cos phi + z sin^2 phi - e^rho$.
  ]
] <pr:cylindrical-gradients>

#problem[Найти $div bf(X)$ в цилиндрических координатах для следующих векторных
  полей:
  #enum(numbering: letter-item)[
    $bf(X) = (rho, z sin phi, e phi cos z)$;
  ][
    $bf(X) = (phi arctg rho, 2, -z^2 e^z)$.
  ]
] <pr:cylindrical-divergence>

#problem[Найти дивергенцию векторного поля
  $
    bf(X) = (r^2, -2 cos^2 phi, phi/(r^2 + 1))
  $
  в сферических координатах.] <pr:spherical-divergence>

#problem[Найти ротор следующих векторных полей в сферических координатах:
  #enum(numbering: letter-item)[
    $bf(X) = (2 r + alpha cos phi, -alpha sin theta, r cos theta)$,
    $alpha = "const"$;
  ][
    $bf(X) = (r^2, 2 cos theta, -phi)$.
  ]
] <pr:spherical-curl>

#problem[Проверить, что следующие векторные поля в сферических координатах
  $(r, theta, phi)$ являются потенциальными:
  #enum(numbering: letter-item)[
    $bf(X) = (2 cos theta \/ r^3, sin theta \/ r^3, 0)$;
  ][
    $bf(X) = (f(r), 0, 0)$.
  ]
] <pr:spherical-potential-check>

#problem[Найти потенциалы следующих векторных полей в цилиндрических координатах
  $(rho, phi, z)$:
  #letter-columns(columns: 3)[$bf(X) = (1, 1/rho, 1)$;][$bf(X)
    = (rho, phi/rho, z)$;][$bf(X) = (phi z, z, rho phi)$;]
  #enum(numbering: letter-item, start: 4)[
    $bf(X) = (e^rho sin phi, (e^rho cos phi)/rho, 2 z)$;
  ][
    $bf(X) = (phi cos z, cos z, -rho phi sin z)$.
  ]
] <pr:cylindrical-potentials>

#problem[Найти потенциалы следующих векторных полей в сферических координатах
  $(r, theta, phi)$:
  #letter-columns[$bf(X) = (theta, 1, 0)$;][$bf(X)
    = (2 r, 1/r, 1/(r sin theta))$;]
  #enum(numbering: letter-item, start: 3)[
    $bf(X) = (phi^2/2, theta/r, phi/(sin theta))$;
  ][
    #source(207)$bf(X) = (cos phi sin theta, cos phi cos theta, -sin phi)$;
  ][
    $bf(X) = (e^r sin theta, (e^r cos theta)/r,
      (2 phi)/((1 + phi^2) r sin theta))$.
  ]
] <pr:spherical-potentials>

#problem[Вычислить циркуляцию векторного поля
  $
    bf(X) = (r, 0, (R + r) sin theta)
  $
  в сферических координатах по окружности
  ${r = R, theta = pi\/2}$.] <pr:spherical-circulation>

#problem[Вычислить линейный интеграл векторного поля $bf(X)$ вдоль линии $L$,
  заданной в цилиндрических координатах, если:
  #enum(numbering: letter-item)[
    $bf(X) = (z, rho phi, cos phi)$, $L$~— отрезок прямой:
    ${rho = a, phi = 0, 0 <= z <= 1}$;
  ][
    $bf(X) = (rho, 2 rho phi, z)$, $L$~— полуокружность:
    ${rho = 1, z = 0, 0 <= phi <= pi}$;
  ][
    $bf(X) = (e^rho cos phi, rho sin phi, rho)$, $L$~— винтовая линия:
    ${rho = R, z = phi, 0 <= phi <= 2 pi}$;
  ][
    $bf(X) = (z, rho z, rho)$, $L$~— окружность: ${rho = 1, z = 0}$;
  ][
    $bf(X) = (rho sin phi, -rho^2 z, rho^2)$, $L$~— окружность:
    ${rho = R, z = R}$;
  ][
    $bf(X) = (z cos phi, rho, phi^2)$, $L: {rho = sin phi, z = 1}$.
  ]
] <pr:cylindrical-line-integrals>

#problem[Вычислить линейный интеграл векторного поля $bf(X)$ вдоль линии $L$,
  заданного в сферических координатах, если:
  #enum(numbering: letter-item)[
    $bf(X) = (4 r^3 tg phi\/2, theta phi, cos^2 phi)$,
    $L: {phi = pi\/2, theta = pi\/4, 0 <= r <= 1}$;
  ][
    $bf(X) = (sin^2 theta, sin theta, r phi theta)$,
    $L: {phi = pi\/2, r = 1\/sin theta, pi\/4 <= theta <= pi\/2}$;
  ][
    $bf(X) = (r theta, 0, r sin theta)$,
    $L: {r = 1, theta = pi\/4, 0 <= phi <= 2 pi}$;
  ][
    $bf(X) = (r sin theta, theta e^theta, 0)$,
    $L: {r = sin phi, theta = pi\/2, 0 <= phi <= pi}$;
  ][
    $bf(X) = (0, 0, r phi theta)$, $L$~— контур, ограничивающий полудиск:
    ${r <= R, phi = pi\/4}$;
  ][
    $bf(X) = (r, 0, (R + r) sin theta)$, $L: {r = R, theta = pi\/2}$;
  ][
    $bf(X) = (e^r cos theta, 2 theta cos phi, phi)$,
    $L: {r = 1, theta = 0, 0 <= phi <= pi}$.
  ]
] <pr:spherical-line-integrals>

#problem[Найти поток векторного поля $bf(X)$ через поверхность $S$, заданного в
  цилиндрических координатах, если:
  #enum(numbering: letter-item)[
    $bf(X) = (rho, -cos phi, z)$, $S$ ограничивает область
    ${rho <= 2, 0 <= z <= 2}$;
  ][
    $bf(X) = (rho, rho phi, -2 z)$, $S$ ограничивает область
    ${rho <= 1, 0 <= phi <= pi\/2, -1 <= z <= 1}$.
  ]
] <pr:cylindrical-flux>

#problem[Найти поток векторного поля $bf(X)$ через поверхность $S$, заданного в
  сферических координатах, если:
  #enum(numbering: letter-item)[
    $bf(X) = (1\/r^2, 0, 0)$, $S$ окружает начало координат;
  ][
    $bf(X) = (r, r sin theta, -3 r phi sin theta)$, $S$ ограничивает область
    ${r <= R, theta <= pi\/2}$;
  ][
    #source(208)$bf(X) = (r^2, 0, R^2 cos phi)$, $S: {r = R}$;
  ][
    $bf(X) = (r, 0, 0)$, $S$ ограничивает область ${r <= R, theta <= pi\/2}$;
  ][
    $bf(X) = (r^2, 0, R^2 r sin theta cos phi)$, $S$ ограничивает область
    ${r <= R, 0 <= phi <= pi\/2, theta <= pi\/2}$.
  ]
] <pr:spherical-flux>

#problem[Доказать, что биинвариантные формы на группе Ли
  замкнуты.] <pr:biinvariant-forms-closed>
