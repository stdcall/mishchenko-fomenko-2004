#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/a15-homotopy-degree.typ": *
#answers-section(<sec:homotopy-degree>)

#source(304)#answer[@pr:analytic-gradient-flows][а)~Интегральными траекториями
  векторного поля $grad(Re z^n)$ являются линии уровня сопряженной функции
  $Im z^n = r^n sin n phi$. Единственной особой точкой поля $grad(Re z^n)$
  является $z = 0$, так как только в этой точке $f'(z) = 0$. Точка $z = 0$~—
  вырожденное седло. См. рис.~@fig:power-flows.

  #fig(power-flows()) <fig:power-flows>

  Сделаем малое возмущение функции $z^n -> product_(i=1)^n (z - epsilon_i)$.
  Тогда особая точка распадается на $n - 1$ невырожденных седел 2-го порядка.
  Рассмотрим поведение интегральных траекторий вблизи одной из особых точек.
  Разложим функцию в ряд Тейлора:
  $
    f(z) = f(a_i) + f'(a_i)(z - a_i) + (f''(a_i))/2 (z - a_i)^2 + dots
  $
  Разложение начинается с члена 2-го порядка, так как $f'(a_i) = 0$. При этом
  $f''(a_i) != 0$ (невырожденная критическая точка), поскольку $f''(a_i) = 0$
  #source(305)тогда и только тогда, когда $a_i$ является кратным корнем для
  $f'(z)$. (См. также рис.~@fig:sphere-flows, @fig:splitting-flows.)

  б)~Для функции $f(z) = z + 1/z$, переходя к полярным координатам
  ($z = rho e^(i phi)$), имеем:
  $
    Re(f(z)) = (rho + 1/rho) cos phi, quad
    Im(f(z)) = (rho - 1/rho) sin phi.
  $
  Начало координат является особой точкой, так как функция $1/z$ разрывна.
  Производная функции $f(z)$ равна $1 - 1/z^2$, т.~е. особые точки~— это $z = 1$
  и $z = -1$. Обе точки невырождены. Рассмотрим интегральные траектории поля
  $grad(Re f(z))$. Они задаются уравнениями $(rho - 1/rho) sin phi = c$. Для
  интегральных траекторий, входящих в особые точки и выходящих #source(306)
  #source(307) из особых точек, т.~е. для сепаратрис, $c = 0$. Отсюда получаем,
  что сепаратрисы задаются уравнениями $rho = 1$ (единичная окружность,
  состоящая из двух сепаратрис) и $phi = 0, plus.minus pi$ (вещественная ось,
  состоящая из четырех сепаратрис). Аналогичным образом можно построить
  сепаратрисы поля $grad(Im f(z))$, которые задаются уравнениями
  $(rho + 1/rho) cos phi = plus.minus 2$ и имеют вид двух касающихся петель. См.
  рис.~@fig:zhukovsky-sphere, @fig:flow-around-disc. См. также
  рис.~@fig:sphere-flows.

  #fig(zhukovsky-sphere()) <fig:zhukovsky-sphere>

  #fig(flow-around-disc()) <fig:flow-around-disc>

  #fig(sphere-flows()) <fig:sphere-flows>

  #fig(splitting-flows()) <fig:splitting-flows>

  в)~$f(z) = z + 1/z^2$. Рассмотрим $grad Re f(z)$. Интегральные траектории
  этого потока являются линиями уровня функции $Im f(z)$:
  $
    Im f(z) = y - (2 x y)/(x^2 + y^2)^2 = r sin phi - (sin 2 phi)/r^2.
  $
  Аналогично ищем линии уровня функции $Re f(z) = r cos phi + (cos 2 phi)/r^2$.

  г)~Особые точки функции $f(z) = z + 1/(z - 2)$~— это $z = 2$ (полюс) и
  $z = 1$, $z = 3$ (нули функции $f'(z)$). Особые точки $z = 1$ и $z = 3$
  являются #source(308)невырожденными седлами, так как $f''(1) != 0$ и
  $f''(3) != 0$. В окрестности точки $z = 2$ интегральные траектории векторных
  полей $grad(Re f(z))$ и $grad(Im f(z))$ качественно устроены так же, как и
  соответствующие траектории для функции $f(z) = 1/z$ в окрестности нуля.

  д)~См. рис.~@fig:logarithm-flows.

  е)~См. рис.~@fig:dipole.

  #figures[
    #fig(logarithm-flows()) <fig:logarithm-flows>
    #fig(dipole()) <fig:dipole>
  ]

  з)~Особые точки функции $f(z) = z^3 (z - 1)^100 (z - 2)^900$, т.~е. нули
  производной $f'(z)$, следующие: $z_1 = 0$~— седло второго порядка, $z_2 = 1$~—
  седло 99-го порядка, $z_3 = 2$~— седло 899-го порядка, $z_4 approx "0,005"$ и
  $z_5 approx "1,1"$ (это корни квадратного уравнения
  $1003 z^2 - 1109 z + 6 = 0$)~— невырожденные седла. Локально в окрестности
  каждой особой точки интегральные траектории ведут себя так же, как в
  окрестности седел соответствующего порядка.

  к)~Функцию $f(z) = 1 + z^4 (z^4 - 4)^44 (z^44 - 44)^444$ в окрестности точки
  $z = 0$ можно заменить на $tilde(f)(z) = 1 + 4^44 44^444 z^4$. От этого
  качественная картина поведения линий в окрестности точки $z = 0$ не изменится.
  Но добавление постоянной не изменяет вид траекторий, поэтому можно
  рассматривать функцию $f_1(z) = c z^4$ в окрестности нуля, где
  $c = 4^44 44^444$. Точка $z = 0$ является вырожденной особой точкой для
  функции $f_1(z)$ (а значит, и для функции $f(z)$). При подходящем малом
  возмущении эта особая точка распадется на три невырожденные особые точки.

  #source(309)л)~Функция $f(z) = 1/100 ln ((z - 2 i)/(z - 4))^3$ имеет
  логарифмические особенности в точках $z = 2 i$ и $z = 4$. Кроме них особых
  точек нет.

  м)~Для упрощения записи функции $f(z) = 1/(z^2 + 2 z - 1)$ сделаем сдвиг
  $w = z + 1$. Тогда $g(w) = f(w - 1) = 1/(w^2 - 2)$. Точки
  $w = plus.minus sqrt(2)$~— особые точки (полюса) функции $g(w)$. Особые точки
  векторных полей $grad(Re f(z))$ и $grad(Im f(z))$ совпадают с нулями функции
  $f'(z)$. Отсюда $w = 0$~— особая точка, причем невырожденная, поскольку
  $g''(0) != 0$.

  н)~Точка $z = 0$ является особой точкой для функции $f(z) = 2/z + 21 ln z^2$.
  Кроме того, $z = 1\/21$~— особая точка векторных полей $grad(Re f(z))$ и
  $grad(Im f(z))$, поскольку $f'(1\/21) = 0$.

  о)~Точка $z = 0$ является особой точкой для функции $f(z) = z^5 + 2 ln z$.
  Нули производной $f'(z)$~— это корни уравнения $z^5 = -2\/5$ (вершины
  пятиугольника). В этих точках $z_1, dots, z_5$ имеем:
  $f(z) tilde f(z_i) + k_i lr((z - z_i))^2 + dots$, где $k_i != 0$,
  $i = 1, dots, 5$.

  п)~Точки $z = 1$ и $z = -10 i$~— особые точки функции
  $
    f(z) = 2 ln (z - 1)^2 - 4/3 ln (z + 10 i)^3.
  $
  При этом $f'(z) != 0$ для всех значений $z$.

  р)~Точки $z = 0$ и $z = i$ являются особыми точками функции
  $f(z) = 1/z^3 - 1/((z - i)^3)$ (полюса третьего порядка). Дифференцируем:
  $f'(z) = -3/z^4 + 3/((z - i)^4) = 0$. Получаем три точки, в которых
  $f'(z) = 0$:
  $
    i/2, quad (-1 + i)/2, quad (1 + i)/2.
  $
  Интегральные траектории векторных полей
  $
    grad(Re f(z)) quad "и" quad grad(Im f(z))
  $
  на бесконечности ведут себя так же, как и интегральные траектории
  соответствующих векторных полей для функции
  $1\/z^4$.] <ans:analytic-gradient-flows>

