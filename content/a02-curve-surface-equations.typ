#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:curve-surface-equations>)
#source(245)

#answer[@pr:archimedes-spiral][$r = a phi$.] <ans:archimedes-spiral>

#answer[@pr:logarithmic-spiral][$r = r_0 e^(k phi)$, где
  $phi = omega t$.] <ans:logarithmic-spiral>

#answer[@pr:cycloid-equation][$x = a t - d sin t$,
  $y = a - d cos t$.] <ans:cycloid-equation>

#answer[@pr:epicycloid-equation][$x = (R + r) cos (r t)/R
  - r cos ((R + r) t)/R$, $y = (R + r) sin (r t)/R
  - r sin ((R + r) t)/R$.] <ans:epicycloid-equation>

#answer[@pr:hypocycloid-equation][$x = (R - m R) cos m t + m R cos (t - m t)$,

  $y = (R - m R) sin m t - m R sin (t - m t)$, $m = r\/R$. Ср. с
  задачей~@pr:epicycloid-equation.] <ans:hypocycloid-equation>

#answer[@pr:velocity-fixed-direction][Уравнение искомой кривой
  $
    bf(r)(t) = mu(t) bf(a) + bf(b),
  $
  где $bf(b)$~— постоянный вектор, $mu(t)$~— первообразная для функции
  $lambda(t)$, $c < t < d$.

  Геометрически возможны следующие случаи:

  — прямая, коллинеарная $bf(a)$, если $integral_c^d lambda(t) dd t$ расходится
  при $t = c$ и при $t = d$;

  — луч, имеющий направление вектора $bf(a)$, если $integral_c^d lambda(t) dd t$
  сходится при $t = c$, но расходится при $t = d$;

  — луч, имеющий направление вектора $-bf(a)$, если
  $integral_c^d lambda(t) dd t$ расходится при $t = c$, но сходится при $t = d$;

  — открытый отрезок, коллинеарный $bf(a)$, если $integral_c^d lambda(t) dd t$
  сходится.] <ans:velocity-fixed-direction>

#answer[@pr:constant-acceleration][Уравнение искомой кривой
  $
    bf(r)(t) = t^2/2 bf(a) + t bf(b) + bf(c),
  $
  где $bf(b)$ и $bf(c)$~— произвольные постоянные векторы. Если $bf(a)$ и
  $bf(b)$ линейно независимы, то это уравнение (при фиксированных $bf(b)$,
  $bf(c)$) задает параболу с осью, имеющей направление вектора $bf(a)$. Если
  $bf(a)$ и $bf(b)$ линейно зависимы, то получим дважды взятый луч, параллельный
  $bf(a)$.] <ans:constant-acceleration>

#answer[@pr:acceleration-cross-product][а)~$abs(bf(r)')^2 abs(
    bf(r)' times
    bf(a)
  )^2$; б)~$-⟨ bf(r)', bf(a) ⟩ abs(
    bf(r)' times
    bf(a)
  )^2$.] <ans:acceleration-cross-product>

#answer[@pr:line-condition][$bf(r)' = (phi', phi + t phi')$,
  $bf(r)'' = (phi'', 2 phi' + t phi'')$,
  $abs(bf(r)' times bf(r)'') = 2 phi'^2 - phi phi''$. Данное уравнение
  определяет прямую тогда и только тогда, когда $2 phi'^2 - phi phi'' = 0$.
  Решая это уравнение, находим $phi = 1/(a + b t)$, где $a$ и $b$~—
  константы.] <ans:line-condition>

#source(246)#answer[@pr:polar-line][Будем через $r$ обозначать длину вектора
  $bf(r)$. Пусть вектор $bf(e)$ определяется формулой $bf(r) = r bf(e)$. Тогда
  $(dd bf(r))/(dd phi) = r' bf(e) + r (dd bf(e))/(dd phi)$. Так как
  $bf(e) = (cos phi, sin phi)$, то $(dd bf(e))/(dd phi) = (-sin phi, cos phi)$,
  т.~е. $(dd bf(e))/(dd phi)$ получается из $bf(e)$ поворотом на угол $pi\/2$.
  Обозначим вектор, получающийся из $bf(e)$ поворотом на угол $pi\/2$, через
  $bf(f)$. Следовательно, $(dd bf(r))/(dd phi) = r' bf(e) + r bf(f)$. Далее,
  $
    (dd^2 bf(r))/(dd phi^2) = r'' bf(e) + 2 r' bf(f) - r bf(e)
    = (r'' - r) bf(e) + 2 r' bf(f), \
    grow(|(dd bf(r))/(dd phi) times (dd^2 bf(r))/(dd phi^2)|)
    = mat(delim: "|", r', r; r'' - r, 2 r')
    = 2 r'^2 - r r'' + r^2 = 0.
  $
  Полагая $r' = omega$, находим
  $
    r'' = (dd omega)/(dd phi) = (dd omega)/(dd r) r'
    = omega (dd omega)/(dd r), \
    2 omega^2 - omega r (dd omega)/(dd r) + r^2 = 0, quad
    (2 omega^2)/r^2 - omega/r (dd omega)/(dd r) + 1 = 0.
  $
  Положим $omega^2 = p$, $r^2 = q$, тогда $dd p\/dd q = 2 p\/q + 1$. Решая это
  уравнение, найдем $p = a q^2 - q$ или $omega^2 = a r^4 - r^2$,
  $r' = r sqrt(a r^2 - 1)$. Производя в этом уравнении подстановку $1\/r = xi$,
  легко получаем
  $
    1/r = C_1 sin (phi + C_2),
  $
  где $C_1$, $C_2$~— произвольные числа.

  Случай прямой, проходящей через начало координат, оставляем на рассмотрение
  читателю.] <ans:polar-line>

