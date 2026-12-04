#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:riemannian-metric>)

#answer[@pr:first-form-surfaces][а)~$a^2 (cos^2 v dd u^2 + dd v^2)$; \
  б)~$(a^2 sin^2 u + b^2 cos^2 u) cos^2 v dd u^2
  + 2 (a^2 - b^2) sin u cos u sin v cos v dd u dd v +$#rest[$+
  ((a^2 cos^2 u + b^2 sin^2 u) sin^2 v + c^2 cos^2 v) dd v^2;$] \
  в)~$v^2 (a^2 sin^2 u + b^2 cos^2 u) dd u^2
  + 2 (b^2 - a^2) v sin u cos u dd u dd v +$#rest[$+
  (a^2 cos^2 u + b^2 sin^2 u + c^2) dd v^2;$] \
  г)~$(a^2 sin^2 u + b^2 cos^2 u) dd u^2
  + c^2 dd v^2$.] <ans:first-form-surfaces>

#source(265)#answer[@pr:first-form-curve-surfaces][а)~$dd s^2
  + 2 ⟨ bf(v), bf(e) ⟩ dd s dd lambda
  + ⟨ bf(e), bf(e) ⟩ dd lambda^2$;

  б)~$v^2 dd s^2 + 2 v ⟨ bf(v), bi(rho) ⟩ dd s dd v
  + ⟨ bi(rho), bi(rho) ⟩ dd v^2$;

  в)~$abs(bf(v) + lambda (dd bf(e))/(dd s))^2 dd s^2
  + 2 ⟨ bf(e), bf(v) ⟩ dd s dd lambda + dd lambda^2$;

  г)~$((1 - k cos phi)^2 + kappa.alt^2) dd s^2
  + 2 kappa.alt dd s dd phi + dd phi^2$;

  д)~$phi^2 dd u^2 + (phi'^2 + psi'^2) dd v^2$;
  е)~$(a + b cos v)^2 dd u^2 + b^2 dd v^2$;

  ж)~$dd u^2 + (u^2 + a^2) dd v^2$;
  з)~$((1 - lambda k)^2 + kappa.alt^2 lambda^2) dd s^2 + dd lambda^2$;

  и)~$(1 + lambda^2 kappa.alt^2) dd s^2 + dd lambda^2$.
  к)~$a^2 ch^2 z/a dd phi^2 + ch^2 z/a dd z^2$.] <ans:first-form-curve-surfaces>

#answer[@pr:beltrami-first-form][$a^2 ctg^2 u dd u^2
  + a^2 sin^2 u dd v^2$.] <ans:beltrami-first-form>

#answer[@pr:angle-on-paraboloid][$cos theta = 2/3$.] <ans:angle-on-paraboloid>

#answer[@pr:angle-plane-metric][$cos theta = 7/9$.] <ans:angle-plane-metric>

#answer[@pr:angle-helicoid-lines][$cos theta
  = (1 - a^2)/(1 + a^2)$.] <ans:angle-helicoid-lines>

#answer[@pr:angle-matrix-metric][$cos theta
  = -sqrt(7)/sqrt(11)$.] <ans:angle-matrix-metric>

#answer[@pr:metric-diagonal-length][$l = pi R$.] <ans:metric-diagonal-length>

#answer[@pr:disc-metric-circles][а)~$l = pi R$;
  б)~$l_alpha = 2 pi R sqrt(alpha)$; $theta = pi/2$.] <ans:disc-metric-circles>

#answer[@pr:disc-metric-diameter][$l = pi R$.] <ans:disc-metric-diameter>

#answer[@pr:plane-metric-circles][$l = 2 pi sqrt(alpha)$;
  $theta = pi/2$.] <ans:plane-metric-circles>

#answer[@pr:angle-right-helicoid][$cos theta
  = (2 - 4 a^2)/sqrt((4 + a^2)(1 + 16 a^2))$.] <ans:angle-right-helicoid>

