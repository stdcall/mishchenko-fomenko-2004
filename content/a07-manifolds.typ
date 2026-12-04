#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/a07-manifolds.typ": *
#answers-section(<sec:manifolds>)
#source(288)

#answer[@pr:sphere-smooth-atlas][В качестве карт можно взять множества
  $U_k^plus.minus$, $k = 0, dots, n$, задаваемые следующими неравенствами:
  $U_k^+ = {x_k > 0}$, $U_k^- = {x_k < 0}$. В качестве координатных функций в
  карте $U_k^plus.minus$ следует взять все декартовы координаты за исключением
  $x_k$. Минимальный атлас содержит две карты.] <ans:sphere-smooth-atlas>

#answer[@pr:torus-smooth-atlas][Воспользоваться тем, что тор $T^2$ гомеоморфен
  декартову произведению $S^1 times S^1$, и свести задачу к предыдущей при
  $n = 1$.] <ans:torus-smooth-atlas>

#answer[@pr:real-projective-smooth][Проективное пространство $RR P^n$ есть
  множество классов эквивалентности наборов
  $(x_0 ratio x_1 ratio dots ratio x_n)$, где $x_i in RR$, $sum x_i^2 != 0$, а
  отношение эквивалентности задано следующим образом:
  $
    (x_0 ratio x_1 ratio dots ratio x_n)
    tilde (lambda x_0 ratio lambda x_1 ratio dots ratio lambda x_n),
  $
  где $lambda in RR$, $lambda != 0$. Введем на $RR P^n$
  вещественно-аналитическую структуру. Для этого покроем $RR P^n$ набором из
  $(n + 1)$ карты. Рассмотрим наборы $(x_0 ratio x_1 ratio dots ratio x_n)$, для
  которых $x_i != 0$. Множество таких наборов естественно отождествляется с
  $RR^n$, а именно:
  $
    (x_0 ratio x_1 ratio dots ratio x_n) |-> (
      x_0/x_i, dots, x_(i-1)/x_i, x_(i+1)/x_i, dots, x_n/x_i
    ).
  $
  Легко видеть, что это соответствие корректно определено. Осталось рассмотреть
  функции перехода от $i$-й карты к $j$-й карте. Пусть $x_k^((i))$~— $k$-я
  координата набора $(x_0 ratio x_1 ratio dots ratio x_n)$ в $i$-й карте, а
  $x_l^((j))$~— $l$-я координата в $j$-й карте (пусть для простоты $i < j$).
  Тогда
  $
    x_1^((i)) = x_1^((j))/x_(i+1)^((j)), dots, x_i^((i))
    = x_i^((j))/x_(i+1)^((j)), x_(i+1)^((i)) = x_(i+2)^((j))/x_(i+1)^((j)),
    dots, x_(j-1)^((i)) = x_j^((j))/x_(i+1)^((j)), \
    x_j^((i)) = 1/x_(i+1)^((j)), x_(j+1)^((i))
    = x_(j+1)^((j))/x_(i+1)^((j)), dots, x_n^((i)) = x_n^((j))/x_(i+1)^((j)).
  $
  Таким образом, функции перехода не только гладкие, но и
  вещественно-аналитические.] <ans:real-projective-smooth>

#answer[@pr:complex-projective-smooth][См.
  задачу~@pr:real-projective-smooth.] <ans:complex-projective-smooth>

#answer[@pr:function-graph-manifold][а)~Атлас состоит из одной карты с
  координатными функциями $(x_1, dots, x_n)$.] <ans:function-graph-manifold>

#answer[@pr:stereographic-diffeomorphism][Используя локальные координаты,
  вычислить ранг матрицы Якоби отображения.] <ans:stereographic-diffeomorphism>

#source(289)#answer[@pr:jacobi-matrix-composition][#run-in[Указание]
  Воспользоваться правилом дифференцирования сложных
  функций.] <ans:jacobi-matrix-composition>

#answer[@pr:jacobi-rank-projection][Ранг равен 1.] <ans:jacobi-rank-projection>

#answer[@pr:torus-coordinates-smooth][#run-in[Указание] Композиция гладких
  отображений является гладким отображением.] <ans:torus-coordinates-smooth>

#answer[@pr:torus-gauss-map][#run-in[Указание] Написать формулы, явно выражающие
  координаты нормали в локальных координатах тора.] <ans:torus-gauss-map>

#answer[@pr:sphere-to-projective-plane][Однородные координаты прямой гладко
  зависят от локальных координат на сфере, а локальные координаты на $RR P^2$, в
  свою очередь, выражаются через однородные
  координаты.] <ans:sphere-to-projective-plane>

#answer[@pr:so2-circle][Представить элементы группы $SO(2)$ как повороты
  плоскости на некоторый угол вокруг начала координат. Группа $O(2)$ гомеоморфна
  объединению двух экземпляров $S^1$.] <ans:so2-circle>