#answer[@pr:central-force][а)~Рассмотрим вектор $bf(r)(t) times bf(r)'(t)$. Его
  производная равняется $bf(r)(t) times bf(r)''(t)$. Согласно второму закону
  Ньютона, $bf(F) = m bf(r)''(t)$, где $m$~— масса материальной точки $M$.
  Отсюда
  $
    dd/(dd t) (bf(r)(t) times bf(r)'(t)) = bf(r)(t) times bf(F)/m.
  $
  По условию $bf(F) = F bf(r)$ и, следовательно,
  $dd/(dd t) (bf(r)(t) times bf(r)'(t)) = 0$. Таким образом, вектор
  $bf(r)(t) times bf(r)'(t)$~— постоянный. Тем самым, движение материальной
  точки $M$ происходит в неподвижной плоскости, ортогональной вектору
  $bf(r)(t) times bf(r)'(t)$;

  б)~$u^3 grow(((dd^2 u)/(dd phi^2) + u)) = -F/(m c^2)$, $u = 1/r$,
  $c = "const"$;

  #source(247)в)~обозначим постоянный вектор $bf(r)(t) times bf(r)'(t)$ через
  $bf(a)$. Здесь через $r$ обозначена длина вектора $bf(r)$. Имеем
  $
    bf(a) times bf(r)'' = bf(a) times bf(F)/m
    = -k/r^3 bf(a) times bf(r)
    = -k/r^3 (bf(r) times bf(r)') times bf(r)
    = -k (r bf(r)' - r' bf(r))/r^2 = -k dd/(dd t) grow((bf(r)/r)).
  $
  На всякий случай отметим, что $r'$~— это $(dd r)/(dd t)$, а не
  $grow(|(dd bf(r))/(dd t)|)$. Итак,
  $
    dd/(dd t) grow((bf(a) times bf(r)' + k bf(r)/r)) = 0.
  $
  Интегрируя, получаем
  $
    bf(a) times bf(r)' + k bf(r)/r = bf(b) = "const".
  $
  Скалярно умножая обе части этого равенства на $bf(r)$ и замечая, что
  $⟨ bf(a) times bf(r)', bf(r) ⟩
  = ⟨ bf(a), bf(r)' times bf(r) ⟩ = -abs(bf(a))^2$, имеем
  $-abs(bf(a))^2 + k abs(bf(r)) = ⟨ bf(b), bf(r) ⟩$. Напомним, что движение
  происходит в фиксированной плоскости, перпендикулярной вектору $bf(a)$ (так
  как из соотношения $bf(r) times bf(r)' = bf(a)$ следует
  $⟨ bf(a), bf(r) ⟩ = 0$). Введем в этой плоскости полярную систему координат,
  совмещая ее начало координат с началом радиус-векторов и направляя полярную
  ось по вектору $bf(b)$. Получим
  $-abs(bf(a))^2 + k abs(bf(r)) = abs(bf(b)) dot abs(bf(r)) cos phi$, откуда
  $abs(bf(r)) = abs(bf(a))^2 \/ (k - abs(bf(b)) cos phi)$~— кривая второго
  порядка. Отсюда, в частности, следует, что вектор $bf(b)$ направлен по оси
  найденной кривой второго порядка.] <ans:central-force>

#answer[@pr:electron-magnetic-field][Введем декартову прямоугольную систему
  координат, располагая ось $O z$ коллинеарно вектору $bf(H)$. Тогда
  $bf(r) = x bf(i) + y bf(j) + z bf(k)$, и данное дифференциальное уравнение
  принимает следующий вид:
  $
    x'' = a y', quad y'' = -a x', quad z'' = 0, quad "где" a = abs(bf(H)).
  $
  Из соотношения $z'' = 0$ находим $z = C_1 t + C_2$; из соотношений
  $x'' = a y'$, $y'' = -a x'$ находим
  $
    x = C_3 cos a t + C_4 sin a t + C_5, quad
    y = -C_3 sin a t + C_4 cos a t + C_6.
  $
  При $C_1 != 0$ это~— семейство винтовых линий, оси которых коллинеарны вектору
  $bf(H)$; при $C_1 = 0$ получаем семейство окружностей, лежащих в плоскостях,
  ортогональных вектору $bf(H)$.] <ans:electron-magnetic-field>

#answer[@pr:rotation-equation][Окружности, центры которых расположены на прямой,
  проходящей через начало радиус-векторов коллинеарно вектору $bi(omega)$, а
  плоскости этих окружностей перпендикулярны к указанной
  прямой.] <ans:rotation-equation>

#source(248)#answer[@pr:projection-equation][Прямые, по которым пересекаются
  плоскости, перпендикулярные вектору $bf(e)$, с плоскостями, проходящими через
  прямую, проведенную через начало координат коллинеарно вектору
  $bf(e)$.] <ans:projection-equation>