#answer[@pr:enneper-coordinate-angle][$pi\/2$.] <ans:enneper-coordinate-angle>

#answer[@pr:paraboloid-bisectors][$v = plus.minus (sqrt(u^2 + 1)
    + ln (sqrt(u^2 + 1) - 1)/u) + "const"$.] <ans:paraboloid-bisectors>

#answer[@pr:constant-angle-curves][$v = tg theta dot ln (u + sqrt(u^2 - a^2))
  + "const"$.] <ans:constant-angle-curves>

#answer[@pr:paraboloid-orthogonal-curves][Два семейства кривых:
  #enum(numbering: letter-item)[$y^2 + z^2 = "const"$, $x y = a z$;][$x^2
    + z^2 = "const"$, $x y = a z$.]
] <ans:paraboloid-orthogonal-curves>

#answer[@pr:loxodrome][Пусть уравнение сферы имеет вид
  $
    bf(r) = (a cos v cos u, a cos v sin u, a sin v).
  $
  Уравнение локсодромии:
  $
    u = tg theta dot ln (tg (pi/4 + v/2)),
  $
  #source(266)где $theta$~— данный угол,
  $
    bf(v) = cos theta (-sin v cos u - sin u tg theta,
      -sin v sin u + cos u tg theta, cos v),
  $
  $
    bf(n) & = (cos theta)/sqrt(1 + tg^2 theta\/cos^2 v) lr(
              \(-cos u cos v
              + tg v sin u tg theta - (cos u)/(cos v) tg^2 theta\,
            ) \
          & quad quad quad quad lr(
              -sin u cos v - tg v cos u tg theta
              - (sin u)/(cos v) tg^2 theta\, -sin v\)
            ),
  $
  $
    bf(b) = ((sin u, -cos u, tg theta\/cos v))
    / sqrt(1 + tg^2 theta\/cos^2 v);
  $
  $
    k = (cos theta)/a sqrt(1 + (tg^2 theta)/(cos^2 v)), quad
    kappa.alt = (tg theta)/(a (cos^2 v + tg^2 theta)).
  $
] <ans:loxodrome>

#answer[@pr:curvilinear-triangle][а)~Кривые $u = a v^2\/2$, $u = -a v^2\/2$ и
  $v = 1$ пересекаются в точках $A$ $(u = 0, v = 0)$, $B$ $(u = a\/2, v = 1)$,
  $C$ $(u = -a\/2, v = 1)$. При этом дифференциалы криволинейных координат на
  этих кривых связаны следующими соотношениями: $dd u = a v dd v$,
  $dd u = -a v dd v$, $dd v = 0$
  $
    "на кривой" A B & quad ("уравнение" u = (a v^2)/2); \
    "на кривой" A C & quad ("уравнение" u = -(a v^2)/2); \
    "на кривой" B C & quad ("уравнение" v = 1).
  $
  Подставляя эти соотношения в первую квадратичную форму, получаем:
  $
    "на кривой" A B & quad dd s^2 = a^2 (v^4/4 + v^2 + 1) dd v^2,
    && quad dd s = a (v^2/2 + 1) dd v; \
    "на кривой" A C & quad dd s^2 = a^2 (v^4/4 + v^2 + 1) dd v^2,
    && quad dd s = a (v^2/2 + 1) dd v; \
    "на кривой" B C & quad dd s^2 = dd u^2, && quad dd s = dd u.
  $
  Остается взять интеграл в пределах, определяемых координатами точек $A$, $B$,
  $C$:
  $
    A B = A C = a integral_(v=0)^(v=1) (v^2/2 + 1) dd v = (7 a)/6, quad
    C B = integral_(u=-a\/2)^(u=a\/2) dd u = a.
  $
  Итак, периметр треугольника равен $(10 a)/3$;

  #source(267)б)~$cos A = 1$, $cos B = cos C = 2/3$, т.~е. $A = 0$,
  $B = C = arccos 2/3$;

  в)~$S = a^2 (2/3 - sqrt(2)/3 + ln (1 + sqrt(2)))$.] <ans:curvilinear-triangle>

