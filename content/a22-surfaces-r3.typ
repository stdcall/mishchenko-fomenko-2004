#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:surfaces-r3>)

#answer[@pr:moebius-positive-curvature][Нет, так как в противном случае на листе
  Мёбиуса существовало бы непрерывное поле нормалей. В самом деле, так как
  гауссова кривизна положительна, то поверхность локально лежит по одну сторону
  от касательной плоскости. Поэтому можно определить гладкое поле «внешних
  нормалей», что противоречит неориентируемости листа
  Мёбиуса.] <ans:moebius-positive-curvature>

#answer[@pr:nonorientable-positive-curvature][а)~При указанных условиях можно
  определить гладкое поле «внешних нормалей» (см.
  задачу~@pr:moebius-positive-curvature), что противоречит неориентируемости
  поверхности.] <ans:nonorientable-positive-curvature>

#answer[@pr:closed-surface-positive-point][а)~#run-in[Указание] Из бесконечности
  придвигать плоскость до момента соприкосновения с поверхностью. Рассмотреть
  гауссову кривизну поверхности в точке касания.

  б)~#run-in[Указание] Выбрать сферу достаточно большого радиуса так, чтобы она
  содержала поверхность внутри. Затем непрерывно уменьшать радиус сферы до
  момента соприкосновения с поверхностью. Рассмотреть гауссову кривизну
  поверхности в точке касания.] <ans:closed-surface-positive-point>

#answer[@pr:closed-surface-nonpositive][#run-in[Указание] См.
  задачу~@pr:closed-surface-positive-point.] <ans:closed-surface-nonpositive>

#answer[@pr:negative-curvature-point][#run-in[Указание] Применить теорему
  Гаусса--Бонне.] <ans:negative-curvature-point>

#answer[@pr:moebius-constant-curvature][а)~Рассмотреть часть сферы
  $x^2 + y^2 + z^2 = R^2$, $abs(z) <= a$, $a < R$. Отождествить противоположные
  точки.

  б)~#run-in[Указание] Найти поверхность вращения постоянной отрицательной
  кривизны, инвариантную при центральной симметрии относительно начала координат
  (см. задачу~@pr:negative-revolution-types). Отождествить по подходящему
  действию группы $ZZ\/2$.

  Другой вариант решения. Рассмотрим на прямоугольнике $Pi$: $-a <= u <= a$,
  $-b <= v <= b$ метрику $dd s^2 = ch^2 v dd u^2 + dd v^2$. Отождествим теперь
  стороны $u = -a$ и $u = a$ по равенству длин склеиваемых отрезков так, чтобы
  получился лист Мёбиуса. Легко показать, что на листе Мёбиуса получится
  аналитическая метрика кривизны $-1$. При достаточно малых $b$ эта метрика
  реализуется на «катушке» Миндинга, имеющей уравнение $x = ch v cos u$,
  $y = ch v sin u$, $z = integral_0^v sqrt(1 - sh^2 t) dd t$.]
<ans:moebius-constant-curvature>

#source(355)#answer[@pr:spherical-image-area-metric][$integral_(v_1)^(v_2) dd v
  integral_(u_1)^(u_2) abs((sqrt(G))_(u u)) dd u$.]
<ans:spherical-image-area-metric>

#answer[@pr:elliptic-paraboloid-image][$2 pi$.] <ans:elliptic-paraboloid-image>

#answer[@pr:torus-spherical-image][Двукратно покрытая
  сфера.] <ans:torus-spherical-image>

#answer[@pr:complete-small-image][Поверхность вращения кривой $z = 1/8 x^2$,
  $0 <= x <= 2$, $z = x - ln x + ln 2 - 3/2$,
  $x >= 2$.] <ans:complete-small-image>

#answer[@pr:revolution-conformal-lines][Пусть поверхность вращения
  параметризована следующим образом: $(u cos v, u sin v, f(u))$. Ее параллели
  задаются уравнениями $u = "const"$, а меридианы~— уравнениями $v = "const"$.
  Первая квадратичная форма этой поверхности имеет вид
  $dd s^2 = (1 + (f'(u))^2) dd u^2 + u^2 dd v^2$. Сделаем замену переменной $u$
  на переменную $U$, где
  $
    U = integral sqrt(1 + (f'(u))^2)/u dd u.
  $
  Обратную зависимость $u$ от $U$ обозначим $u = lambda(U)$. Первая квадратичная
  форма при такой замене переменных принимает вид
  $dd s^2 = lambda^2 (U)(dd U^2 + dd v^2)$. Заметим, что параллели поверхности
  задаются уравнениями $U = "const"$, а меридианы~— прежними уравнениями
  $v = "const"$.

  Рассмотрим евклидову плоскость с координатами $(x, y)$ и метрикой
  $dd x^2 + dd y^2$. Нетрудно проверить, что отображение, задаваемое в
  координатах формулой $(U, v) |-> (x, y)$, обладает необходимыми
  свойствами.] <ans:revolution-conformal-lines>

#answer[@pr:total-absolute-curvature][а)~$4 pi$; б)~$2 pi$;
  в)~$8 pi$.] <ans:total-absolute-curvature>

#answer[@pr:sphere-rectangle-annulus][Пусть в сферических координатах $phi$,
  $psi$ прямоугольник $P$ задан неравенствами $-a <= phi <= a$,
  $-pi/2 < b <= psi <= c < pi/2$. Тогда изометрическое вложение $P$ в $RR^3$
  дается следующим образом:
  $
    x = a/pi cos pi/a phi cos psi, quad y = a/pi sin pi/a phi cos psi, \
    z = f(psi) = integral sqrt(1 - a^2/pi^2 sin^2 psi) dd psi,
  $
  откуда легко установить аналитичность и погружения, и
  метрики.] <ans:sphere-rectangle-annulus>

#answer[@pr:sphere-rectangle-moebius][Метрика единичной сферы в сферических
  координатах имеет вид $dd s^2 = cos^2 psi dd phi^2 + dd psi^2$. Отождествление
  производится по отображению $(-a, psi) -> (a, b + c - psi)$. Остальное
  очевидно.] <ans:sphere-rectangle-moebius>
