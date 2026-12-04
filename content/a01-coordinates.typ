#import "main-defs.typ": *
#import "statements.typ": *
#import "diagrams/a01-coordinates.typ": *
#answers-section(<sec:coordinates>)
#source(241)

#answer[@pr:polar-generalized][а)~$x_1 = a_1 u_1 cos u_2$,
  $x_2 = a_2 u_1 sin u_2$; б)~см. рис.~@fig:polar-grid; в)~$a_1 a_2 u_1$,
  $1/(a_1 a_2 u_1)$, взаимная однозначность нарушается в начале координат
  $x_1 = x_2 = 0$.] <ans:polar-generalized>

#fig(polar-grid(), caption: [Полярная система координат, $a_1 = a_2 = 1$,
  $x_1 = x$, $x_2 = y$, $u_1 = r$,
  $u_2 = phi$]) <fig:polar-grid>

#answer[@pr:elliptic-plane][а)~$x_1 = cos u_2 ch u_1$, $x_2 = sin u_2 sh u_1$;
  б)~см. рис.~@fig:elliptic-grid; в)~$sh^2 u_1 + sin^2 u_2$,
  $1/(sh^2 u_1 + sin^2 u_2)$.] <ans:elliptic-plane>

#answer[@pr:parabolic-plane][а)~$x_1 = u_1^2 - u_2^2$, $x_2 = 2 u_1 u_2$; б)~см.
  рис.~@fig:parabolic-grid; в)~$4(u_1^2 + u_2^2)$,
  $1/(4(u_1^2 + u_2^2))$.] <ans:parabolic-plane>

#answer[@pr:bipolar][а)~$x_1 = (sh u_1)/(cos u_2 + ch u_1)$,
  $x_2 = (sin u_2)/(cos u_2 + ch u_1)$; б)~см. рис.~@fig:bipolar-grid;
  в)~$1/(cos u_2 + ch u_1)^2$, $(cos u_2 + ch u_1)^2$.] <ans:bipolar>

#fig(elliptic-grid(), caption: [Эллиптическая система
  координат]) <fig:elliptic-grid>

#fig(parabolic-grid(), caption: [Параболическая система
  координат]) <fig:parabolic-grid>

#fig(bipolar-grid(), caption: [Биполярная система координат]) <fig:bipolar-grid>

#source(243)#answer[@pr:cube-coordinates][а)~$x_1 = u_1^3 - 3 u_1 u_2^2$,
  $x_2 = 3 u_1^2 u_2 - u_2^3$; в)~$9(u_1^2 + u_2^2)^2$,
  $1/(9(u_1^2 + u_2^2)^2)$.] <ans:cube-coordinates>

#answer[@pr:cylindrical-generalized][б)~$a_1 a_2 u_1$, $1/(a_1 a_2 u_1)$,
  взаимная однозначность нарушается при $x_1 = x_2 = 0$; в)~нет, если
  $a_1 != a_2$, и да, если $a_1 = a_2$.] <ans:cylindrical-generalized>

#answer[@pr:spherical-generalized][б)~$a_1 a_2 a_3 u_1^2 sin u_2$,
  $1/(a_1 a_2 a_3 u_1^2 sin u_2)$, взаимная однозначность нарушается при
  $x_1 = x_2 = 0$; в)~нет, если не все $a_i$ равны, и да, если
  $a_1 = a_2 = a_3$.] <ans:spherical-generalized>

#answer[@pr:ellipsoidal][б)~$((u_1 - u_2)(u_3 - u_1)(u_2 - u_3))/(8 sqrt(
    -product_(i, j=1)^3 (a_i - u_j)
  ))$, $(8 sqrt(-product_(i, j=1)^3 (a_i - u_j)))/(
  (u_1 - u_2)(u_3 - u_1)(u_2 - u_3)
  )$; в)~да.] <ans:ellipsoidal>

#answer[@pr:parabolic-space][б)~$u_1^3 u_2 + u_2^3 u_1$,
  $1/(u_1^3 u_2 + u_2^3 u_1)$, взаимная однозначность нарушается при
  $x_1 = x_2 = 0$; в)~да.] <ans:parabolic-space>

#answer[@pr:prolate-spheroidal][б)~$sh u_1 sin u_2 (sh^2 u_1 + sin^2 u_2)$,
  $1/(sh u_1 sin u_2 (sh^2 u_1 + sin^2 u_2))$; в)~да.] <ans:prolate-spheroidal>

#answer[@pr:oblate-spheroidal][б)~$ch u_1 sin u_2 (ch^2 u_1 - sin^2 u_2)$,
  $1/(ch u_1 sin u_2 (ch^2 u_1 - sin^2 u_2))$; в)~да.] <ans:oblate-spheroidal>

