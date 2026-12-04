#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/a23-surface-topology.typ": *
#answers-section(<sec:surface-topology>)
#source(356)

#answer[@pr:triangulations-euler][Разбиения показаны на
  рис.~@fig:square-triangulations.] <ans:triangulations-euler>

#fig(square-triangulations(), caption: [Триангуляции тора, сферы, бутылки Клейна
  и проективной плоскости]) <fig:square-triangulations>

#fig(torus-triangulation(), caption: [Триангуляция
  тора]) <fig:torus-triangulation>

#answer[@pr:triangulation-vertex-bound][#run-in[Указание] Требуемая оценка
  следует из системы неравенств
  $
    V(V - 1) >= 2 E, \
    V - E + F = chi(M), \
    3 F = 2 E.
  $
] <ans:triangulation-vertex-bound>

#answer[@pr:minimal-vertex-triangulations][См. а)~рис.~@fig:torus-triangulation,
  @fig:torus-triangulation-other; б)~рис.~@fig:projective-triangulation.]
<ans:minimal-vertex-triangulations>

#answer[@pr:torus-fourteen-triangles][Минимальная триангуляция тора может быть
  построена путем рассмотрения плоской решетки, состоящей из правильных
  треугольников (см. рис.~@fig:torus-lattices). Следует взять вторую решетку,
  порожденную векторами $bf(e)_1$, $bf(e)_2$, указанными на рисунке.
  Фундаментальной областью этой второй решетки является параллелограмм со
  сторонами $bf(e)_1$, $bf(e)_2$. Отождествляя его противоположные #source(
    357,
  )стороны, получим тор, на котором треугольники исходной правильной решетки
  задают искомую триангуляцию.] <ans:torus-fourteen-triangles>

#figures[
  #fig(torus-triangulation-other(), caption: [Триангуляция тора~— другой
    вариант]) <fig:torus-triangulation-other>
  #fig(projective-triangulation(), caption: [Триангуляция проективной
    плоскости]) <fig:projective-triangulation>
]

#fig(torus-lattices(), caption: [Решетки, порождающие триангуляцию
  тора]) <fig:torus-lattices>

#answer[@pr:projective-six-color-map][См.
  рис.~@fig:projective-map.] <ans:projective-six-color-map>

#fig(projective-map(), caption: [Карта на проективной
  плоскости]) <fig:projective-map>

#answer[@pr:torus-projective-sum][#run-in[Указание] Построить гомеоморфизмы,
  показанные на рис.~@fig:torus-projective-homeomorphisms.]
<ans:torus-projective-sum>

#fig(torus-projective-homeomorphisms()) <fig:torus-projective-homeomorphisms>

#answer[@pr:klein-two-moebius][См. рис.~@fig:klein-two-moebius.]
<ans:klein-two-moebius>

#answer[@pr:pretzel-octagon][См.
  рис.~@fig:pretzel-octagon.] <ans:pretzel-octagon>

#answer[@pr:genus-three-twelve-gon][См.
  рис.~@fig:genus-three-twelve-gon.] <ans:genus-three-twelve-gon>

#source(358)#fig(klein-two-moebius(), caption: [Склейка бутылки Клейна из двух
  листов Мёбиуса]) <fig:klein-two-moebius>

#fig(pretzel-octagon()) <fig:pretzel-octagon>

#source(359)#fig(genus-three-twelve-gon()) <fig:genus-three-twelve-gon>

#figures[
  #fig(utility-graph-moebius(), caption: [Граф «3 домика и 3 колодца» на листе
    Мёбиуса]) <fig:utility-graph-moebius>
  #fig(utility-graph-moebius-symmetric(), caption: [Граф «3 домика и 3 колодца»
    на листе Мёбиуса]) <fig:utility-graph-moebius-symmetric>
]

#fig(punctured-nonorientable()) <fig:punctured-nonorientable>

#source(360)#answer[@pr:utility-graph-projective][См.
  рис.~@fig:utility-graph-moebius. В более симметричном виде искомое вложение
  изображено на рис.~@fig:utility-graph-moebius-symmetric.]
<ans:utility-graph-projective>

#answer[@pr:punctured-nonorientable-embedding][См.
  рис.~@fig:punctured-nonorientable.] <ans:punctured-nonorientable-embedding>

#answer[@pr:four-four-graph][См. рис.~@fig:four-four-graph-torus.]
<ans:four-four-graph>

#fig(four-four-graph-torus(), caption: [Граф «4 домика и 4 колодца» на
  торе]) <fig:four-four-graph-torus>
