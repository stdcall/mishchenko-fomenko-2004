#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:surface-geodesics>)
#source(300)

#answer[@pr:geodesic-curvature-formula][По теореме Менье радиус кривизны $R$
  кривой $gamma$ в некоторой точке равен проекции радиуса геодезической кривизны
  $R_g = 1\/k_g$ на соприкасающуюся плоскость кривой $gamma$, т.~е.
  $R = abs(R_g cos theta)$. Вектор $bf(e) = bf(v) times bf(m)$~— единичный
  вектор, лежащий в касательной плоскости к поверхности и ортогональный к кривой
  $gamma$, вектор $bf(n)$~— единичный вектор главной нормали кривой $gamma$.
  Отсюда $abs(cos theta) = lr(| ⟨ bf(e), bf(n) ⟩ |)$ и, следовательно,
  $
    k_g = k abs(cos theta) = k lr(| ⟨ bf(e), bf(n) ⟩ |)
    = lr(| ⟨ bf(e), dot(bf(v)) ⟩ |)
    = lr(| ⟨ bf(v) times bf(m), dot(bf(v)) ⟩ |)
    = lr(| ⟨ bf(m) times dot(bf(r)), dot.double(bf(r)) ⟩ |).
  $
] <ans:geodesic-curvature-formula>

#answer[@pr:cylinder-geodesics][Предположим, что прямолинейные образующие
  параллельны оси $O z$. Тогда уравнение поверхности можно взять в виде
  $
    bf(r)(u, v) = f(u) bf(e)_1 + phi(u) bf(e)_2 + v bf(e)_3,
  $
  где $u$~— натуральный параметр направляющей линии. Будем искать уравнение
  геодезической в виде #symbolic-display($*$, $ v = v(u). $) <eq:geodesic-graph>
  Тогда
  $
         bf(m) & = [bf(r)_u times bf(r)_v] = phi' bf(e)_1 - f' bf(e)_2, \
      dd bf(r) & = (f' bf(e)_1 + phi' bf(e)_2 + v' bf(e)_3) dd u, \
    dd^2 bf(r) & = (f'' bf(e)_1 + phi'' bf(e)_2 + v'' bf(e)_3) dd u^2,
  $
  и уравнение для определения геодезических линий имеет вид (см.
  задачу~@pr:geodesic-equation-triple)
  $
    mat(
      delim: "|",
      phi', -f', 0;
      f', phi', v';
      f'', phi'', v''
    ) = 0,
  $
  или
  $
    (phi'^2 + f'^2) v'' - (phi' phi'' + f' f'') v' = 0.
  $
  Но $phi'^2 + f'^2 = 1$, следовательно,
  $
    phi' phi'' + f' f'' = 1/2 (phi'^2 + f'^2)' = 0.
  $
  Таким образом, $v'' = 0$, т.~е. $v = c_1 u + c_2$. Векторное уравнение
  семейства геодезических имеет вид
  $
    bi(rho)(u) = f(u) bf(e)_1 + phi(u) bf(e)_2 + (c_1 u + c_2) bf(e)_3.
  $
  Заметим, что
  $
    cos theta = cos (hat(bi(rho)_u\, bf(e)_3)) = c_1/sqrt(1 + c_1^2).
  $
  #source(301)Следовательно, найденные геодезические являются обобщенными
  винтовыми линиями. Кроме того, геодезическими являются прямолинейные
  образующие. Они не вошли в найденное семейство геодезических, поскольку
  уравнения прямолинейных образующих нельзя представить в
  виде~@eq:geodesic-graph.] <ans:cylinder-geodesics>

#answer[@pr:round-cone-geodesics][Уравнения геодезических имеют вид
  $
    bf(r)(v) = ((C cos v)/(sin((C_1 plus.minus v)\/sqrt(2))),
      (C sin v)/(sin((C_1 plus.minus v)\/sqrt(2))),
      C/(sin((C_1 plus.minus v)\/sqrt(2)))).
  $
] <ans:round-cone-geodesics>

#answer[@pr:cone-geodesics][Рассмотрим параметрическое уравнение конуса в виде
  $bf(r)(u, v) = u bi(rho)(v)$ и будем считать, что $abs(bi(rho)) = 1$,
  $abs(bi(rho)') = 1$. Тогда уравнения геодезических будут иметь вид
  $bf(r)(v) = C_1/(sin(C - v)) bi(rho)(v)$.] <ans:cone-geodesics>

