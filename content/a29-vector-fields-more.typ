#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:vector-fields-more>)

#answer[@pr:derivative-along-parabola][$3 sqrt(2)
  \/ 5$.] <ans:derivative-along-parabola>

#answer[@pr:derivative-along-circle][$1 \/ 4$.] <ans:derivative-along-circle>

#answer[@pr:derivative-along-curves][а)~0; б)~$(2 sqrt(3))/3$; в)~0; г)~$-2$;
  д)~$(4 pi a^2)/((4 R^2 + pi^2 a^2)
  sqrt(a^2 + R^2))$.] <ans:derivative-along-curves>

#answer[@pr:derivative-along-gradient][$⟨ grad f, grad g ⟩
  \/ abs(grad g)$.] <ans:derivative-along-gradient>

#answer[@pr:rot-equation][#box(width: 1fr)[а)~$(0, x, y - x)$;
  б)~$(0, 0, y^2 - 2 x z)$; в)~$(0, e^x - x e^y, 0)$; \
  г)~$(0, 3 x^2, 2 y^3 - 6 x z)$; д)~$(0, -x(x + y^2), x^3 + y^3)$; \
  е)~$(sin x z \/ x, 0, -sin x z \/ z)$;
  ж)~$(x z \/ (x^2 + y^2), y z \/ (x^2 + y^2), -1)$; \
  з)~$(0, -(x z^2 + y z e^(x^2)), -2 x y z)$.]] <ans:rot-equation>

#answer[@pr:compact-manifold-flow][Использовать теорему о существовании и
  единственности решения системы обыкновенных дифференциальных
  уравнений.] <ans:compact-manifold-flow>

#answer[@pr:sphere-three-fields][Сферу $S^3$ представить как группу кватернионов
  единичного модуля.] <ans:sphere-three-fields>

#answer[@pr:holomorphic-gradient-zeros][Пусть $z_0 = x_0 + i y_0$~— особая точка
  векторного поля $grad (Re f)$, где $f(z) = u(z) + i v(z)$, т.~е.
  $
    lr((partial u)/(partial x) |)_((x_0, y_0))
    = lr((partial u)/(partial y) |)_((x_0, y_0)) = 0.
  $
  Согласно условию Коши–Римана
  $
    (partial u)/(partial x) equiv (partial v)/(partial y), quad
    (partial u)/(partial y) equiv -(partial v)/(partial x),
  $
  #source(370)следовательно, $f'_z (z_0) = 0$. Обратно, пусть $f'_z (z_0) = 0$.
  Так как $f'_(overline(z)) equiv 0$, то
  $(partial u)/(partial x) (z_0) = (partial u)/(partial y) (z_0) = 0$, т.~е.
  $grad (Re f)(z_0) = 0$. Для поля $grad (Im f)$ доказательство
  аналогично.] <ans:holomorphic-gradient-zeros>

#answer[@pr:angle-gradient-orthogonal][Будем искать интегральные траектории
  только в полуплоскости, лежащей выше прямой $A B$. Линии уровня для функции
  $f(x)$~— это дуги окружностей, для которых отрезок $A B$ является хордой.
  Вектор $grad f(x)$ ортогонален линии уровня. Следовательно, ортогональный ему
  вектор является касательным к линии уровня, т.~е. к окружности, и все
  описанные дуги окружностей являются интегральными траекториями потока
  $v_1 (x)$.] <ans:angle-gradient-orthogonal>

