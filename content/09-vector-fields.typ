#import "main-defs.typ": *
#import "statements.typ": *
#source(66)
#section[Векторные поля] <sec:vector-fields>

#problem[Доказать эквивалентность трех определений касательного вектора в точке
  $P$ к многообразию:
  #enum(numbering: letter-item)[
    тензор валентности (1,~0);
  ][
    дифференцирование гладких функций в точке $P$;
  ][
    класс соприкасающихся в точке $P$ кривых.
  ]
] <pr:tangent-vector-definitions>

#problem[Найти производную функции $f$ в точке $P$ по направлению вектора
  $bi(xi)$:
  #enum(numbering: letter-item)[
    $f = sqrt(x^2 + y^2 + z^2)$; $P = (1, 1, 1)$, $bi(xi) = (2, 1, 0)$;
  ][
    $f = x^2 y + x z^2 - 2$; $P = (1, 1, -1)$, $bi(xi) = (1, -2, 4)$;
  ][
    $f = x e^y + y e^x - z^2$; $P = (3, 0, 2)$, $bi(xi) = (1, 1, 1)$;
  ][
    $f = x/y - y/x$; $P = (1, 1)$, $bi(xi) = (3, 4)$.
  ]
] <pr:directional-derivative-examples>

#problem[Найти производную функции $f = 1 \/ r$, $r = sqrt(x^2 + y^2 + z^2)$, по
  направлению ее градиента.] <pr:inverse-radius-gradient>

#problem[Найти производную функции $f = y z e^x$ по направлению ее
  градиента.] <pr:exponential-gradient>

#problem[Пусть $nabla$~— векторный дифференциальный оператор в $RR^3$,
  компоненты которого равны
  $nabla = (partial/(partial x), partial/(partial y), partial/(partial z))$.
  Показать, что:

  а)~$grad F = nabla F$; б)~$div bf(X) = ⟨ nabla, bf(X) ⟩$;
  в)~$rot bf(X) = nabla times bf(X)$.] <pr:nabla-operator>

#problem[Доказать формулу
  $
    div(u bf(X)) = u dot.c div bf(X) + ⟨ bf(X), grad u ⟩,
  $
  где $bf(X)$~— векторное поле, а $u$~— функция в
  $RR^3$.] <pr:divergence-product>

#problem[Доказать формулу
  $
    rot(u bf(X)) = u dot.c rot bf(X) - bf(X) times grad u.
  $] <pr:curl-product>

#problem[Доказать, что вектор $bf(X) = u grad v$ ортогонален к
  $rot bf(X)$.] <pr:gradient-field-curl>

#problem[Показать, что:
  #enum(numbering: letter-item)[
    $div(rot bf(X)) = 0$;
  ][
    $rot rot bf(X) = grad div bf(X) - Delta bf(X)$, где
    $Delta = (partial^2)/(partial x^2) + (partial^2)/(partial y^2)
    + (partial^2)/(partial z^2)$.
  ]
] <pr:div-curl-identities>

#problem[Пусть $bf(X) = (x, y, z)$. Показать, что:

  а)~$div bf(X) = 3$; б)~$rot bf(X) = 0$; в)~$div((bf(X))/abs(bf(X))^3) = 0$;

  г)~$rot((bf(X))/abs(bf(X))^3) = 0$;
  д)~$grad 1/abs(bf(X)) = -(bf(X))/abs(bf(X))^3$. \
  Найти такую функцию $phi$, что $bf(X) = grad phi$.] <pr:radial-field>

#problem[Показать, что коммутатор векторных полей, рассматриваемых как операторы
  дифференцирования гладких функций, является векторным
  полем.] <pr:commutator-vector-field>

#source(67)#problem[Рассмотрим в $RR^n$ векторное поле $bf(V)_A$, которое в
  точке $x in RR^n$ принимает значение $A x$, где $A$~— некоторая квадратная
  матрица порядка $n$. Такое векторное поле называется линейным. Доказать, что
  $[bf(V)_A, bf(V)_B] = -bf(V)_([A, B])$. Здесь $[A, B] = A B - B A$~—
  коммутатор матриц.] <pr:linear-field-commutator>

