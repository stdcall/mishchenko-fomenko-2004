#import "main-defs.typ": *
#import "statements.typ": *
#source(62)
#section[Тензоры] <sec:tensors>

#problem[Определить валентность следующих тензоров:
  #enum(numbering: letter-item)[
    $T_i = (partial f)/(partial x^i)$;
  ][
    $T_(i j) = (partial^2 f)/(partial x^i thin partial x^j)$ в точках, где
    градиент функции $f$ равен нулю;
  ][
    $T_j^i$~— компоненты матрицы линейного оператора векторного пространства;
  ][
    $T_(i j)$~— компоненты матрицы билинейной формы на векторном пространстве.
  ]
] <pr:valence-examples>

#problem[Пусть
  $
    delta_j^i = cases(
      0\, quad & "если" i != j\,,
      1\, quad & "если" i = j.
    )
  $
  Показать, что ${delta_j^i}$ образует тензор валентности (1,~1). Также
  показать, что набор чисел $delta_(i j)$, заданный в каждой системе координат
  формулой
  $
    delta_(i j) = cases(
      1\, quad & i = j\,,
      0\, quad & i != j\,,
    )
  $
  не является тензором типа (0,~2).] <pr:kronecker-delta>

#problem[Пусть ${xi^(i j)}$~— тензор валентности (2,~0). Показать, что числа
  $eta_(i j)$, удовлетворяющие условию $xi^(i j) eta_(j k) = delta_k^i$,
  образуют тензор валентности (0,~2).] <pr:inverse-tensor>

#problem[Пусть матрица $(g_(i j)(x))$~— симметрическая невырожденная
  положительно определенная в некоторой системе координат
  $x = (x^1, dots, x^n)$. Доказать, что все эти ее свойства сохраняются при
  любой регулярной замене координат.] <pr:positive-definite-invariance>

#problem[Привести пример, показывающий, что операция перестановки верхнего и
  нижнего индексов не является тензорной.] <pr:index-swap-not-tensorial>

#problem[Показать, что операция, которая тензору
  $T_(j_1 dots j_q)^(i_1 dots i_p)$ ставит в соответствие набор чисел
  $S_(j_1 dots j_(q+1))^(i_1 dots i_p)$ по формуле
  $
    S_(j_1 dots j_(q+1))^(i_1 dots i_p)
    = partial/(partial x^(j_1)) T_(j_2 dots j_(q+1))^(i_1 dots i_p),
  $
  не является тензорной.] <pr:partial-derivative-not-tensorial>

#problem[Пусть $V_n^m$~— пространство всех тензоров типа $(m, n)$. Показать, что
  если $f: V_n^m -> V_q^p$~— линейное отображение тензорных пространств, то
  компоненты отображения образуют тензор. Определить его
  валентность.] <pr:linear-map-tensor>

#problem[Определить размерность тензорного пространства
  $V_n^m$.] <pr:tensor-space-dimension>

#source(63)#problem[Показать, что любой тензор валентности (2,~0) однозначно
  разлагается в сумму симметрического и кососимметрического слагаемых. Привести
  пример тензора валентности (3,~0), для которого это не
  верно.] <pr:symmetric-skew-decomposition>

#problem[Доказать, что операторы альтернирования и симметрирования являются
  проекторами в пространстве тензоров. Доказать, что если $n > 2$, то сумма этих
  операторов не равна 1. Привести пример тензора (при $n > 2$), лежащего в ядрах
  операторов альтернирования и
  симметрирования.] <pr:alternation-symmetrization-projectors>

#problem[Доказать, что операция перестановки индексов коммутирует с операциями
  альтернирования и симметрирования.] <pr:permutation-commutes>

#problem[Доказать, что композиция операций альтернирования и симметрирования (в
  любом порядке) дает нулевой тензор для любого тензора типа $(0, k)$, где
  $k > 1$.] <pr:alternation-symmetrization-composition>

#problem[Пусть размерность пространства $V$ равна $n$. Определить размерность
  пространства $Lambda^k V$ кососимметрических
  тензоров.] <pr:exterior-power-dimension>

#problem[Пусть размерность пространства $V$ равна $n$. Определить размерность
  пространства $S^k V$ симметрических тензоров.] <pr:symmetric-power-dimension>

#problem[Описать все инвариантные тензоры рангов 0, 1, 2, 3, 4. Здесь тензор
  называется инвариантным, если его компоненты не меняются ни при каких заменах
  координат.] <pr:invariant-tensors>

