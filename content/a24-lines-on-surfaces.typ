#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:lines-on-surfaces>)

#answer[@pr:conjugate-family-equation][Продифференцируем уравнение, задающее
  данное семейство линий. Получим $c = (u dd u)/(v dd v)$. Подставим это
  выражение для $c$ в уравнение семейства. Получим дифференциальное уравнение
  линий семейства: $(dd v)/(dd u) = (1 + v^2)/(u v)$. Подставляя в
  дифференциальное уравнение, определяющее сопряженное семейство
  $
    L dd u thin delta u + M(dd u thin delta v + dd v thin delta u)
    + N dd v thin delta v = 0,
  $
  получим $(delta v)/(delta u) = -1$. Здесь $L$, $M$ и $N$~— коэффициенты второй
  квадратичной формы поверхности, $(dd u, dd v)$~— направление вектора скорости
  линии исходного семейства, а $(delta u, delta v)$~— направление вектора
  скорости линии сопряженного семейства. Следовательно, сопряженное семейство
  состоит из линий $u + v = C_1$, где $C_1$~— произвольная
  постоянная.] <ans:conjugate-family-equation>

#answer[@pr:conjugate-family-v-lines][Дифференциальное уравнение линий
  сопряженного семейства имеет вид $(dd u)/u = -1/4 sin 2 v dd v$. Интегрируя,
  получаем уравнения линий сопряженного семейства $u = C e^((1\/8) cos 2 v)$,
  где $C$~— произвольная постоянная.] <ans:conjugate-family-v-lines>

#answer[@pr:conjugate-net-projecting][Условие сопряженности указанных в условии
  задачи семейств линий легко сводится к дифференциальному уравнению
  $f_(x y) = 0$. #source(361)Отсюда $f(x, y) = g(x) + h(y)$, где $g$ и $h$~—
  произвольные гладкие функции одной переменной.] <ans:conjugate-net-projecting>

#answer[@pr:conjugate-to-orthogonal-map][Введем на поверхностях координаты так,
  чтобы соответствующие точки на поверхностях задавались одной и той же парой
  чисел. Из условия задачи получаем
  #multline[$
    L dd u thin delta u + M(dd u thin delta v + dd v thin delta u)
    + N dd v thin delta v = \
    = lambda(
      E_1 dd u thin delta u + F_1 (dd u thin delta v
        + dd v thin delta u) + G_1 dd v thin delta v
    ),
  $]
  #multline[$
    L_1 dd u thin delta u + M_1 (dd u thin delta v + dd v thin delta u)
    + N_1 dd v thin delta v = \
    = mu(
      E dd u thin delta u + F(dd u thin delta v + dd v thin delta u)
      + G dd v thin delta v
    ).
  $]
  Здесь $lambda$ и $mu$~— некоторые множители пропорциональности. Отсюда
  получаем, что
  $
    L/E_1 = M/F_1 = N/G_1, quad L_1/E = M_1/F = N_1/G.
  $
] <ans:conjugate-to-orthogonal-map>

#answer[@pr:hyperboloid-asymptotic-lines][Дифференциальное уравнение
  асимптотических линий имеет вид
  $
    y^2 - 2 x y (dd y)/(dd x) + x^2 ((dd y)/(dd x))^2
    = b^2 + a^2 ((dd y)/(dd x))^2.
  $
  Отсюда $y = x (dd y)/(dd x) plus.minus sqrt(b^2 + a^2 ((dd y)/(dd x))^2)$.
  Легко видеть, что полученное дифференциальное уравнение является уравнением
  Клеро. Решая его, получаем
  $
    y = C_1 x + sqrt(b^2 + a^2 C_1^2), quad y = C_2 x - sqrt(b^2 + a^2 C_2^2),
  $
  где $C_1$ и $C_2$~— произвольные постоянные. Заметим, что асимптотическими
  линиями однополостного гиперболоида являются его прямолинейные
  образующие.] <ans:hyperboloid-asymptotic-lines>