#problem[Пусть $M$~— многообразие и $N$~— его подмногообразие. Доказать, что для
  любых векторных полей $bf(X)$ и $bf(Y)$ на $M$, касающихся $N$, выполняется
  равенство $[bf(X), bf(Y)]|_N = [bf(X)|_N, bf(Y)|_N]$. Здесь $bf(X)|_N$
  означает векторное поле $bf(X)$, ограниченное на подмногообразие
  $N$.] <pr:commutator-restriction>

#problem[Вычислить коммутатор двух векторных полей на $S^3$
  ($x^2 + y^2 + z^2 + w^2 = 1$), одно из которых в точке $(x, y, z, w) in S^3$
  равно $(y, -x, w, -z)$, а другое~— $(z, w, -x, -y)$.] <pr:sphere-commutator>

#problem[Пусть $phi_t$~— однопараметрическая группа диффеоморфизмов,
  соответствующая векторному полю $bi(xi)$. Показать, что
  $
    [bi(xi), bi(eta)]
    = lr(dd/(dd t) (phi_t^* lr((bi(eta))) - bi(eta)) |)_(t = 0).
  $] <pr:commutator-flow-derivative>

#problem[Пусть $bi(xi)$, $bi(eta)$~— векторные поля, $f$, $g$~— гладкие функции.
  Доказать формулу
  $
    [f bi(xi), g bi(eta)] = f g [bi(xi), bi(eta)] - g bi(eta) (f) bi(xi)
    + f bi(xi) (g) bi(eta).
  $] <pr:commutator-functions>

#problem[Пусть $bi(xi)$, $bi(eta)$~— векторные поля, $phi_t$, $psi_t$~—
  соответствующие им однопараметрические группы преобразований. Показать, что
  если $[bi(xi), bi(eta)] = 0$, то преобразования $phi_t$ коммутируют с
  преобразованиями $psi_t$.] <pr:commuting-flows>

#problem[Построить интегральные траектории следующих векторных полей на
  плоскости:
  #letter-columns[
    $bi(xi) = x partial/(partial x) + y partial/(partial y)$;
  ][
    $bi(xi) = y partial/(partial x) - x partial/(partial y)$;
  ][
    $bi(xi) = x partial/(partial x) - y partial/(partial y)$;
  ][
    $bi(xi) = (x + y) partial/(partial x) + y partial/(partial y)$;
  ][
    $bi(xi) = (x - y) partial/(partial x) + x partial/(partial y)$;
  ][
    $bi(xi) = x^2 partial/(partial x) + y^2 partial/(partial y)$.
  ]
] <pr:integral-trajectories>

#problem[Пусть $bi(xi)$~— постоянное векторное поле в угловых координатах
  двумерного тора $T^2$. Выяснить, при каких условиях на координаты поля
  $bi(xi)$ интегральные траектории будут замкнутыми
  кривыми.] <pr:torus-closed-trajectories>

#problem[Обобщить предыдущую задачу на случай тора $T^n$. А именно, пусть
  $bi(xi) = (xi^1, dots, xi^n)$~— постоянное векторное поле в угловых
  координатах на торе $T^n$. Доказать, что замыкание любой траектории
  гомеоморфно тору $T^k$, где $k$~— число линейно независимых чисел
  $xi^1, dots, xi^n$ над полем рациональных
  чисел.] <pr:torus-trajectory-closure>

#source(68)#problem[Пусть векторное поле $bf(Y)$ фиксировано. Можно ли задать
  такое тензорное поле $A$ типа (1,~1) (тензорное поле операторов), чтобы
  выполнялось равенство $A(bf(X)) = [bf(Y), bf(X)]$ для всех векторных полей
  $bf(X)$?] <pr:commutator-operator-field>
