#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:coordinates-more>)
#source(314)

#answer[@pr:bipolar-cylindrical][б)~$(-a^2)/(ch u_1 - cos u_2)^2$,
  $(-(ch u_1 - cos u_2)^2)/a^2$; в)~да.] <ans:bipolar-cylindrical>

#answer[@pr:bispherical][б)~$(c^3 sin u_1)/(ch u_2 - cos u_1)^3$,
  $(ch u_2 - cos u_1)^3/(c^3 sin u_1)$; в)~да.] <ans:bispherical>

#answer[@pr:prolate-spheroidal-jacobian][б)~$c^3 (u_2^2 - u_1^2)$,
  $1/(c^3 (u_2^2 - u_1^2))$; в)~да.] <ans:prolate-spheroidal-jacobian>

#answer[@pr:oblate-spheroidal-jacobian][б)~$c^3 u_1 u_2 (u_1^2 - u_2^2)/sqrt(
    (1 - u_2^2)(u_1^2 - 1)
  )$, $sqrt((1 - u_2^2)(u_1^2 - 1))/(c^3 u_1 u_2 (u_1^2 - u_2^2))$;
  в)~да.] <ans:oblate-spheroidal-jacobian>

#answer[@pr:polar-operator-transform][$(partial^2 V)/(partial phi^2)
  + V$.] <ans:polar-operator-transform>

#answer[@pr:uv-equation-transform][$(partial^2 V)/(partial u^2)
  + 2 u v^2 (partial V)/(partial u) + 2 v(1 - v^2) (partial V)/(partial v)
  + u^2 v^2 V = 0$, область определения $y != 0$, область значения
  $v != 0$.] <ans:uv-equation-transform>

#answer[@pr:laplacian-log-log][$(1/4 ln^2 (u^2 + v^2) + arctg^2 v/u)
  (u^2 + v^2) ((partial^2 V)/(partial u^2)
    + (partial^2 V)/(partial v^2))$.] <ans:laplacian-log-log>

#answer[@pr:laplacian-log-log-ratio][
  #multline[$
    (1/4 ln^2 ((u - u_1)^2 + (v - v_1)^2)/((u - u_2)^2 + (v - v_2)^2) + \
      + arctg^2 ((u - u_2)(v - v_1) - (u - u_1)(v - v_2))/(
      (u - u_1)(u - u_2) + (v - v_1)(v - v_2)
      )) times \
    times (((u - u_2)^2 + (v - v_2)^2)((u - u_1)^2 + (v - v_1)^2))/(
    (u_2 - u_1)^2 + (v_2 - v_1)^2
    ) ((partial^2 V)/(partial u^2) + (partial^2 V)/(partial v^2)).
  $]
] <ans:laplacian-log-log-ratio>

#answer[@pr:laplacian-cubic][$1/(9(u^2 + v^2)((u - 2)^2 + v^2))
  ((partial^2 V)/(partial u^2)
    + (partial^2 V)/(partial v^2))$.] <ans:laplacian-cubic>