#answer[@pr:helicoid-triangle][а)~$(v_0^2 + sh^2 v_0)\/4$; б)~$v_0$, $sh v_0$,
  $sqrt(2) sh v_0$; в)~$pi\/2$, $pi\/4$, $pi\/4$.] <ans:helicoid-triangle>

#answer[@pr:spherical-lune-area][$S = 2 alpha R^2$, где $R$~— радиус
  сферы.] <ans:spherical-lune-area>

#answer[@pr:torus-area][$4 pi^2 r R$.] <ans:torus-area>

#answer[@pr:conformal-area-isometry][Пусть отображение $f: X -> Y$ задано в
  локальных координатах уравнениями $y^1 = y^1 (x^1, x^2)$,
  $y^2 = y^2 (x^1, x^2)$. Пусть квадратичные формы $g = g_(i j) dd x^i dd x^j$ и
  $h = h_(i j) dd y^i dd y^j$ определяют римановы метрики на $X$ и $Y$
  соответственно. Отображение $f$ индуцирует на $X$ риманову метрику
  $
    h' = h'_(i j) (x) dd x^i dd x^j
    = h_(k l) (y(x)) (partial y^k (x))/(partial x^i)
    (partial y^l (x))/(partial x^j) dd x^i dd x^j.
  $
  Конформность отображения $f$ равносильна тому, что метрики $g$ и $h'$ на $X$
  конформно эквивалентны, т.~е. угол между пересекающимися кривыми по отношению
  к метрике $g$ равен углу между ними по отношению к метрике $h'$. Отсюда
  следует существование конформного множителя $lambda(x) > 0$, гладко зависящего
  от точки и связывающего коэффициенты метрик равенством
  $h'_(i j) (x) = lambda(x) g_(i j) (x)$. Индуцированная отображением $f$ форма
  площади на $X$ равна
  $dd sigma' = sqrt(det h'(x)) dd x^1 and dd x^2 = lambda(x) dd sigma$. Так как
  $f$ сохраняет площадь, $dd sigma = dd sigma'$, откуда $lambda = 1$.
  Следовательно, $h' = g$, т.~е. $f$ является локальной
  изометрией.] <ans:conformal-area-isometry>

#answer[@pr:sphere-conformal-poles][Пусть
  $S in.rev (x, y, z) |-> (x_1, y_1, z_1) in S$. При стереографической проекции
  с северного полюса на экваториальную плоскость $P$ с координатами $xi$, $eta$
  имеем:
  $
    xi = x/(1 - z), quad eta = y/(1 - z)
  $
  и
  $
    x_1 = (2 xi_1)/(1 + xi_1^2 + eta_1^2), quad
    y_1 = (2 eta_1)/(1 + xi_1^2 + eta_1^2), quad
    z_1 = (xi_1^2 + eta_1^2 - 1)/(1 + xi_1^2 + eta_1^2).
  $
  Так как конформное отображение сферы на себя порождает конформное отображение
  плоскости $P$ на себя с сохранением нуля и бесконечности, то
  $zeta_1 = xi_1 + i eta_1 = a zeta = a (xi + i eta)$, где $a$~— ненулевое
  комплексное число. Остается подставить в вышеприведенную формулу вместо $xi_1$
  и $eta_1$ их значения через $xi(x, y)$ и
  $eta(x, y)$.] <ans:sphere-conformal-poles>