#answer[@pr:so3-projective-space][Представить элементы группы $SO(3)$ как
  повороты пространства вокруг некоторой оси на некоторый
  угол.] <ans:so3-projective-space>

#answer[@pr:general-linear-manifold][Группы $GL(n, RR)$ и $GL(n, CC)$ являются
  открытыми множествами в пространствах соответственно всех вещественных и всех
  комплексных матриц.] <ans:general-linear-manifold>

#fig(torus-square-rings()) <fig:torus-square-rings>

#fig(projective-square-rings()) <fig:projective-square-rings>

#source(290)#fig(klein-square-rings()) <fig:klein-square-rings>

#fig(torus-eversion()) <fig:torus-eversion>

#answer[@pr:coordinate-cross-not-manifold][Любая окрестность начала координат
  распадается не менее чем на 4 компоненты связности при выбрасывании начала
  координат, чего не может быть на
  многообразии.] <ans:coordinate-cross-not-manifold>

#source(291)#answer[@pr:triangles-smooth][а)~Да; б)~нет.] <ans:triangles-smooth>

#answer[@pr:dimension-invariance][#run-in[Указание] Использовать свойства ранга
  произведения двух матриц.] <ans:dimension-invariance>

#answer[@pr:smooth-homeomorphism-not-diffeo][$f: RR^1 -> RR^1$,
  $f(x) = x^3$.] <ans:smooth-homeomorphism-not-diffeo>

#answer[@pr:compatible-smooth-functions][Координатные функции являются частным
  случаем гладкой функции на многообразии.] <ans:compatible-smooth-functions>

#answer[@pr:euclidean-charts-atlas][Воспользоваться
  задачей~@pr:ball-space-diffeomorphism.] <ans:euclidean-charts-atlas>

#answer[@pr:moebius-immersion][См. рис.~@fig:cross-cap из
  §~@sec:known-surfaces.] <ans:moebius-immersion>

#answer[@pr:glued-rings][а)~См. рис.~@fig:torus-square-rings.

  б)~См. рис.~@fig:projective-square-rings.

  г)~См. рис.~@fig:klein-square-rings.

  д)~См. рис.~@fig:klein-square-rings.

  е)~#run-in[Указание] Ответ зависит от четности чисел $p$ и $q$. Могут
  получиться только три поверхности из пунктов а), б) и г).] <ans:glued-rings>

#answer[@pr:torus-inside-out][См.
  рис.~@fig:torus-eversion.] <ans:torus-inside-out>

#answer[@pr:torus-two-planes][Рассмотрим сечение тора плоскостью, проходящей
  через ось вращения. Пусть плоскость $Pi$ перпендикулярна плоскости сечения и
  проходит так, как показано на рисунке. Искомые плоскости отстоят от $Pi$ на
  расстояние $epsilon$ в обе стороны. См. рис.~@fig:torus-height-sections и
  рис.~@fig:torus-square-band.] <ans:torus-two-planes>

#fig(torus-height-sections()) <fig:torus-height-sections>

#source(292)#fig(torus-square-band()) <fig:torus-square-band>

#fig(klein-square-band()) <fig:klein-square-band>

#answer[@pr:klein-two-holes][См.
  рис.~@fig:klein-square-band.] <ans:klein-two-holes>

#answer[@pr:curve-isotopy][Два варианта ответа показаны на
  рис.~@fig:curve-isotopy-first и на рис.~@fig:curve-isotopy-second. Заметим,
  что если поверхность неподвижна, а деформировать можно лишь кривую
  (посредством изотопии), то нельзя одну отмеченную кривую перевести в другую,
  так как они представляют разные элементы в фундаментальной группе поверхности:
  $a$ и $a dot.c b$.] <ans:curve-isotopy>

#answer[@pr:curve-pairs-isotopy][Два варианта искомой деформации показаны на
  рис.~@fig:curve-pairs-first и рис.~@fig:curve-pairs-second. Так же, как и в
  предыдущей задаче, одну пару кривых нельзя перевести в другую их изотопией на
  неподвижной поверхности, так как они образуют разные пары элементов
  фундаментальной группы поверхности: $a$, $b$ и $a$,
  $a dot.c b$.] <ans:curve-pairs-isotopy>

#answer[@pr:topological-man][а)~Да, деформация показана на
  рис.~@fig:man-unlinks-hands.

  б)~Нет, см. объяснение на рис.~@fig:man-with-watch.] <ans:topological-man>

#source(293)#fig(curve-isotopy-first()) <fig:curve-isotopy-first>

#fig(curve-isotopy-second()) <fig:curve-isotopy-second>

#source(294)#fig(curve-pairs-first()) <fig:curve-pairs-first>

#fig(curve-pairs-second()) <fig:curve-pairs-second>

#source(295)#fig(man-unlinks-hands()) <fig:man-unlinks-hands>

#source(296)#fig(man-with-watch()) <fig:man-with-watch>