#answer[@pr:irrotational-potential][Пусть поток $bf(v) = (P, Q)$~— безвихревой,
  т.~е.
  $
    rot bf(v) = (partial Q)/(partial x) - (partial P)/(partial y) equiv 0
    quad "или" quad (partial P)/(partial y) equiv (partial Q)/(partial x).
  $
  Найдем такую функцию $f$, что $P = partial f \/ partial x$,
  $Q = partial f \/ partial y$. Для этого проинтегрируем первое соотношение по
  $x$ от 0 до $x$:
  $
    f(x, y) = integral_0^x P dd x + g(y).
  $
  Для того чтобы найти $g(y)$, продифференцируем последнее соотношение по $y$:
  #multline[$
    Q(x, y) = (partial f)/(partial y) (x, y)
    = integral_0^x (partial P)/(partial y) dd x + g'(y) = \
    = integral_0^x (partial Q)/(partial x) dd x + g'(y)
    = Q(x, y) - Q(0, y) + g'(y).
  $]
  Таким образом, $Q(x, y) = Q(x, y) - Q(0, y) + g'(y)$. Поэтому
  $g'(y) = Q(0, y)$, т.~е.
  $
    g(y) = integral_0^y Q(0, y) dd y + C.
  $
  Следовательно,
  $
    f(x, y) = integral_0^x P(x, y) dd x + integral_0^y Q(0, y) dd y
    + C.
  $
  #source(371)Пусть $gamma_1$ и $gamma_2$~— два пути из $(0, 0)$ в точку
  $(x, y)$ в плоскости $(x, y)$. Тогда, если $rot bf(v) = 0$, то
  $
    integral_(gamma_1) (P dd x + Q dd y)
    = integral_(gamma_2) (P dd x + Q dd y).
  $
  Следовательно,
  $
    f(x, y) = integral_gamma (P dd x + Q dd y) + C,
  $
  где $gamma$~— произвольный путь из $(0, 0)$ в $(x, y)$.

  Пусть поток еще и несжимаем, т.~е.
  $(partial P)/(partial x) + (partial Q)/(partial y) = 0$. Рассмотрим поток
  $bf(v)' = (-Q, P)$. Очевидно, $rot bf(v)' = 0$, следовательно, поле $bf(v)'$
  потенциально. Таким образом, существуют такие функции $a(x, y)$ и $b(x, y)$,
  что $bf(v) = grad a(x, y)$, $bf(v)' = grad b(x, y)$. Ввиду того, что
  $div bf(v) = div bf(v)' = 0$, получаем, что $a(x, y)$ и $b(x, y)$~—
  гармонические функции, т.~е. $Delta a equiv Delta b equiv 0$. Рассмотрим
  функцию $f = a + i b$. Она комплексно-аналитическая, так как имеют место
  уравнения Коши–Римана:
  $
    (partial a)/(partial x) = (partial b)/(partial y) = P(x, y), quad
    (partial a)/(partial y) = -(partial b)/(partial x) = Q(x, y).
  $
  Такая функция $f$ называется комплексным потенциалом
  потока.] <ans:irrotational-potential>

#answer[@pr:torus-periodic-trajectory][#run-in[Указание] $dd phi_2$ гомотопно
  $dd phi_1$.] <ans:torus-periodic-trajectory>

#answer[@pr:hopf-field][Рассмотрим в $RR^4$ линейное дифференциальное уравнение
  $dot(x) = A x$, где
  $
    A = mat(0, 1, , ; -1, 0, , ; , , 0, 1; , , -1, 0),
  $
  и $x = (x_0, x_1, x_2, x_3)$. Интегральные траектории этого уравнения,
  принадлежащие сфере $S^3 = {x : abs(x) = 1}$, и есть искомое множество. Ясно,
  что $x(t) = e^(A t) x(0)$. Если рассматривать $RR^4$ как $CC^2 (z_1, z_2)$,
  где $z_1 = x_1 + i x_0$, $z_2 = x_3 + i x_2$, то интегральная траектория,
  проходящая через точку $(z_1, z_2) in S^3$, имеет вид
  $(e^(i t) z_1, e^(i t) z_2)$, поскольку $e^(A t)$ имеет комплексную запись
  $mat(e^(i t), 0; 0, e^(i t))$. Поставим в соответствие этой траектории точку
  $(z_1 ratio z_2)$, принадлежащую пространству $CC P^1$ (которое #source(
    372,
  )гомеоморфно $S^2$). Соответствие корректно, поскольку любая другая пара
  $(z'_1 ratio z'_2)$, лежащая на той же траектории, отличается от
  $(z_1 ratio z_2)$ лишь множителем $e^(i t)$ и, следовательно, задает ту же
  точку в $CC P^1$. Остается заметить, что построенное отображение
  взаимно-однозначно и непрерывно.] <ans:hopf-field>