#answer[@pr:cone-self-intersecting-geodesic][Доказательство получается из
  рассмотрения развертки конуса, на которой геодезические являются отрезками
  прямых. Замкнутые геодезические на конусе имеют вид, показанный на
  рис.~@fig:cone-geodesic. В точке самопересечения геодезическая пересекает саму
  себя под углом, отличным от 0 и $pi$. Этот угол зависит только от угла при
  вершине конуса.] <ans:cone-self-intersecting-geodesic>

#answer[@pr:helicoid-geodesics][$v = C_1 + integral (C dd u)/sqrt(
    (u^2 + h^2)(u^2 + h^2 - C^2)
  )$.] <ans:helicoid-geodesics>

#answer[@pr:liouville-surface][Будем рассматривать $v$ как функцию $u$ вдоль
  геодезической.

  Символы Кристоффеля имеют вид (см. задачу~@pr:christoffel-conformal)
  $
    & Gamma_11^1 = (phi'_u)/(2(phi + psi)), quad
    && Gamma_12^1 = Gamma_21^1 = (psi'_v)/(2(phi + psi)), quad
    && Gamma_22^1 = -(phi'_u)/(2(phi + psi)), \
    & Gamma_11^2 = -(psi'_v)/(2(phi + psi)), quad
    && Gamma_12^2 = Gamma_21^2 = (phi'_u)/(2(phi + psi)), quad
    && Gamma_22^2 = (psi'_v)/(2(phi + psi)).
  $
  Отсюда получаем уравнения геодезических:
  $
    2(psi + phi) (dd^2 v)/(dd u^2) & = (dd psi)/(dd v)
    - 2 (dd phi)/(dd u) (dd v)/(dd u) - (dd psi)/(dd v) ((dd v)/(dd u))^2, \
    0 & = (dd phi)/(dd u) + 2 (dd psi)/(dd v) (dd v)/(dd u)
    - (dd phi)/(dd u) ((dd v)/(dd u))^2.
  $
  Умножим второе уравнение на $(dd v)/(dd u)$ и прибавим к первому уравнению,
  получим
  $
    2(psi + phi) (dd^2 v)/(dd u^2) = (dd psi)/(dd v)
    - (dd phi)/(dd u) (dd v)/(dd u) + (dd psi)/(dd v) ((dd v)/(dd u))^2
    - (dd phi)/(dd u) ((dd v)/(dd u))^3.
  $
  #source(302)Легко видеть, что это условие равносильно равенству
  $
    dd/(dd u) ((psi - phi(dd v\/dd u)^2)/(1 + (dd v\/dd u)^2)) = 0.
  $
  Интегрируя это равенство, получаем искомые уравнения.] <ans:liouville-surface>

#answer[@pr:revolution-conformal-parameter][$dot.double(phi)
  + 2 (rho'(tau))/(rho(tau)) dot(phi) dot(tau) = 0$,\
  $dot.double(tau) + (rho'(tau))/(rho(tau))
  (dot(tau)^2 - dot(phi)^2) = 0$.] <ans:revolution-conformal-parameter>

#answer[@pr:constant-angle-geodesic][#run-in[Указание] Воспользоваться теоремой
  Клеро.] <ans:constant-angle-geodesic>

#answer[@pr:helix-geodesic-curvature][а)~$a/(a^2 + h^2)$;
  б)~0.] <ans:helix-geodesic-curvature>

#answer[@pr:helicoid-line-curvature][
  $(sh v)/(sqrt(2) ch^2 v)$.
] <ans:helicoid-line-curvature>

#answer[@pr:ch-metric-line-curvature][Геодезическая кривизна
  равна~1.] <ans:ch-metric-line-curvature>

#answer[@pr:revolution-geodesic-curvature][Геодезическая кривизна меридианов
  равна 0, а параллелей равна
  $(f'(u))/(f(u) sqrt(1 + f'^2 lr((u))))$.] <ans:revolution-geodesic-curvature>

#answer[@pr:orthogonal-coordinate-curvature][
  Геодезическая кривизна линий $v = "const"$ равна
  $1/sqrt(E G) (partial sqrt(E))/(partial v)$, а линий $u = "const"$ равна
  $1/sqrt(E G) (partial sqrt(G))/(partial u)$.
] <ans:orthogonal-coordinate-curvature>