#answer[@pr:screw-equation][Введем декартову прямоугольную систему координат,
  располагая ось $O z$ коллинеарно вектору $bf(e)$ (можно считать
  $abs(bf(e)) = 1$, заменив параметр $t$ на $abs(bf(e)) t$). Тогда
  $a bf(e) + bf(e) times bf(r) = -y bf(i) + x bf(j) + a bf(e)$, и данное
  дифференциальное уравнение принимает следующий вид: $x' = -y$, $y' = x$,
  $z' = a$. Из соотношений $x' = -y$, $y' = x$ находим $x^2 + y^2 = C_1$~—
  семейство круглых цилиндров, оси которых совпадают с прямой, проходящей через
  начало радиус-векторов коллинеарно вектору $bf(e)$. Далее:
  $
    (dd x)/(dd z) = -y/a, quad (dd y)/(dd z) = x/a,
  $
  откуда
  $
    (x dd y - y dd x)/(dd z) = (x^2 + y^2)/a, quad
    a (x dd y - y dd x)/x^2 = grow((1 + y^2/x^2)) dd z, \
    (a dd (y\/x))/(1 + y^2\/x^2) = dd z, quad z + C_2 = a arctg y/x
  $
  — семейство прямых геликоидов, для которых осью является упомянутая выше ось
  цилиндров. Интегральные линии~— винтовые. Наконец, $z = a t + C_3$. Из
  полученных соотношений легко выразить $x$, $y$, $z$ через
  $t$.] <ans:screw-equation>

#answer[@pr:inversion-equation][Окружности, касающиеся оси $O z$ (коллинеарной
  вектору $bf(e)$) в начале координат.] <ans:inversion-equation>

#answer[@pr:angle-circle-parabola][$arctg 3$.] <ans:angle-circle-parabola>

#answer[@pr:angle-circle-cissoid][$pi\/4$ и $pi\/2$.] <ans:angle-circle-cissoid>

#answer[@pr:angle-parabola-witch][$arctg 3$.] <ans:angle-parabola-witch>