#answer[@pr:asymptotic-difference-orthogonal][Дифференциальное уравнение
  асимптотических линий имеет вид $f''(x) dd x^2 - f''(y) dd y^2 = 0$. Условие
  ортогональности асимптотической сети записывается в виде равенства
  $(f''(x))/(1 + (f'(x))^2) = (f''(y))/(1 + (f'(y))^2)$. Отсюда немедленно
  получаем, что
  $
    (f''(x))/(1 + (f'(x))^2) = a, quad (f''(y))/(1 + (f'(y))^2) = a,
  $
  #source(362)где $a$~— некоторая постоянная. Решая эти уравнения, получаем
  $
    & f'(x) = tg (a x + b), quad && f(x) = -1/a ln abs(cos (a x + b)) + c, \
    & f'(y) = tg (a y + b), quad && f(y) = -1/a ln abs(cos (a y + b)) + c.
  $
  Отсюда получаем уравнение искомой поверхности:
  $
    z = 1/a ln abs((cos (a y + b))/(cos (a x + b))).
  $
] <ans:asymptotic-difference-orthogonal>

#answer[@pr:asymptotic-cubic-point][Легко показать, что дифференциальное
  уравнение асимптотических линий имеет вид
  $
    x y dd x^2 + (x^2 - y^2) dd x dd y - x y dd y^2 = 0.
  $
  Это уравнение распадается: $(x dd x - y dd y)(x dd y + y dd x)
  = 0$. Отсюда немедленно получаем, что асимптотическими линиями являются
  $x^2 - y^2 = C_1$, $x y = C_2$, где $C_1$ и $C_2$~— произвольные постоянные.
  Асимптотические линии, проходящие через точку $M_0$, имеют уравнения
  $x^2 - y^2 = -3$, $x y = 2$.] <ans:asymptotic-cubic-point>

#answer[@pr:catenoid-asymptotic-lines][$u + v = C_1$, $u - v = C_2$, где $C_1$ и
  $C_2$~— произвольные постоянные.] <ans:catenoid-asymptotic-lines>

#answer[@pr:helicoid-asymptotic-lines][Параметризовать геликоид следующим
  образом:
  $
    (u cos v, u sin v, a v).
  $
  Показать, что асимптотические линии задаются уравнениями $u = C_1$ и
  $v = C_2$, где $C_1$ и $C_2$~— произвольные
  постоянные.] <ans:helicoid-asymptotic-lines>

#answer[@pr:helix-chords-asymptotic][Параметризуем поверхность следующим
  образом:
  $
    x = a/2 (cos u + cos v), quad y = a/2 (sin u + sin v), quad
    z = b/2 (u + v).
  $
  Тогда дифференциальное уравнение асимптотических линий имеет вид
  $dd u^2 - dd v^2 = 0$. Отсюда получаем уравнения асимптотических линий:
  $u + v = C_1$, $u - v = C_2$, где $C_1$ и $C_2$~— произвольные
  постоянные.] <ans:helix-chords-asymptotic>

#answer[@pr:principal-normals-asymptotic][Заметим, что касательная плоскость к
  поверхности в точках кривой совпадает с соприкасающейся плоскостью этой
  кривой. Отсюда немедленно вытекает требуемое
  утверждение.] <ans:principal-normals-asymptotic>

#answer[@pr:asymptotic-constant-angle][Примем за координатную сеть на
  поверхности сеть, состоящую из асимптотических линий. Тогда косинус угла между
  асимптотическими #source(363)линиями равен $cos phi = F/sqrt(E G)$. Кроме
  того,
  $
    K = (-M^2)/(E G - F^2), quad H = (-F M)/(E G - F^2).
  $
  Отсюда получаем, что $cos^2 phi = H^2/(H^2 - K)$. Следовательно,
  $K = -H^2 tg^2 phi$.] <ans:asymptotic-constant-angle>

#answer[@pr:asymptotic-cos-lambda][$v = C_1$,
  $u^2 = C_2 sin lambda v$.] <ans:asymptotic-cos-lambda>

#answer[@pr:asymptotic-cubic-sum][$u + v = C_1$,
  $u - v = C_2$.] <ans:asymptotic-cubic-sum>

#answer[@pr:asymptotic-y-cos-x][$x = C_1$,
  $y^2 sin x = C_2$.] <ans:asymptotic-y-cos-x>

#answer[@pr:paraboloid-asymptotic-parametrization][$x = a/2 (u + v)$,
  $y = b/2 (u - v)$, $z = 1/2 u v$.] <ans:paraboloid-asymptotic-parametrization>