#problem[Показать, что смешанное и векторное произведения в $RR^3$ задаются
  тензорами типа $(0, 3)$ и $(1, 2)$ соответственно. Выписать их компоненты в
  произвольном базисе. Показать, что компоненты этих тензоров связаны операцией
  опускания и поднимания индексов.] <pr:mixed-cross-product>

#problem[Выразить через коэффициенты характеристического многочлена оператора
  $(c_j^i)$ величины $det c$, $c_i^i$, $c_i^j c_j^i$, $c_i^j c_j^k c_k^i$ и
  т.~д.] <pr:characteristic-traces>

#problem[Представить определитель линейного оператора как результат выполнения
  последовательности элементарных тензорных
  операций.] <pr:determinant-tensor-operations>

#problem[Пусть дан набор величин $S^(i_1 dots i_p)$. Доказать, что если при
  некотором фиксированном $q$ набор величин
  $
    S^(i_1 dots i_p) T_(i_1 dots i_q), quad q < p,
  $
  является тензором при любом выборе тензора $T_(i_1 dots i_q)$, то и
  $S^(i_1 dots i_p)$ также тензор.] <pr:quotient-law>

#problem[Если $v_(i j)$~— тензор и в некоторой системе координат имеет место
  уравнение $a v_(i j) + b v_(j i) = 0$ ($a$ и $b$~— числа), то это уравнение
  справедливо в любой другой системе координат. Кроме того, если $v_(i j) != 0$,
  то или $a = b$, или $a = -b$.] <pr:symmetry-equation-invariance>

#problem[Пусть $g_(i j)$~— метрический тензор. Доказать, что если тензоры
  $g_(i j) P_k^j$ и $g_(i j) Q_k^j$ симметричны, то после опускания верхнего
  индекса тензор $P Q + Q P$ симметричен, а $P Q - Q P$
  антисимметричен.] <pr:metric-commutator-symmetry>

#source(64)#problem[Пусть $f$~— гладкая функция на римановом многообразии $M$ с
  метрикой $g_(i j)$. Доказать, что векторное поле $bf(v) = grad f$, компоненты
  которого задаются равенством
  $
    v^i = g^(i j) (partial f)/(partial x^j),
  $
  перпендикулярно поверхностям уровня функции $f$.] <pr:gradient-level-surfaces>

#problem[Пусть $A_j^i$~— тензорное поле типа (1,~1) на многообразии $M$.
  Доказать, что формула
  $
    N(bf(X), bf(Y)) = A^2 lr([bf(X), bf(Y)]) - A[A bf(X), bf(Y)]
    - A[bf(X), A bf(Y)] + [A bf(X), A bf(Y)],
  $
  где $bf(X)$, $bf(Y)$~— векторные поля на $M$, определяет тензорное поле
  $N_(j k)^i$ типа (1,~2).] <pr:nijenhuis-tensor>

#theory[
  Если дан оператор $A: V -> V$, то определены операторы
  $
    & A^(times.o k): V^(times.o k) -> V^(times.o k), \
    & Lambda^(times.o k) A: Lambda^(times.o k) V
      -> Lambda^(times.o k) V, \
    & S^(times.o k) A: S^(times.o k) V -> S^(times.o k) V.
  $
]

#problem[Найти $tr Lambda^q A$ через коэффициенты характеристического многочлена
  $A$ в $n$-мерном пространстве $V$.] <pr:exterior-power-trace>

#problem[Выразить через след и определитель оператора $A$ величины
  $tr A times.o A$, $tr A^(times.o k)$,
  $det A times.o A$.] <pr:tensor-power-trace-det>

#problem[Доказать, что для $xi in Lambda^p (V)$, $omega in Lambda^1 (V)$,
  $omega != 0$, равенство $xi and omega = 0$ выполняется тогда и только тогда,
  когда $xi = omega and eta$ для некоторого
  $eta in Lambda^(p-1) (V)$.] <pr:wedge-divisibility>

#problem[Доказать, что если тензор $T_(i j k)$ симметричен по первым двум
  индексам и кососимметричен по второму и третьему, то он равен
  нулю.] <pr:symmetric-skew-zero>

#problem[Доказать, что если $a_(i j)$~— симметрический, $b^(i j)$~—
  кососимметрический тензоры, то
  $a_(i j) b^(i j) = 0$.] <pr:symmetric-skew-contraction>