#answer[@pr:natural-parameter][а)~$s = integral_0^x sqrt(1 + y'^2) dd x
  = a/2 (e^(x\/a) - e^(-x\/a))$;

  б)~$s = integral_0^x sqrt(1 + y'^2) dd x
  = 1/27 grow(((4 + 9 x)^(3\/2) - 8))$;

  в)~$s = integral_0^x sqrt(1 + y'^2) dd x
  = x/2 sqrt(1 + 4 x^2) + 1/4 ln (2 x + sqrt(1 + 4 x^2))$;

  г)~$s = integral_1^x sqrt(1 + y'^2) dd x
  = sqrt(1 + x^2) + ln (sqrt(1 + x^2) - 1)/x - sqrt(2) - ln (sqrt(2) - 1)$;

  д)~$s = integral_0^phi sqrt(r^2 + (dd r\/dd phi)^2) dd phi
  = 4 a sin phi/2$;

  #source(249)е)~$s = integral_0^t sqrt(x'^2 + y'^2) dd t
  = 4 a grow((1 - cos t/2))$;

  ж)~$s = integral_0^t sqrt(x'^2 + y'^2) dd t = (a t^2)/2$;

  з)~$s = integral_0^t sqrt(x'^2 + y'^2) dd t = (8 a)/3 sin t/2$;

  и)~$s = integral_0^t sqrt(x'^2 + y'^2) dd t = (3 a)/2 sin^2 t$;

  к)~$s = integral_0^x sqrt(1 + y'^2) dd x = sqrt(1 + e^(2 x))
  + 1/2 ln (sqrt(1 + e^(2 x)) - 1)/(sqrt(1 + e^(2 x)) + 1)
  - sqrt(2) - ln (sqrt(2) - 1)$;

  л)~$s = integral_(pi\/2)^t sqrt(x'^2 + y'^2) dd t
  = a ln (sin t)$.] <ans:natural-parameter>

#answer[@pr:arc-length][$f(alpha) + f''(alpha)$, если
  $f'(alpha) + f'''(alpha) > 0$.] <ans:arc-length>

#answer[@pr:torus-equation][$bf(r)(u, v)
  = ((a + b cos v) cos u, (a + b cos v) sin u, b sin v)$.] <ans:torus-equation>

#answer[@pr:helicoid-equation][Пусть в начальный момент движущаяся прямая
  совпадает с осью $O x$, вторая прямая, о которой говорится в условии,~— с осью
  $O z$. Тогда уравнение прямого геликоида имеет вид
  $
    bf(r) = (v cos u, v sin u, k u).
  $
  Здесь $v$~— расстояние от точки геликоида до его оси (ось $O z$), $u$~—
  долгота точки.] <ans:helicoid-equation>

#answer[@pr:catenoid-equation][$bf(r)
  = grow((v, a cos u ch v/a, a sin u ch v/a))$, где $u$~— долгота, $v$~—
  ориентированное расстояние от точки поверхности до горлового сечения
  катеноида.] <ans:catenoid-equation>

#answer[@pr:pseudosphere-equation][$bf(r) = grow(
    (a ln tg grow((pi/4 + t/2))
      - a sin t, a cos t cos u, a cos t sin u)
  )$.] <ans:pseudosphere-equation>

#answer[@pr:villarceau-circles][Пусть
  $
    x = (a + R cos theta) cos phi, quad y = (a + R cos theta) sin phi, quad
    z = R sin theta
  $
  — параметрическое представление тора. Здесь $R$~— радиус меридиана, т.~е.
  вращаемой окружности, $a > R$~— расстояние от центра меридиана до оси
  вращения, идущей вдоль $O z$. Пары точек, в которых #source(250)кривизна тора
  отрицательна (в точках $K > 0$ касательная плоскость не пересекается с тором)
  и касательные плоскости совпадают, имеют внутренние координаты
  $(phi_0, theta_0)$ и $(phi_0 + pi, -theta_0)$ с $cos theta_0 = -R\/a$. Для
  получения этих точек нужно воспользоваться тем, что эта касательная плоскость
  пересекает плоскость $x O z$ по прямой, касающейся двух диаметрально
  противоположных меридианов тора. Дальше прямыми вычислениями получаем, что
  касательная плоскость имеет уравнение
  $-R(x cos phi_0 + y sin phi_0) + sqrt(a^2 - R^2) z = 0$, а пересечение этой
  плоскости с тором дает объединение двух пересекающихся кривых с уравнениями
  $
    x = sqrt(a^2 - R^2) sin theta cos phi_0 minus.plus (a cos theta + R)
    sin phi_0, \
    y = sqrt(a^2 - R^2) sin theta sin phi_0 plus.minus (a cos theta + R)
    cos phi_0, \
    z = R sin theta.
  $
  Отсюда легко получить радиус окружности Виларсо (он равен $a$) и угол между
  этой окружностью и параллелью тора: $arcsin (R\/a)$.] <ans:villarceau-circles>