#answer[@pr:asymptotic-net-curvature-log][Если координатная сеть является
  асимптотической, то $L = N = 0$. В этом случае $K = (-M^2)/(E G - F^2)$, а
  уравнения Петерсона–Кодацци принимают вид
  $
    & 2(E G - F^2) M_u - (2 F(E_v - F_u) - (E G_u - G E_u)) M = 0, \
    & 2(E G - F^2) M_v + (2 F(F_v - G_u) - (E G_v - G E_v)) M = 0.
  $
  Отсюда легко получить требуемые формулы.] <ans:asymptotic-net-curvature-log>

#answer[@pr:chebyshev-asymptotic-net][Заметим, что сеть, состоящая из
  координатных линий, является чебышевской тогда и только тогда, когда
  $E_v = G_u = 0$. Примем за координатные линии поверхности ее асимптотические
  линии и воспользуемся результатом
  задачи~@pr:asymptotic-net-curvature-log.] <ans:chebyshev-asymptotic-net>

#answer[@pr:beltrami-enneper][Легко показать, что касательная плоскость к
  поверхности в некоторой точке является соприкасающейся для каждой из
  асимптотических линий, проходящих через эту точку. Следовательно, бинормали к
  асимптотическим линиям в точке их пересечения являются нормалями к
  поверхности, т.~е. $bf(m) = plus.minus bf(b)$, где $bf(b)$~— вектор бинормали
  к асимптотическим линиям, а $bf(m)$~— вектор нормали к поверхности.
  Продифференцируем это равенство по дуге асимптотической линии и, используя
  формулы Френе, получим
  $dd/(dd s) bf(m) = plus.minus dd/(dd s) bf(b) = minus.plus kappa.alt bf(n)$.
  Здесь $bf(n)$~— вектор главной нормали асимптотической кривой. Отсюда
  получаем, что
  $
    kappa.alt^2 = ⟨ dd/(dd s) bf(m), dd/(dd s) bf(m) ⟩ = bf("III")/bf(I).
  $
  Здесь через $bf(I)$ и $bf("III")$ обозначены значения первой и,
  соответственно, третьей квадратичной форм на векторе скорости асимптотической
  кривой. #source(364)Из соотношения между квадратичными формами поверхностей
  $bf("III") = H bf("II") - K bf(I)$ и того факта, что в асимптотическом
  направлении $bf("II") = 0$, получаем $bf("III")/bf(I) = -K$. Отсюда
  $kappa.alt^2 = -K = abs(K)$.] <ans:beltrami-enneper>

#answer[@pr:right-helicoid-curvature-lines][Дифференциальное уравнение линий
  кривизны, как легко проверить, имеет вид $dd u^2 - (u^2 + a^2) dd v^2 = 0$.
  Интегрируя, находим
  $
    v = C_1 - ln (u + sqrt(u^2 + a^2)), quad
    v = C_2 + ln (u + sqrt(u^2 + a^2)),
  $
  где $C_1$ и $C_2$~— произвольные
  постоянные.] <ans:right-helicoid-curvature-lines>

#answer[@pr:cylinder-curvature-lines][Линиями кривизны цилиндрической
  поверхности, отличной от плоскости, являются ее прямолинейные образующие и
  линии, по которым пересекают поверхность плоскости, ортогональные образующим
  поверхности.] <ans:cylinder-curvature-lines>

#answer[@pr:cone-curvature-lines][Линиями кривизны конической поверхности,
  отличной от плоскости, являются ее прямолинейные образующие и линии, по
  которым пересекают поверхность всевозможные сферы с центром в вершине
  конической поверхности.] <ans:cone-curvature-lines>

#answer[@pr:all-lines-curvature][Воспользоваться тем, что только у сферы и
  плоскости соответствующие коэффициенты первой и второй квадратичных форм
  пропорциональны.] <ans:all-lines-curvature>

#answer[@pr:plane-geodesics-sphere][#run-in[Указание]Показать, что все
  геодезические являются линиями кривизны. Воспользоваться тем, что если на
  поверхности в каждом направлении проходит линия кривизны, то все точки
  омбилические.] <ans:plane-geodesics-sphere>

#answer[@pr:ruled-orthogonal-directrix][Пусть $bf(r)(s) + t bf(l)(s)$~—
  радиус-вектор линейчатой поверхности в некоторой асимптотической
  параметризации. Введем новые координаты $s$, $tau$, где $tau = t + t(s)$,
  $t(s) = integral_0^s ⟨ bf(l), bf(r)' ⟩ dd s$. Тогда получаем требуемую
  параметризацию $bf(R)(s) + tau bf(l)(s)$, в которой новая направляющая имеет
  вид $bf(R)(s) = bf(r)(s) - t(s) bf(l)(s)$.] <ans:ruled-orthogonal-directrix>