#answer[@pr:toroidal][б)~$(sh u_1)/(ch u_1 - cos u_2)^3$,
  $(ch u_1 - cos u_2)^3/(sh u_1)$; в)~да.] <ans:toroidal>

#answer[@pr:angular-derivative][$sqrt(v - u^2) (partial z)/(partial u)$. Область
  определения: $y > 0$; область значений: $v > u^2$.] <ans:angular-derivative>

#source(244)#answer[@pr:polar-expressions][а)~$(partial u)/(partial phi)$;
  б)~$r cos 2 phi (partial u)/(partial r)
  - sin 2 phi (partial u)/(partial phi)$;
  в)~$((partial u)/(partial r))^2 + 1/r^2 ((partial u)/(partial phi))^2$;
  г)~$(partial^2 u)/(partial r^2) + 1/r^2 (partial^2 u)/(partial phi^2)
  + 1/r (partial u)/(partial r)$.] <ans:polar-expressions>

#answer[@pr:wave-operator][$-4 a^2 (partial^2 z)/(partial u partial v)$,
  $a != 0$.] <ans:wave-operator>

#answer[@pr:helmholtz-parabolic][$(partial^2 z)/(partial u^2)
  + (partial^2 z)/(partial v^2) + (u^2 + v^2) k^2 z
  = 0$.] <ans:helmholtz-parabolic>

#answer[@pr:spherical-expressions][а)~$((partial V)/(partial r))^2
  + 1/r^2 ((partial V)/(partial theta))^2
  + 1/(r^2 sin^2 theta) ((partial V)/(partial phi))^2$;

  б)~$(partial^2 V)/(partial r^2) + 1/r^2 (partial^2 V)/(partial theta^2)
  + 1/(r^2 sin^2 theta) (partial^2 V)/(partial phi^2)
  + (ctg theta)/r^2 (partial V)/(partial theta)
  + 2/r (partial V)/(partial r)$.] <ans:spherical-expressions>

#answer[@pr:conformal-laplacian][
  $
    (partial^2 V)/(partial u^2) & = (partial^2 V)/(partial x^2)
    ((partial f)/(partial u))^2 + (partial^2 V)/(partial y^2)
    ((partial f)/(partial v))^2 - 2 (partial^2 V)/(partial x partial y)
    (partial f)/(partial u) (partial f)/(partial v)
    + (partial V)/(partial x) (partial^2 f)/(partial u^2)
    - (partial V)/(partial y) (partial^2 f)/(partial v partial u), \
    (partial^2 V)/(partial v^2) & = (partial^2 V)/(partial x^2)
    ((partial f)/(partial v))^2 + (partial^2 V)/(partial y^2)
    ((partial f)/(partial u))^2 + 2 (partial^2 V)/(partial x partial y)
    (partial f)/(partial u) (partial f)/(partial v)
    + (partial V)/(partial x) (partial^2 f)/(partial v^2)
    + (partial V)/(partial y) (partial^2 f)/(partial u partial v),
  $
  $
    (partial^2 f)/(partial u^2) + (partial^2 f)/(partial v^2) = 0.
  $
] <ans:conformal-laplacian>

#answer[@pr:laplacian-cylindrical][$(partial^2 V)/(partial r^2)
  + 1/r^2 (partial^2 V)/(partial phi^2) + (partial^2 V)/(partial z^2)
  + 1/r (partial V)/(partial r)$.] <ans:laplacian-cylindrical>

#answer[@pr:cauchy-riemann-polar][#run-in[Указание] Воспользоваться формулами
  $
    (partial u)/(partial x)
    & = (partial u)/(partial rho) cos phi
    - (sin phi)/rho (partial u)/(partial phi), quad &
    (partial u)/(partial y)
    & = (partial u)/(partial rho) sin phi
    + (cos phi)/rho (partial u)/(partial phi), \
    (partial v)/(partial x)
    & = (partial v)/(partial rho) cos phi
    - (sin phi)/rho (partial v)/(partial phi), quad &
    (partial v)/(partial y)
    & = (partial v)/(partial rho) sin phi
    + (cos phi)/rho (partial v)/(partial phi).
  $
] <ans:cauchy-riemann-polar>

#answer[@pr:laplacian-square][$1/(4(u^2 + v^2)) ((partial^2 V)/(partial u^2)
    + (partial^2 V)/(partial v^2))$.] <ans:laplacian-square>

#answer[@pr:laplacian-cosh][$1/(a^2 (sh^2 u + sin^2 v))
  ((partial^2 V)/(partial u^2)
    + (partial^2 V)/(partial v^2))$.] <ans:laplacian-cosh>

#answer[@pr:laplacian-exp][$e^(-2 u) ((partial^2 V)/(partial u^2)
    + (partial^2 V)/(partial v^2))$.] <ans:laplacian-exp>