#answer[@pr:analytic-gradient-index][а,~б)~См.
  рис.~@fig:power-index-circles.] <ans:analytic-gradient-index>

#answer[@pr:two-singularities-surfaces][а)~См.
  рис.~@fig:sphere-two-singularities.] <ans:two-singularities-surfaces>

#answer[@pr:one-singularity-surfaces][См.: а)~рис.~@fig:sphere-square-flow,
  @fig:sphere-one-singularity; б)~рис.~@fig:torus-one-singularity;
  в)~рис.~@fig:pretzel-one-singularity; г)~рис.~@fig:genus-one-singularity;
  д)~рис.~@fig:projective-square-flow, @fig:projective-one-singularity;
  е)~рис.~@fig:klein-one-singularity, @fig:klein-aabb-singularity;
  ж)~рис.~@fig:nonorientable-one-singularity.] <ans:one-singularity-surfaces>

#source(310)#fig(power-index-circles()) <fig:power-index-circles>

#figures[
  #fig(sphere-two-singularities()) <fig:sphere-two-singularities>
  #fig(sphere-square-flow()) <fig:sphere-square-flow>
]

#source(311)#fig(sphere-one-singularity(), caption: [Векторное поле на сфере с
  одной особенностью
  $S^2 = a b b^(-1) a^(-1)$]) <fig:sphere-one-singularity>

#fig(torus-one-singularity(), caption: [Векторное поле на торе с одной
  особенностью $T^2 = a b a^(-1) b^(-1)$]) <fig:torus-one-singularity>

#fig(pretzel-one-singularity(), caption: [Векторное поле на кренделе
  $a b a^(-1) b^(-1) c^(-1) d^(-1) c d$]) <fig:pretzel-one-singularity>

#source(312)#fig(
  genus-one-singularity(),
  caption: [Векторное поле с одной особой точкой на ориентированной поверхности
    рода $g$:
    $a_1 b_1 a_1^(-1) b_1^(-1) dotsm a_g b_g a_g^(-1) b_g^(-1)$],
) <fig:genus-one-singularity>

#figures[
  #fig(projective-square-flow()) <fig:projective-square-flow>
  #fig(projective-one-singularity(), caption: [Поле на $RR P^2$ с одной особой
    точкой $RR P^2 = a b a b$]) <fig:projective-one-singularity>
]

#fig(klein-one-singularity(), caption: [Векторное поле на бутылке Клейна с одной
  особенностью
  $bb(K) L = a b a^(-1) b$]) <fig:klein-one-singularity>

#source(313)#fig(klein-aabb-singularity(), caption: [Поле с одной особенностью
  на $bb(K) L = a a b b$ (бутылка Клейна)]) <fig:klein-aabb-singularity>

#fig(nonorientable-one-singularity(), caption: [Поле с одной особой точкой на
  неориентируемой поверхности общего вида]) <fig:nonorientable-one-singularity>
