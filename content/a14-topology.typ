#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/a14-topology.typ": *
#answers-section(<sec:topology>)

#answer[@pr:closed-bounded-noncompact][В качестве пространства $X$ возьмем
  пространство $l_2$, элементами которого являются последовательности
  действительных чисел $x = (x_1, x_2, dots, x_n, dots)$, удовлетворяющих
  условию $norm(x)^2 = sum_(n=1)^oo abs(x_n)^2 < oo$. В качестве пространства
  $Y subset X$ возьмем сферу в $X$, т.~е. множество таких $x$, для которых
  $norm(x)^2 = 1$. Рассмотрим в $Y$ последовательность точек $x_i$, у которых на
  $i$-м месте стоит 1, а на остальных~— 0. Эта бесконечная последовательность не
  имеет предельной точки, поскольку $norm(x_i - x_j) = sqrt(2)$ для любых
  $i != j$. Следовательно, $Y$ не является
  компактом.] <ans:closed-bounded-noncompact>

#fig(mutual-bijections()) <fig:mutual-bijections>

#answer[@pr:compact-connected-path][Нет. Если топологическое метрическое
  компактное пространство связно, оно не обязательно линейно связно. Известный
  пример~— множество точек на плоскости $(x, y)$, задаваемое так:
  $
    {y = sin 1/x, 0 < x <= 1} union {(x = 0; -1 <= y <= 1)}.
  $
] <ans:compact-connected-path>

#answer[@pr:bijections-not-homeomorphic][Пример см. на
  рис.~@fig:mutual-bijections.] <ans:bijections-not-homeomorphic>