#source(268)#answer[@pr:paraboloid-deformation-area][Метрика гиперболического
  параболоида задается матричнозначной функцией
  $
    G = mat(1 + u^2, -u v; -u v, 1 + v^2),
  $
  поэтому форма площади равна
  $
    dd sigma = sqrt(det G) dd u and dd v
    = sqrt(1 + u^2 + v^2) dd u and dd v.
  $
  Деформация индуцирует метрику, задаваемую матрицей
  $
    G' = mat(
      1 + (u sin t + v cos t)^2,
      (u sin t + v cos t)(u cos t - v sin t);
      (u sin t + v cos t)(u cos t - v sin t),
      1 + (u cos t - v sin t)^2
    );
  $
  индуцированная форма площади равна
  $
    dd sigma' = sqrt(det G') dd u and dd v
    = sqrt(1 + u^2 + v^2) dd u and dd v.
  $
  Таким образом, $dd sigma = dd sigma'$, т.~е. данная деформация сохраняет
  площадь.] <ans:paraboloid-deformation-area>

#answer[@pr:helicoid-catenoid][$bf(R)(u, v) = (sqrt(a^2 + u^2) cos v,
    sqrt(a^2 + u^2) sin v, a ln (u + sqrt(a^2 + u^2))/a)$, \
  или $bf(R)(z, phi) = (a ch z/a cos phi, a ch z/a sin phi, z)$. Это катеноид
  (поверхность вращения цепной линии $x = a ch z/a$).] <ans:helicoid-catenoid>

#answer[@pr:conoid-hyperboloid][Метрика коноида:
  $2 dd rho^2 + 2 dd rho dd v + (rho^2 + 1) dd v^2$; метрика гиперболоида
  вращения: $(2 r^2 - 1)/(r^2 - 1) dd r^2 + r^2 dd phi^2$. Остается проверить,
  что при указанном соответствии точек вторая метрика принимает вид первой
  метрики.] <ans:conoid-hyperboloid>

#answer[@pr:screw-surface-logarithmic][#run-in[Указание]Первое из уравнений,
  определяющих соответствие точек, имеет вид
  $r^2 = rho^2 + a^2$.] <ans:screw-surface-logarithmic>

#answer[@pr:screw-surface-revolution][Метрика винтовой поверхности:
  $
    (1 + F'(u)^2) dd u^2 + 2 a F' dd u dd v + (u^2 + a^2) dd v^2.
  $
  Метрика поверхности вращения $bf(r) = (r cos phi, r sin phi, G(r))$ равна
  $
    (1 + G'(r)^2) dd r^2 + r^2 dd phi^2.
  $
  Пусть соответствие точек устанавливается уравнениями $r^2 = u^2 + a^2$,
  $phi = v + H(u)$. Оно определяет локальную изометрию, если в координатах
  $(u, v)$ вторая метрика принимает вид первой. Отсюда получаем условие #source(
    269,
  )на функции $G$ и $H$:
  $
    G'(r)^2 = F'(u)^2 + a^2/u^2, quad H'(u) = a/(u^2 + a^2) F'(u).
  $
] <ans:screw-surface-revolution>

#answer[@pr:cylinder-locally-flat][#run-in[Указание]Взять уравнение
  цилиндрической поверхности в виде $bf(r) = gamma + v bf(e)$, где $bf(e)$~—
  постоянный вектор единичной длины, $gamma(s)$~— кривая, параметризованная
  натуральным параметром и лежащая в плоскости, ортогональной вектору $bf(e)$.
  Сравните первую квадратичную форму этой поверхности с квадратичной формой
  плоскости.] <ans:cylinder-locally-flat>

#answer[@pr:cone-locally-flat][#run-in[Указание]Взять уравнение конической
  поверхности в виде $bf(r) = v bf(e)(u)$, где $abs(bf(e)(u)) = 1$, и сравнить
  ее первую квадратичную форму с квадратичной формой плоскости в полярных
  координатах.] <ans:cone-locally-flat>

#answer[@pr:cylinder-cone-isometry][Нет, так как краям цилиндрической
  поверхности и соответствующей области $D$ на конической поверхности на их
  развертке на плоскость должны соответствовать отрезки кривых одинаковой длины,
  что невозможно осуществить для развертки конуса.] <ans:cylinder-cone-isometry>
