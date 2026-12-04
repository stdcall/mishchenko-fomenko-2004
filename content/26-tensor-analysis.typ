#import "main-defs.typ": *
#import "statements.typ": *
#section[Тензорный анализ] <sec:tensor-analysis>

#problem[Пусть $V_1$ и $V_2$~— линейные пространства. Доказать изоморфизмы
  $
    Lambda^k lr((V_1 plus.o V_2)) = limits(plus.o)_(i + j = k)
    Lambda^i lr((V_1)) times.o Lambda^j lr((V_2)), \
    S^k lr((V_1 plus.o V_2)) = limits(plus.o)_(i + j = k) S^i lr((V_1))
    times.o S^j lr((V_2)).
  $
] <pr:exterior-symmetric-sum>

#problem[Доказать, что
  $
    T_(j_1)^(\[ i_1) dotsm T_(j_p)^(i_p \]) = T_(\[ j_1)^(\[ i_1) dotsm
    T_(j_p \])^(i_p \]) = T_(\[ j_1)^(i_1) dotsm T_(j_p \])^(i_p).
  $
] <pr:alternation-products>

#problem[Доказать, что если для кососимметрического тензора $v^(i j k)$
  выполнено $v^(\[ i_1 i_2 i_3) v^(j_1 j_2 \] j_3) = 0$, то
  $v^(\[ i_1 i_2 i_3) v^(j_1 \] j_2 j_3) = 0$.] <pr:alternation-index-shift>

#problem[Верно ли, что если трехвалентный ковариантный тензор удовлетворяет
  условиям
  $
    T_(i j k) = T_(j i k), quad T_(i j k) u^i u^j u^k = 0
  $
  при любом выборе контравариантного вектора $u$, то компоненты тензора
  удовлетворяют условию
  $
    T_(i j k) + T_(j k i) + T_(k i j) = 0.
  $
] <pr:symmetric-cubic-cyclic>

#problem[Доказать, что если соотношение
  $
    u_(alpha beta)^gamma v^alpha v^beta w_gamma = 0
  $
  справедливо при любом выборе тензоров $v^alpha$, $w_alpha$, удовлетворяющих
  условию $v^alpha w_alpha = 0$, то
  $
    u_((alpha beta))^gamma = s_(\( alpha) delta_(beta \))^gamma,
  $
  где $s_alpha$~— некоторый тензор.] <pr:symmetrized-delta>

#source(184)#problem[Доказать, что если размерность пространства $V$ больше 2,
  то $Lambda^2 lr((Lambda^2 V))
  equiv.not Lambda^4 V$.] <pr:exterior-square-not-fourth>

#problem[Доказать, что если $tr Lambda^q A = 0$ для всех $q > 0$, то оператор
  $A$ нильпотентен.] <pr:exterior-trace-nilpotent>

#problem[Пусть в пространстве $V$ размерности $n$ задан линейный оператор $A$.
  Если оператор $Lambda^(n - 1) A$ в пространстве $Lambda^(n - 1) V$ ненулевой,
  то он либо невырожден, либо имеет ранг 1.] <pr:exterior-power-rank>

#problem[Доказать, что если оператор $A$ диагонализуем, то оператор
  $A^(times.o k)$ также диагонализуем.] <pr:tensor-power-diagonalizable>

#problem[Доказать, что ранг тензора $A_(i j) = a_i b_j$ равен единице, а ранг
  тензора $a_i b_j + a_j b_i$ равен 2.] <pr:tensor-rank-examples>

#problem[Какому условию должен удовлетворять тензор $A_(i j)$, чтобы он имел вид
  $A_(i j) = a_i b_j$?] <pr:rank-one-condition>

#problem[Доказать, что если тензор $T_(i j k)$ симметричен по первым двум
  индексам, то
  $
    T_((i j k)) = 1/3 (T_(i j k) + T_(j k i) + T_(k i j)).
  $
] <pr:symmetrization-cyclic>

#problem[Доказать, что если тензор $T_(i j k)$ кососимметричен по первым двум
  индексам, то
  $
    T_([i j k]) = 1/3 (T_(i j k) + T_(j k i) + T_(k i j)).
  $
] <pr:alternation-cyclic>

#problem[Даны тензоры $a_(i j)$ и $b^(k l m)$. Построить из них путем одного
  умножения и свертывания тензоры первой, третьей и пятой валентностей. Сколько
  их будет?] <pr:product-contraction-count>

#problem[Пусть тензор $T_(i j k l)$ обладает свойствами
  $
    T_(h i j k) + T_(h i k j) = 0, quad
    T_(h i j k) + T_(h j k i) + T_(h k i j) = 0.
  $
  #enum(numbering: letter-item)[Доказать, что если
    $T_(h i j k) - T_(h j i k) = 0$, то $T_(h i j k) = 0$.][Доказать, что если
    $T_(h i j k) + T_(h j i k) = 0$, то $T_(h i j k) = 0$.]
] <pr:curvature-like-tensor-zero>

#problem[Показать, что если трехвалентный тензор $T_(i j)^h$ удовлетворяет
  условиям
  $
    T_(i j)^h = T_(j i)^h, quad T_(i j)^h u^i u^j = 0
  $
  для любого тензора (вектора) $u^j$, то тензор $T_(i j)^h$
  нулевой.] <pr:symmetric-quadratic-zero>

#problem[Показать, что если тензор $T_(i_1 dots i_m)$ удовлетворяет условиям
  $
    T_(i_1 dots i_m) u^(i_1) dotsm u^(i_m) = 0
  $
  при любом выборе тензора (вектора) $u^i$, то
  $T_((i_1 dots i_m)) = 0$.] <pr:symmetric-part-zero>