#answer[@pr:natural-coordinates-metric][$dd s^2 = dd u^2 + 2 F dd u dd v
  + dd v^2$.] <ans:natural-coordinates-metric>

#answer[@pr:curvature-lines-natural][Цилиндрическая поверхность или область на
  ней.] <ans:curvature-lines-natural>

#answer[@pr:ruled-constant-gauss][Вывести формулу для гауссовой кривизны в
  асимптотических координатах.] <ans:ruled-constant-gauss>

#answer[@pr:constant-extrinsic-geometry][а)~Очевидно, любая поверхность с
  постоянной внешней геометрией имеет постоянные гауссову и среднюю кривизны.
  Рассмотрим два случая.
  #enum[
    #source(365)$K = 0$. Поверхность развертывающаяся. Если на ней $H = 0$, то
    это плоскость. Пусть $H != 0$. Напишем уравнение поверхности в ортогональной
    асимптотической параметризации $bf(r)(s) + t bf(l)(s)$, в которой средняя
    кривизна вычисляется по формуле (в обозначениях Рашевского)
    $
      H = C_0 = (A(s) t^2 + B(s) t + C(s))
      /(1 + 2 t ⟨ bf(r)', bf(l)' ⟩ + t^2 ⟨ bf(l)', bf(l)' ⟩).
    $
    Так как при фиксированном $s$ на это равенство можно смотреть как на
    алгебраическое относительно $t$, то имеем (при $t -> infinity$), что
    $⟨ bf(l)', bf(l)' ⟩ = 0$, т.~е. вектор $bf(l)$ постоянный. И так как
    $⟨ bf(l), bf(r)' ⟩ = 0$ в силу ортогональности параметризации, то
    направляющая~— плоская. Далее получаем, что
    $A(s) = (bf(r)'', bf(r)', bf(l)) = "const"$, следовательно, кривизна плоской
    кривой $bf(r)(s)$ постоянна, т.~е. она является окружностью.
  ][
    $K = "const" = C_1 != 0$. Введем на поверхности координаты в линиях
    кривизны. Тогда $F = M = 0$ и $2 H = N/G + L/E = 2 C_2$,
    $K = (L N)/(E G) = C_1$. Решив эту систему алгебраических уравнений,
    получаем
    $
      L = E(C_2 minus.plus sqrt(H^2 - K)), quad
      N = G(C_2 plus.minus sqrt(H^2 - K)).
    $
    Теперь из одного из уравнений Петерсона–Кодацци, например, из
    $L_v = C_2 E_v$, получаем: $E_v (C_2 minus.plus sqrt(H^2 - K)) = C_2 E_v$,
    т.~е. $H^2 - K = 0$. Если $E_v = 0$, то применим другое из уравнений
    Петерсона–Кодацци. Следовательно, все точки поверхности омбилические, т.~е.
    поверхность~— сфера;
  ]

  б)~поворот пространства $RR^4$ с матрицей
  $
    mat(
      cos alpha, sin alpha, 0, 0;
      - sin alpha, cos alpha, 0, 0;
      0, 0, cos beta, sin beta;
      0, 0, - sin beta, cos beta
    ),
  $
  где $alpha = u_1 - u_2$, $beta = v_1 - v_2$, переводит окрестность точки
  $
    (R_1 cos u_1, R_1 sin u_1, R_2 cos v_1, R_2 sin v_1)
  $
  в окрестность точки $(R_1 cos u_2, R_1 sin u_2, R_2 cos v_2, R_2 sin v_2)$.]
<ans:constant-extrinsic-geometry>

#source(366)#answer[@pr:bending-asymptotic-rigid][Воспользоваться теоремой
  Бельтрами–Эннепера о кручении асимптотической линии на поверхности
  отрицательной кривизны.] <ans:bending-asymptotic-rigid>

#answer[@pr:ruled-asymptotic-isometry][См. предыдущую
  задачу.] <ans:ruled-asymptotic-isometry>

#answer[@pr:sine-gordon][Применить формулу для гауссовой кривизны
  $K$.] <ans:sine-gordon>