#theory[
  В следующих задачах векторы $e_i$ образуют базис пространства $V$, а $e^i$~—
  дуальный базис пространства $V^*$, т.~е. $e^i lr((e_j)) = delta_j^i$.
]

#problem[Найти значение тензора $e_2 times.o e^1 + (e_1 + 3 e_3) times.o e^2$ на
  паре $e^1 + e^2 + e^3$, $e_1 + 5 e_2 + 4 e_3$.] <pr:tensor-value-pair>

#problem[Найти значение тензора
  #multline[$
    (e^1 times.o e^2 + e^2 times.o e^3 + e^2 times.o e^2)
    times.o grow((e^1 times.o e^1 times.o (e^1 - e^3))) - \
    - grow((e^1 times.o e^1 times.o (e^1 - e^3)))
    times.o (e^1 times.o e^2 + e^2 times.o e^3 + e^2 times.o e^2)
  $]
  на наборе $e_1$, $e_1 + e_2$, $e_2 + e_3$, $e_2, e_2$.] <pr:tensor-value-set>

#source(65)#problem[Все координаты тензора $T$ типа (2,~3) в базисе
  $(e_1, e_2, e_3)$ равны 1. Найти координату $tilde(T)_(123)^(12)$ этого
  тензора в базисе
  $
    (tilde(e)_1, tilde(e)_2, tilde(e)_3)
    = (e_1, e_2, e_3) mat(1, 2, 3; 0, 1, 2; 0, 0, 1).
  $] <pr:coordinate-change-ones>

#problem[Найти координаты:
  #enum(numbering: letter-item)[
    $T_(21)^1$ тензора
    $e_1 times.o e^1 times.o e^2 + e_2 times.o e^1 times.o e^2$
    в базисе
    $
      (tilde(e)_1, tilde(e)_2) = (e_1, e_2) mat(1, 1; 2, 3);
    $
  ][
    $tilde(T)_(31)^(12)$ тензора $e_3 times.o e_1 times.o e^2 times.o e^1
    + e_1 times.o e_2 times.o e^3 times.o e^3$ в базисе
    $
      (tilde(e)_1, tilde(e)_2, tilde(e)_3)
      = (e_1, e_2, e_3) mat(1, 0, 0; 2, 1, 0; 3, 2, 1).
    $
  ]
] <pr:coordinate-change-examples>

#problem[Найти координаты тензоров:
  #enum(numbering: letter-item)[
    $(e_1 + e_2) times.o (e_1 - e_2)$;
  ][
    $(e_1 + 2 e_2) times.o (e_1 + e_2)
    - (e_1 + e_2) times.o (e_1 + 2 e_2)$.
  ]
] <pr:tensor-coordinates>

#problem[Найти свертку тензоров:
  #enum(numbering: letter-item)[
    $(e_1 + 3 e_2 - e_3) times.o (e^1 - 2 e^3 + 3 e^4)
    - (e_1 + e_3) times.o (e^1 - 3 e^3 + e^4)$;
  ][
    $e_1 times.o (e^1 + e^2 + e^3 + 3 e^4)
    + e_2 times.o (e^1 + 2 e^2 + 3 e^3 + 4 e^4)
    + 2 e_3 times.o (e^1 - e^2 - e^4)$.
  ]
] <pr:contraction-examples>

#problem[Применить линейный оператор, заданный тензором $e_3 times.o e^1$, к
  вектору $e_1 + e_2 + e_3 + e_4$.] <pr:operator-from-tensor>

#problem[Тензор $(e_1 + e_2) times.o (2 e^1 - e^3)$ задает линейный оператор
  $A$. Какой тензор задает оператор $A^2$?] <pr:operator-square-tensor>

#problem[Скалярное произведение задано матрицей
  $
    mat(2, 1, 0, 0; 1, 1, 0, 0; 0, 0, 1, 1; 0, 0, 1, 2).
  $
  Поднять и опустить индекс у тензоров:
  #enum(numbering: letter-item)[
    $e_3 times.o e^1 + e_4 times.o e^2$;
  ][
    $(e_3 + e_4) times.o (e^1 + e^2) - e_3 times.o (e^1 + e^3)$;
  ][
    $T_j^i = delta_(2 i) + delta_(4 j)$.
  ]
] <pr:raise-lower-index>