#theory[Пусть $phi: U -> V$~— диффеоморфизм областей евклидова пространства.
  Пусть тензорное поле $T$ типа $(p, q)$ на $V$ имеет в координатах
  $(x) = (x^1, dots, x^n)$ компоненты $T_(j_1 dots j_q)^(i_1 dots i_p)$. Ясно,
  что композиция $(x compose phi)$ #source(185)определяет криволинейные
  координаты на $U$. Определим тензорное поле $phi^* T$ на $U$ в этой системе
  координат следующей формулой:
  $
    (phi^* T)_(j_1 dots j_q)^(i_1 dots i_p) = T_(j_1 dots j_q)^(i_1 dots i_p)
    compose phi.
  $

  Пусть $bf(X)$~— гладкое векторное поле, а $T$~— некоторое гладкое тензорное
  поле. Поле $bf(X)$ определяет однопараметрическую группу $phi_t$ (напомним,
  что $phi_t$ определяется из дифференциального уравнения
  $lr(dd/(dd t) phi_t lr((P)) |)_(t = 0) = bf(X)(P)$). Определим производную Ли
  тензорного поля $T$ вдоль векторного поля $bf(X)$ формулой
  $
    L_(bf(X)) T(P) = lim_(t -> 0) ((phi_t^* T)(P) - T(P))/t.
  $
]

#problem[Доказать, что если тензорное поле $T$ имеет тип $(0, 0)$, т.~е.
  является гладкой функцией, то
  $phi^* T = T compose phi$.] <pr:pullback-function>

#problem[Доказать, что если тензорное поле $T$ имеет тип $(1, 0)$, т.~е.
  является векторным, то
  $
    (phi^* T)(P) = (dd phi|_P)^(-1) T(phi(P)).
  $
] <pr:pullback-vector>

#problem[Доказать, что если тензорное поле $xi$ имеет тип $(0, 1)$, т.~е.
  является ковекторным, то
  $
    (phi^* xi)(P) = (dd phi|_P)^* xi(phi(P)).
  $
  Здесь $dd phi|_P: T_P U -> T_(phi(P)) V$~— дифференциал отображения $phi$ в
  точке $P in U$, а $(dd phi|_P)^*: T_(phi(P))^* V -> T_P^* U$~— сопряженное
  отображение кокасательных пространств.] <pr:pullback-covector>

#problem[Показать, что операция $T |-> phi^* T$ сохраняет алгебраические
  операции с тензорными полями: сумму, умножение на функцию, тензорное
  произведение, свертку.] <pr:pullback-algebraic>

#problem[Пусть $bf(X)$ и $bf(Y)$~— векторные поля в области $V$, а
  $phi: U -> V$~— диффеоморфизм. Доказать, что
  $[phi^* bf(X), phi^* bf(Y)] = phi^* [bf(X), bf(Y)]$.] <pr:pullback-bracket>

#problem[Доказать, что производная Ли~— линейная
  операция.] <pr:lie-derivative-linear>

#problem[Доказать, что если $T$ и $S$~— тензорные поля, а $bf(X)$~— векторное
  поле, то
  $
    L_(bf(X)) lr((T times.o S)) = L_(bf(X)) T times.o S + T times.o L_(bf(X)) S.
  $
] <pr:lie-derivative-leibniz>

#problem[Доказать, что производная Ли перестановочна со
  сверткой.] <pr:lie-derivative-contraction>

#problem[Доказать, что если $bf(X)$~— векторное поле, а $f$~— гладкая функция,
  то $L_(bf(X)) f = bf(X) f$.] <pr:lie-derivative-function>

#source(186)#problem[а)~Пусть $(x^1, dots, x^n)$~— локальные координаты в
  области $U$, а $bf(X)$~— векторное поле с компонентами $(X^1, dots, X^n)$ в
  координатах $(x)$. Доказать, что
  $
    (L_(bf(X)) dd x)^i = (partial X^i)/(partial x^k) dd x^k.
  $

  б)~Доказать, что для ковектора $xi = xi_i dd x^i$ имеет место формула
  $
    L_(bf(X)) xi = (X^k (partial xi_i)/(partial x^k) + xi_k (partial X^k)/(
      partial x^i
      )) dd x^i.
  $
] <pr:lie-derivative-components>

#problem[Доказать, что если $bf(X)$ и $bf(Y)$~— векторные поля, то
  $L_(bf(X)) bf(Y) = [bf(X), bf(Y)]$.] <pr:lie-derivative-vector-field>

#problem[Получить формулу для производной Ли тензорного поля типа
  $(p, q)$.] <pr:lie-derivative-tensor-formula>

#problem[Доказать, что для дифференциальной формы $omega$ и векторного поля
  $bf(X)$ имеет место равенство
  $dd L_(bf(X)) omega = L_(bf(X)) dd omega$.] <pr:lie-derivative-commutes-d>

#problem[Доказать, что
  $
    L_(bf(X)) omega = i_(bf(X)) dd omega + dd i_(bf(X)) omega,
  $
  где $omega$~— дифференциальная форма, а $bf(X)$~— векторное
  поле.] <pr:cartan-formula>

#problem[Для векторных полей $bf(X)$ и $bf(Y)$ доказать формулу:
  #letter-columns[$[L_(bf(X)), i_(bf(Y))] = i_([bf(X), bf(Y)])$;][$[L_(bf(X)),
      L_(bf(Y))] = L_([bf(X), bf(Y)])$.]
] <pr:lie-derivative-commutators>
