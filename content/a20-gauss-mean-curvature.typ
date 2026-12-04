#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:gauss-mean-curvature>)
#source(343)

#answer[@pr:hyperboloids-second-form][а)~Имеем:
  $
    & bf(r)_u = (a sh u cos v, a sh u sin v, c ch u), \
    & bf(r)_v = (-a ch u sin v, a ch u cos v, 0), \
    & bf(r)_u times bf(r)_v
      = (-a c ch^2 u cos v, -a c ch^2 u sin v, a^2 ch u sh u), \
    & abs(bf(r)_u times bf(r)_v) = a ch u sqrt(c^2 ch^2 u + a^2 sh^2 u), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v) = nil \
    & quad quad quad quad nil = 1/sqrt(c^2 ch^2 u + a^2 sh^2 u)
      (-c ch u cos v, -c ch u sin v, a sh u), \
    & bf(r)_(u u) = (a ch u cos v, a ch u sin v, c sh u), \
    & bf(r)_(u v) = (-a sh u sin v, a sh u cos v, 0), \
    & bf(r)_(v v) = (-a ch u cos v, -a ch u sin v, 0),
  $
  $
    & L = ⟨bf(r)_(u u), bf(n)⟩ = 1/sqrt(c^2 ch^2 u + a^2 sh^2 u)
      a c\(- ch^2 u cos^2 v - nil \
    & quad quad quad quad nil - ch^2 u sin^2 v + sh^2 u\)
      = - (a c)/sqrt(c^2 ch^2 u + a^2 sh^2 u), \
    & M = ⟨bf(r)_(u v), bf(n)⟩ = 1/sqrt(c^2 ch^2 u + a^2 sh^2 u)
      \((-c ch u cos v)(-a sh u sin v) + nil \
    & quad quad quad quad nil + (-c ch u sin v)(a sh u cos v)\) = 0, \
    & N = ⟨bf(r)_(v v), bf(n)⟩ = 1/sqrt(c^2 ch^2 u + a^2 sh^2 u)
      \((-c ch u cos v)(-a ch u cos v) + nil \
    & quad quad nil + (-c ch u sin v)(-a ch u sin v)\)
      = (a c ch^2 u)/sqrt(c^2 ch^2 u + a^2 sh^2 u).
  $
  Ответ: $(a c)/sqrt(c^2 ch^2 u + a^2 sh^2 u) (-dd u^2 + ch^2 u dd v^2)$.

  б)~Имеем:
  $
    & bf(r)_u = (a ch u cos v, a ch u sin v, c sh u), \
    & bf(r)_v = (-a sh u sin v, a sh u cos v, 0), \
    & bf(r)_u times bf(r)_v
      = (-a c sh^2 u cos v, -a c sh^2 u sin v, a^2 ch u sh u), \
    & abs(bf(r)_u times bf(r)_v) = a sh u sqrt(a^2 ch^2 u + c^2 sh^2 u), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v) = nil \
    & quad quad quad quad nil = 1/sqrt(a^2 ch^2 u + c^2 sh^2 u)
      (-c sh u cos v, -c sh u sin v, a ch u), \
    & bf(r)_(u u) = (a sh u cos v, a sh u sin v, c ch u), \
    & #source(344)bf(r)_(u v) = (-a ch u sin v, a ch u cos v, 0), \
    & bf(r)_(v v) = (-a sh u cos v, -a sh u sin v, 0),
  $
  $
    & L = ⟨bf(r)_(u u), bf(n)⟩ = 1/sqrt(a^2 ch^2 u + c^2 sh^2 u)
      a c\(- sh^2 u cos^2 v - nil \
    & quad quad quad quad nil - sh^2 u sin^2 v + ch^2 u\)
      = (a c)/sqrt(a^2 ch^2 u + c^2 sh^2 u), \
    & M = ⟨bf(r)_(u v), bf(n)⟩ = 1/sqrt(a^2 ch^2 u + c^2 sh^2 u)
      \((-c sh u cos v)(-a ch u sin v) + nil \
    & quad quad quad quad nil + (-c sh u sin v)(a ch u cos v)\) = 0, \
    & N = ⟨bf(r)_(v v), bf(n)⟩ = 1/sqrt(a^2 ch^2 u + c^2 sh^2 u)
      \((-c sh u cos v)(-a sh u cos v) + nil \
    & quad quad nil + (-c sh u sin v)(-a sh u sin v)\)
      = (a c sh^2 u)/sqrt(a^2 ch^2 u + c^2 sh^2 u).
  $
  Ответ: $(a c)/sqrt(a^2 ch^2 u + c^2 sh^2 u) (dd u^2 + sh^2 u dd v^2)$.]
<ans:hyperboloids-second-form>

#answer[@pr:paraboloid-second-form][Пусть для определенности $u > 0$. Имеем:
  $
    & bf(r)_u = (cos v, sin v, 2 u), quad bf(r)_v = (-u sin v, u cos v, 0), \
    & bf(r)_u times bf(r)_v = (-2 u^2 cos v, -2 u^2 sin v, u), quad
      abs(bf(r)_u times bf(r)_v) = u sqrt(1 + 4 u^2), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = 1/sqrt(1 + 4 u^2) (-2 u cos v, -2 u sin v, 1), \
    & bf(r)_(u u) = (0, 0, 2), quad bf(r)_(u v) = (- sin v, cos v, 0), quad
      bf(r)_(v v) = (-u cos v, -u sin v, 0),
  $
  $
    & L = ⟨bf(r)_(u u), bf(n)⟩ = 2/sqrt(1 + 4 u^2), \
    & M = ⟨bf(r)_(u v), bf(n)⟩ = 1/sqrt(1 + 4 u^2)
      ((-2 u cos v)(- sin v) + (-2 u sin v) cos v) = 0, \
    & N = ⟨bf(r)_(v v), bf(n)⟩ = 1/sqrt(1 + 4 u^2)
      \((-2 u cos v)(-u cos v) + nil \
    & quad quad quad quad nil + (-2 u sin v)(-u sin v)\)
      = (2 u^2)/sqrt(1 + 4 u^2).
  $
  Ответ: $2/sqrt(1 + 4 u^2) (dd u^2 + u^2 dd v^2)$.]
<ans:paraboloid-second-form>

#answer[@pr:cylinder-second-form][Имеем:
  $
    & bf(r)_u = (0, 0, 1), quad bf(r)_v = (-R sin v, R cos v, 0), \
    & bf(r)_u times bf(r)_v = (-R cos v, -R sin v, 0), quad
      abs(bf(r)_u times bf(r)_v) = R, \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = (- cos v, - sin v, 0), \
    & #source(345)bf(r)_(u u) = (0, 0, 0), quad bf(r)_(u v) = (0, 0, 0), quad
      bf(r)_(v v) = (-R cos v, -R sin v, 0), \
    & L = ⟨bf(r)_(u u), bf(n)⟩ = 0, quad M = ⟨bf(r)_(u v), bf(n)⟩ = 0, \
    & N = ⟨bf(r)_(v v), bf(n)⟩
      = ((- cos v)(-R cos v) + (- sin v)(-R sin v)) = R.
  $
  Ответ: $R dd v^2$.] <ans:cylinder-second-form>

#answer[@pr:cone-second-form][Пусть для определенности $u > 0$. Имеем:
  $
    & bf(r)_u = (cos v, sin v, k), quad bf(r)_v = (-u sin v, u cos v, 0), \
    & bf(r)_u times bf(r)_v = (-k u cos v, -k u sin v, u), quad
      abs(bf(r)_u times bf(r)_v) = u sqrt(1 + k^2), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = 1/sqrt(1 + k^2) (-k cos v, -k sin v, 1), \
    & bf(r)_(u u) = (0, 0, 0), quad bf(r)_(u v) = (- sin v, cos v, 0), \
    & bf(r)_(v v) = (-u cos v, -u sin v, 0),
  $
  $
    & L = ⟨bf(r)_(u u), bf(n)⟩ = 0, \
    & M = ⟨bf(r)_(u v), bf(n)⟩ = 1/sqrt(1 + k^2)
      ((-k cos v)(- sin v) + (-k sin v) cos v) = 0, \
    & N = ⟨bf(r)_(v v), bf(n)⟩ = 1/sqrt(1 + k^2)
      \((-k cos v)(-u cos v) + nil \
    & quad quad quad quad nil + (-k sin v)(-u sin v)\) = (k u)/sqrt(1 + k^2).
  $
  Ответ: $(k u dd v^2)/sqrt(1 + k^2)$.] <ans:cone-second-form>

#answer[@pr:right-conoid-curvatures][Имеем:
  $
    & bf(r) = (u cos v, u sin v, f(v)), quad bf(r)_u = (cos v, sin v, 0), \
    & bf(r)_v = (-u sin v, u cos v, f'), \
    & E = ⟨bf(r)_u, bf(r)_u⟩ = 1, quad F = ⟨bf(r)_u, bf(r)_v⟩ = 0, quad
      G = ⟨bf(r)_v, bf(r)_v⟩ = u^2 + (f')^2, \
    & bf(r)_u times bf(r)_v = (f' sin v, -f' cos v, u), quad
      abs(bf(r)_u times bf(r)_v) = sqrt(u^2 + (f')^2), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = 1/sqrt(u^2 + (f')^2) (f' sin v, -f' cos v, u), quad
      bf(r)_(u u) = (0, 0, 0), \
    & bf(r)_(u v) = (- sin v, cos v, 0), quad
      bf(r)_(v v) = (-u cos v, -u sin v, f''), \
    & L = ⟨bf(r)_(u u), bf(n)⟩ = 0, quad
      M = ⟨bf(r)_(u v), bf(n)⟩ = (-f')/sqrt(u^2 + (f')^2), \
    & N = ⟨bf(r)_(v v), bf(n)⟩ = (u f'')/sqrt(u^2 + (f')^2), quad
      K = (L N - M^2)/(E G - F^2) = - (f')^2/(u^2 + (f')^2)^2.
  $
  Таким образом, $K = lambda_1 lambda_2 < 0$ и, следовательно, главные кривизны
  $lambda_1$ и $lambda_2$ имеют разные знаки.]
<ans:right-conoid-curvatures>

#answer[@pr:binormal-surface-curvatures][Пусть $bf(v)$, $bf(n)$, $bf(b)$~— репер
  Френе данной кривой. Тогда поверхность задается уравнением
  $bf(r)(s, u) = bi(rho)(s) + u bf(b)(s)$, где $s$~— натуральный параметр кривой
  $bi(rho)$. Тогда $bf(r)_s = bf(v) - u kappa.alt bf(n)$, $bf(r)_u = bf(b)$,
  $E = ⟨bf(r)_s, bf(r)_s⟩ = 1 + u^2 kappa.alt^2$, #source(
    346,
  )$F = ⟨bf(r)_s, bf(r)_u⟩ = 0$, $G = ⟨bf(r)_u, bf(r)_u⟩ = 1$,
  $bf(r)_s times bf(r)_u = -bf(n) - u kappa.alt bf(v)$,
  $abs(bf(r)_s times bf(r)_u) = sqrt(1 + u^2 kappa.alt^2)$,
  $
    & bf(m) = (bf(r)_s times bf(r)_u)/abs(bf(r)_s times bf(r)_u)
      = - 1/sqrt(1 + u^2 kappa.alt^2) (u kappa.alt bf(v) + bf(n)), \
    & bf(r)_(s s) = k bf(n) - u dot(kappa.alt) bf(n)
      - u kappa.alt(-k bf(v) + kappa.alt bf(b))
      = u k kappa.alt bf(v) + (k - u dot(kappa.alt)) bf(n)
      - u kappa.alt^2 bf(b), \
    & bf(r)_(s u) = -kappa.alt bf(n), quad bf(r)_(u u) = 0, quad
      L = ⟨bf(r)_(s s), bf(m)⟩
      = - (k u^2 kappa.alt^2 + k - u dot(kappa.alt))
      /sqrt(1 + u^2 kappa.alt^2), \
    & M = ⟨bf(r)_(s u), bf(m)⟩ = kappa.alt/sqrt(1 + u^2 kappa.alt^2), quad
      N = ⟨bf(r)_(u u), bf(m)⟩ = 0, \
    & K = (L N - M^2)/(E G - F^2)
      = - kappa.alt^2/(1 + u^2 kappa.alt^2)^2, \
    & H = (E N + G L - 2 M F)/(E G - F^2)
      = - (k + k u^2 kappa.alt^2 - u dot(kappa.alt))
      /(1 + u^2 kappa.alt^2)^(3\/2).
  $
  Ответ: $K = - kappa.alt^2/(1 + u^2 kappa.alt^2)^2$,
  $H = - (k + k u^2 kappa.alt^2 - u dot(kappa.alt))
  /(1 + u^2 kappa.alt^2)^(3\/2)$.] <ans:binormal-surface-curvatures>

#answer[@pr:principal-normal-surface-curvatures][Пусть $bf(v)$, $bf(n)$,
  $bf(b)$~— репер Френе данной кривой. Тогда поверхность задается уравнением
  $bf(r)(s, u) = bi(rho)(s) + u bf(n)(s)$, где $s$~— натуральный параметр кривой
  $bi(rho)$. Тогда $bf(r)_s = bf(v) - k u bf(v) + u kappa.alt bf(b)
  = (1 - k u) bf(v) + u kappa.alt bf(b)$, $bf(r)_u = bf(n)$,
  $E = ⟨bf(r)_s, bf(r)_s⟩ = (1 - k u)^2 + u^2 kappa.alt^2$,
  $F = ⟨bf(r)_s, bf(r)_u⟩ = 0$, $G = ⟨bf(r)_u, bf(r)_u⟩ = 1$,
  $
    & bf(r)_s times bf(r)_u = -u kappa.alt bf(v) + (1 - k u) bf(b), quad
      abs(bf(r)_s times bf(r)_u) = sqrt((1 - k u)^2 + u^2 kappa.alt^2), \
    & bf(m) = (bf(r)_s times bf(r)_u)/abs(bf(r)_s times bf(r)_u)
      = 1/sqrt((1 - k u)^2 + u^2 kappa.alt^2)
      (-u kappa.alt bf(v) + (1 - k u) bf(b)),
  $
  $
    & bf(r)_(s s) = -u dot(k) bf(v) + k(1 - k u) bf(n)
      + u dot(kappa.alt) bf(b) - u kappa.alt^2 bf(n) = nil \
    & quad quad quad quad nil = -dot(k) u bf(v)
      + (k - k^2 u - kappa.alt^2 u) bf(n) + dot(kappa.alt) u bf(b), \
    & bf(r)_(s u) = -k bf(v) + kappa.alt bf(b), quad bf(r)_(u u) = 0, quad
      L = ⟨bf(r)_(s s), bf(m)⟩
      = ((dot(k) kappa.alt - k dot(kappa.alt)) u^2 + dot(kappa.alt) u)
      /sqrt((1 - k u)^2 + u^2 kappa.alt^2), \
    & M = ⟨bf(r)_(s u), bf(m)⟩
      = kappa.alt/sqrt((1 - k u)^2 + u^2 kappa.alt^2), quad
      N = ⟨bf(r)_(u u), bf(m)⟩ = 0, \
    & K = (L N - M^2)/(E G - F^2)
      = - kappa.alt^2/((1 - k u)^2 + u^2 kappa.alt^2)^2, \
    & H = (E N + G L - 2 M F)/(E G - F^2)
      = ((dot(k) kappa.alt - k dot(kappa.alt)) u^2 + dot(kappa.alt) u)
      /((1 - k u)^2 + u^2 kappa.alt^2)^(3\/2).
  $
  Ответ: $K = - kappa.alt^2/((1 - k u)^2 + u^2 kappa.alt^2)^2$,
  $H = ((dot(k) kappa.alt - k dot(kappa.alt)) u^2 + dot(kappa.alt) u)
  /((1 - k u)^2 + u^2 kappa.alt^2)^(3\/2)$.]
<ans:principal-normal-surface-curvatures>

#answer[@pr:paraboloid-curvature-lines][Имеем:
  $bf(r) = (a/2 (u - v), b/2 (u + v), (u v)/2)$, $bf(r)_u = (a/2, b/2, v/2)$,
  $
    & #source(347)bf(r)_v = (-a/2, b/2, u/2), quad
      E = ⟨bf(r)_u, bf(r)_u⟩ = 1/4 (a^2 + b^2 + v^2), \
    & F = ⟨bf(r)_u, bf(r)_v⟩ = 1/4 (b^2 - a^2 + u v), quad
      G = ⟨bf(r)_v, bf(r)_v⟩ = 1/4 (a^2 + b^2 + u^2), \
    & bf(r)_u times bf(r)_v = 1/4 (b(u - v), -a(u + v), 2 a b), \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = ((b(u - v), -a(u + v), 2 a b))
      /sqrt(a^2 (u + v)^2 + b^2 (u - v)^2 + 4 a^2 b^2), \
    & bf(r)_(u u) = (0, 0, 0), quad bf(r)_(u v) = (0, 0, 1/2), quad
      bf(r)_(v v) = (0, 0, 0), quad L = ⟨bf(r)_(u u), bf(n)⟩ = 0, \
    & M = ⟨bf(r)_(u v), bf(n)⟩
      = (a b)/sqrt(a^2 (u + v)^2 + b^2 (u - v)^2 + 4 a^2 b^2), quad
      N = ⟨bf(r)_(v v), bf(n)⟩ = 0.
  $
  Запишем дифференциальное уравнение, определяющее линии кривизны поверхности:
  #multline[$
    0 = mat(delim: "|", dd v^2, -dd u dd v, dd u^2; E, F, G; L, M, N)
    = -M(G dd v^2 - E dd u^2) = \
    = (a b((a^2 + b^2 + v^2) dd u^2 - (a^2 + b^2 + u^2) dd v^2))
    /(4 sqrt(a^2 (u + v)^2 + b^2 (u - v)^2 + 4 a^2 b^2)).
  $]
  Отсюда получаем
  $
    (dd u^2)/(a^2 + b^2 + u^2) = (dd v^2)/(a^2 + b^2 + v^2), quad
    (dd u)/sqrt(a^2 + b^2 + u^2) = plus.minus (dd v)/sqrt(a^2 + b^2 + v^2), \
    op("arsh") u/sqrt(a^2 + b^2)
    = plus.minus op("arsh") v/sqrt(a^2 + b^2) + C, \
    sh (op("arsh") u/sqrt(a^2 + b^2) minus.plus op("arsh") v/sqrt(a^2 + b^2))
    = sh C, \
    u/sqrt(a^2 + b^2) sqrt(a^2 + b^2 + v^2)/sqrt(a^2 + b^2)
    minus.plus sqrt(a^2 + b^2 + u^2)/sqrt(a^2 + b^2) v/sqrt(a^2 + b^2)
    = sh C,
  $
  так как $sh (x plus.minus y) = sh x ch y plus.minus ch x sh y$ и
  $ch x = sqrt(1 + sh^2 x)$. Таким образом, линии кривизны данной поверхности
  задаются уравнением
  $
    u sqrt(a^2 + b^2 + v^2) plus.minus v sqrt(a^2 + b^2 + u^2) = "const".
  $
] <ans:paraboloid-curvature-lines>

#answer[@pr:helicoid-curvature-lines][Как известно (см. соответствующие задачи
  для геликоида в первой части книги), имеем $E = ⟨bf(r)_u, bf(r)_u⟩ = 1$,
  $F = ⟨bf(r)_u, bf(r)_v⟩ = 0$, $G = ⟨bf(r)_v, bf(r)_v⟩ = a^2 + u^2$,
  $L = ⟨bf(r)_(u u), bf(n)⟩ = 0$,
  $M = ⟨bf(r)_(u v), bf(n)⟩ = - a/sqrt(a^2 + u^2)$, #source(
    348,
  )$N = ⟨bf(r)_(v v), bf(n)⟩ = 0$. Запишем дифференциальное уравнение,
  определяющее линии кривизны поверхности:
  #multline[$
    0 = mat(delim: "|", dd v^2, -dd u dd v, dd u^2; E, F, G; L, M, N)
    = -M(G dd v^2 - E dd u^2) = \
    = - (a(dd u^2 - (a^2 + u^2) dd v^2))/sqrt(a^2 + u^2).
  $]
  Отсюда получаем $dd v^2 = (dd u^2)/(a^2 + u^2)$,
  $dd v = plus.minus (dd u)/sqrt(a^2 + u^2)$. Следовательно,
  $
    v = plus.minus ln (u + sqrt(a^2 + u^2)) + C.
  $
] <ans:helicoid-curvature-lines>

#answer[@pr:helicoid-catenoid-asymptotic][Согласно
  задаче~@pr:helicoid-curvature-lines, линии кривизны геликоида задаются
  уравнениями $v = plus.minus ln (u + sqrt(a^2 + u^2)) + C$. Как известно,
  вторая квадратичная форма катеноида имеет вид
  $- (a dd u^2)/(u^2 + a^2) + a dd v^2$. Тогда значение второй квадратичной
  формы на касательных векторах к кривым, являющимся образами линий кривизны при
  изометрии, равно
  $
    - a/(u^2 + a^2) + a (1/sqrt(a^2 + u^2))^2 = 0.
  $
  Таким образом, линии кривизны при наложении переходят в асимптотические линии
  катеноида.] <ans:helicoid-catenoid-asymptotic>

#answer[@pr:moulding-surface-curvature-lines][Из условия следует, что
  $bi(rho)(s)$~— плоская кривая. Пусть $bf(n)$, $bf(b)$~— векторы нормали и
  бинормали кривой $bi(rho)(s)$. Тогда $bf(a) = plus.minus bf(b)$. Будем
  считать, что $bf(a) = bf(b)$. Отсюда следует, что $bf(v) times bf(n) = bf(a)$,
  $bf(v) times bf(a) = -bf(n)$, $bf(n) times bf(a) = bf(v)$.
  $bf(r)_s = bf(v) + k g bf(v)
  = (1 + k g) bf(v)$, $bf(r)_u = f' bf(a) - g' bf(n)$,
  $
    & E = ⟨bf(r)_s, bf(r)_s⟩ = (1 + k g)^2, quad
      F = ⟨bf(r)_s, bf(r)_u⟩ = 0, \
    & G = ⟨bf(r)_u, bf(r)_u⟩ = (f')^2 + (g')^2, quad
      bf(r)_s times bf(r)_u = -(1 + k g) g' bf(a) - (1 + k g) f' bf(n), \
    & bf(m) = (bf(r)_s times bf(r)_u)/abs(bf(r)_s times bf(r)_u)
      = - 1/sqrt((f')^2 + (g')^2) (f' bf(n) + g' bf(a)), \
    & bf(r)_(s s) = k' g bf(v) + k(1 + k g) bf(n), quad
      bf(r)_(s u) = k g' bf(v), quad
      bf(r)_(u u) = f'' bf(a) - g'' bf(n), \
    & L = ⟨bf(r)_(s s), bf(m)⟩ = - (k f'(1 + k g))/sqrt((f')^2 + (g')^2),
      quad M = ⟨bf(r)_(s u), bf(m)⟩ = 0, \
    & N = ⟨bf(r)_(u u), bf(m)⟩ = (f' g'' - f'' g')/sqrt((f')^2 + (g')^2),
  $
  #source(349)Уравнения линий кривизны имеют вид
  $
    0 = mat(delim: "|", dd u^2, -dd s dd u, dd s^2; E, F, G; L, M, N)
    = (E N - G L) dd u dd s.
  $
  Отсюда видно, что линиями кривизны являются кривые, определяемые уравнениями
  $s = "const"$, $u = "const"$.] <ans:moulding-surface-curvature-lines>

#answer[@pr:plane-tube-curvatures][Имеем: а)–в)~$bf(r)_s
  = bf(v) - bf(v) a cos phi k = bf(v)(1 - a k cos phi)$,
  $
    & bf(r)_phi = -bf(n) a sin phi + bf(b) a cos phi, \
    & E = ⟨bf(r)_s, bf(r)_s⟩ = (1 - a k cos phi)^2, quad
      F = ⟨bf(r)_s, bf(r)_phi⟩ = 0, quad
      G = ⟨bf(r)_phi, bf(r)_phi⟩ = a^2, \
    & bf(r)_s times bf(r)_phi
      = -bf(b) a(1 - a k cos phi) sin phi - bf(n) a(1 - a k cos phi) cos phi, \
    & abs(bf(r)_s times bf(r)_phi) = a(1 - a k cos phi), quad
      bf(m) = (bf(r)_s times bf(r)_phi)/abs(bf(r)_s times bf(r)_phi)
      = -bf(b) sin phi - bf(n) cos phi, \
    & bf(r)_(s s) = bf(n) k(1 - a k cos phi) - bf(v) a dot(k) cos phi, quad
      bf(r)_(s phi) = bf(v) a k sin phi, \
    & bf(r)_(phi phi) = -bf(n) a cos phi - bf(b) a sin phi, quad
      L = ⟨bf(r)_(s s), bf(m)⟩ = -k(1 - a k cos phi) cos phi, \
    & M = ⟨bf(r)_(s phi), bf(m)⟩ = 0, quad
      N = ⟨bf(r)_(phi phi), bf(m)⟩ = a, \
    & K = (L N - M^2)/(E G - F^2) = - (k cos phi)/(a(1 - a k cos phi)), \
    & H = (E N + G L - 2 M F)/(E G - F^2) = nil \
    & quad quad nil = ((1 - a k cos phi)^2 a
      + a^2 (-k(1 - a k cos phi) cos phi))
      /(a^2 (1 - a k cos phi)^2)
      = (1 - 2 a k cos phi)/(a(1 - a k cos phi));
  $

  г)~запишем уравнение на линии кривизны:
  $
    0 = mat(delim: "|", dd phi^2, -dd s dd phi, dd s^2; E, F, G; L, M, N)
    = (E N - G L) dd s dd phi
    = a(1 - a k cos phi) dd s dd phi.
  $
  Так как $1 - a k cos phi > 0$, то $dd s dd phi = 0$ и линии кривизны имеют вид
  $s = "const"$, $phi = "const"$.] <ans:plane-tube-curvatures>

#answer[@pr:tube-curvature-lines][Имеем:
  $
    & bf(r)_s = bf(v) + a(-k bf(v) + kappa.alt bf(b)) cos phi
      - a kappa.alt bf(n) sin phi = nil \
    & quad quad quad quad nil = bf(v)(1 - a k cos phi)
      - bf(n) a kappa.alt sin phi + bf(b) a kappa.alt cos phi, \
    & bf(r)_phi = -bf(n) a sin phi + bf(b) a cos phi, quad
      E = ⟨bf(r)_s, bf(r)_s⟩ = (1 - a k cos phi)^2 + a^2 kappa.alt^2, \
    & #source(350)F = ⟨bf(r)_s, bf(r)_phi⟩ = a^2 kappa.alt, quad
      G = ⟨bf(r)_phi, bf(r)_phi⟩ = a^2, \
    & bf(r)_s times bf(r)_phi
      = bf(v)(-a^2 kappa.alt sin phi cos phi
        + a^2 kappa.alt cos phi sin phi) + nil \
    & quad quad nil + bf(n)(a k cos phi - 1) a cos phi
      + bf(b)(a k cos phi - 1) a sin phi = nil \
    & quad quad quad quad nil
      = -a(1 - a k cos phi)(bf(n) cos phi + bf(b) sin phi), \
    & bf(m) = (bf(r)_s times bf(r)_phi)/abs(bf(r)_s times bf(r)_phi)
      = -bf(n) cos phi - bf(b) sin phi, \
    & bf(r)_(s s) = bf(v)(-a dot(k) cos phi + a k kappa.alt sin phi) + nil \
    & quad nil + bf(n)(-a dot(kappa.alt) sin phi + k(1 - a k cos phi)
        - a kappa.alt^2 cos phi)
      + bf(b)(a dot(kappa.alt) cos phi - a kappa.alt^2 sin phi), \
    & bf(r)_(s phi) = bf(v) a k sin phi - bf(n) a kappa.alt cos phi
      - bf(b) a kappa.alt sin phi, \
    & bf(r)_(phi phi) = -bf(n) a cos phi - bf(b) a sin phi, quad
      L = ⟨bf(r)_(s s), bf(m)⟩
      = a kappa.alt^2 - k cos phi + a k^2 cos^2 phi, \
    & M = ⟨bf(r)_(s phi), bf(m)⟩ = a kappa.alt, quad
      N = ⟨bf(r)_(phi phi), bf(m)⟩ = a.
  $

  Запишем уравнение на линии кривизны:
  #multline[$
    0 = mat(delim: "|", dd phi^2, -dd s dd phi, dd s^2; E, F, G; L, M, N)
    = \
    = mat(
      delim: "|",
      dd phi^2, -dd s dd phi, dd s^2;
      (1 - a k cos phi)^2 + a^2 kappa.alt^2, a^2 kappa.alt, a^2;
      a kappa.alt^2 - k cos phi + a k^2 cos^2 phi, a kappa.alt, a
    ) = \
    = mat(
      delim: "|",
      dd phi^2, -dd s dd phi, dd s^2;
      (1 - a k cos phi)^2 + a^2 kappa.alt^2, a^2 kappa.alt, a^2;
      k cos phi - 1/a, 0, 0
    ) = a(1 - a k cos phi)(dd phi + kappa.alt dd s) dd s.
  $]
  Так как $1 - a k cos phi > 0$, то имеем $dd s = 0$ или
  $(dd phi)/(dd s) = -kappa.alt$. Следовательно, линии кривизны имеют вид
  $s = "const"$, $phi = - integral kappa.alt dd s + "const"$.]
<ans:tube-curvature-lines>

#answer[@pr:enneper-curvature-lines][Имеем:
  $
    & bf(r)_u = (3 v^2 - 3 u^2 - 1/3, 6 u v, 2 v), quad
      bf(r)_v = (6 u v, 3 u^2 - 3 v^2 - 1/3, 2 u), \
    & E = ⟨bf(r)_u, bf(r)_u⟩ = (3 v^2 - 3 u^2 - 1/3)^2 + 36 u^2 v^2 + 4 v^2
      = (3 u^2 + 3 v^2 + 1/3)^2, \
    & #source(351)F = ⟨bf(r)_u, bf(r)_v⟩
      = (3 v^2 - 3 u^2 - 1/3) 6 u v + 6 u v (3 u^2 - 3 v^2 - 1/3)
      + 2 v 2 u = 0, \
    & G = ⟨bf(r)_v, bf(r)_v⟩ = 36 u^2 v^2 + (3 u^2 - 3 v^2 - 1/3)^2 + 4 u^2
      = (3 u^2 + 3 v^2 + 1/3)^2,
  $
  #multline[$
    bf(r)_u times bf(r)_v = (6 u^2 v + 6 v^3 + 2/3 v,
      6 u^3 + 6 u v^2 + 2/3 u, \
      (1/3 + 3 u^2 + 3 v^2)(1/3 - 3 u^2 - 3 v^2)),
  $]
  $
    & abs(bf(r)_u times bf(r)_v) = (3 u^2 + 3 v^2 + 1/3)^2, \
    & bf(n) = (bf(r)_u times bf(r)_v)/abs(bf(r)_u times bf(r)_v)
      = ((2 v, 2 u, 1\/3 - 3 u^2 - 3 v^2))/(3 u^2 + 3 v^2 + 1\/3), \
    & bf(r)_(u u) = (-6 u, 6 v, 0), quad bf(r)_(u v) = (6 v, 6 u, 2), quad
      bf(r)_(v v) = (6 u, -6 v, 0), \
    & L = ⟨bf(r)_(u u), bf(n)⟩
      = (-6 u 2 v + 6 v 2 u)/(3 u^2 + 3 v^2 + 1\/3) = 0, \
    & M = ⟨bf(r)_(u v), bf(n)⟩
      = (6 v 2 v + 6 u 2 u + 2(1\/3 - 3 u^2 - 3 v^2))
      /(3 u^2 + 3 v^2 + 1\/3) = 2, \
    & N = ⟨bf(r)_(v v), bf(n)⟩
      = (6 u 2 v - 6 v 2 u)/(3 u^2 + 3 v^2 + 1\/3) = 0.
  $
  Запишем уравнение на линии кривизны:
  $
    0 = mat(delim: "|", dd v^2, -dd u dd v, dd u^2; E, F, G; L, M, N)
    = 2 (3 u^2 + 3 v^2 + 1/3)^2 (dd u^2 - dd v^2).
  $
  Отсюда получаем
  $
    dd u^2 - dd v^2 = (dd u + dd v)(dd u - dd v) = 0
    => u plus.minus v = "const".
  $
  Ответ: $u plus.minus v = "const"$.] <ans:enneper-curvature-lines>

#answer[@pr:orthogonal-gauss-formula][Так как $E = ⟨bf(r)_u, bf(r)_u⟩$, то
  $bf(r)_u = sqrt(E) bf(l)$, $abs(bf(l)) = 1$. Аналогично,
  $bf(r)_v = sqrt(G) bf(m)$, $abs(bf(m)) = 1$. Гауссова кривизна поверхности
  выражается через коэффициенты первой и второй квадратичных форм следующим
  образом: $K = (L N - M^2)/(E G)$, где $L = ⟨bf(r)_(u u), bf(n)⟩$,
  $M = ⟨bf(r)_(u v), bf(n)⟩$, $N = ⟨bf(r)_(v v), bf(n)⟩$;
  $bf(r)_(u u) = 1/2 E_u/sqrt(E) bf(l) + sqrt(E) bf(l)_u$. Так как
  $⟨bf(r)_u, bf(n)⟩ = 0$, то $L = sqrt(E) ⟨bf(l)_u, bf(n)⟩$. Так как
  $⟨bf(l), bf(l)⟩ = 1$, то $⟨bf(l)_u, bf(l)⟩ = 0$ и отсюда
  $bf(l)_u = p_1 bf(m) + q_1 bf(n)$.

  #source(352)Аналогично, $N = sqrt(G) ⟨bf(m)_v, bf(n)⟩$,
  $bf(m)_v = p_2 bf(l) + q_2 bf(n)$. \
  Тогда $L N = sqrt(E G) ⟨bf(l)_u, bf(n)⟩ ⟨bf(m)_v, bf(n)⟩
  = sqrt(E G) q_1 q_2 = sqrt(E G) ⟨bf(l)_u, bf(m)_v⟩$.

  Точно так же показывается, что
  $
    M^2 = sqrt(E G) ⟨bf(l)_v, bf(m)_u⟩ quad "и" quad
    K = (⟨bf(l)_u, bf(m)_v⟩ - ⟨bf(l)_v, bf(m)_u⟩)/sqrt(E G),
  $
  $⟨bf(l)_u, bf(m)_v⟩ = ⟨bf(l)_u, bf(m)⟩_v - ⟨bf(l)_(u v), bf(m)⟩$,
  $⟨bf(l)_v, bf(m)_u⟩ = ⟨bf(l)_v, bf(m)⟩_u - ⟨bf(l)_(u v), bf(m)⟩$. \
  Тогда $K = (⟨bf(l)_u, bf(m)⟩_v - ⟨bf(l)_v, bf(m)⟩_u)/sqrt(E G)$,
  #multline[$
    partial/(partial v) ⟨bf(l)_u, bf(m)⟩
    = partial/(partial v) (⟨bf(r)_(u u), bf(r)_v⟩/sqrt(E G))
    = - partial/(partial v) (⟨bf(r)_u, bf(r)_(u v)⟩/sqrt(E G)) = \
    = - 1/2 partial/(partial v)
    (((partial\/partial v) ⟨bf(r)_u, bf(r)_u⟩)/sqrt(E G))
    = - 1/2 partial/(partial v) ((partial E\/partial v)/sqrt(E G)).
  $]
  В этой выкладке мы два раза воспользовались тем, что $⟨bf(r)_u, bf(r)_v⟩ = 0$.
  Аналогично,
  $
    partial/(partial u) ⟨bf(l)_v, bf(m)⟩
    = 1/2 partial/(partial u) ((partial G\/partial u)/sqrt(E G)).
  $
  В итоге получаем
  $
    K = -1/(2 sqrt(E G)) {partial/(partial v)
      ((partial E\/partial v)/sqrt(E G))
      + partial/(partial u) ((partial G\/partial u)/sqrt(E G))}.
  $
] <ans:orthogonal-gauss-formula>

#answer[@pr:semigeodesic-gauss-curvature][Воспользуемся формулой для гауссовой
  кривизны поверхности с квадратичной формой $dd s^2 = E dd u^2 + G dd v^2$ (см.
  задачу~@pr:orthogonal-gauss-formula). Гауссова кривизна такой поверхности
  равна
  $
    K = -1/(2 sqrt(E G)) {partial/(partial v)
      ((partial E\/partial v)/sqrt(E G))
      + partial/(partial u) ((partial G\/partial u)/sqrt(E G))}.
  $
  Полагая в выражении для кривизны $E equiv 1$, получаем
  $
    K = - 1/(2 sqrt(G)) partial/(partial u) ((partial G\/partial u)/sqrt(G))
    = - 1/(2 sqrt(G)) partial/(partial u) (2 (partial sqrt(G))/(partial u))
    = - ((partial^2\/partial u^2) sqrt(G))/sqrt(G).
  $
  Ответ: $K = - 1/sqrt(G) (partial^2 sqrt(G))/(partial u^2)$.]
<ans:semigeodesic-gauss-curvature>

#answer[@pr:conformal-gauss-curvature][$K = - 1/(2 B) Delta ln B$, где $Delta$~—
  оператор Лапласа.] <ans:conformal-gauss-curvature>

#source(353)#answer[@pr:exponential-metric-curvature][Для вычисления кривизны
  можно воспользоваться формулой, выведенной в
  задаче~@pr:semigeodesic-gauss-curvature. Имеем $G(u, v) = e^(2 u)$, откуда
  $
    K = - 1/e^u (partial^2 e^u)/(partial u^2) = -1.
  $
] <ans:exponential-metric-curvature>

#answer[@pr:theorema-egregium][Показать, что через метрику выражаются скалярные
  произведения $⟨bf(r)_(i j), bf(r)_k⟩$ и разности
  $⟨bf(r)_(i j), bf(r)_(k l)⟩ - ⟨bf(r)_(i k), bf(r)_(j l)⟩$.]
<ans:theorema-egregium>

#answer[@pr:revolution-area-bending][Рассмотрим поверхность вращения $M$ с
  уравнением
  $
    x = r(u) cos phi, quad y = r(u) sin phi, quad z = h(u),
  $
  где $a <= u <= b$, $0 <= phi <= 2 pi$. Элемент площади этой поверхности равен
  $dd sigma = r(u) sqrt(r'^2 + z'^2) dd u dd phi$. Будем искать деформацию
  поверхности вращения в виде $x = R(u, epsilon) cos phi$,
  $y = R(u, epsilon) sin phi$, $z = H(u, epsilon)$ с условием равенства
  элементов площади
  $
    r sqrt(r'^2 + h'^2) dd u dd phi
    = R sqrt(R'^2 + H'^2) dd u dd phi.
  $
  Положим $R(u, epsilon) = epsilon r(u)$, $epsilon -> 1 - 0$. Тогда это
  уравнение допускает решение
  $
    H(u, epsilon) = h(a)
    + 1/epsilon integral_a^u sqrt((1 - epsilon^4) r'^2 (t) + h'^2 (t))
    dd t,
  $
  которое и определяет искомое семейство поверхностей вращения, удовлетворяющих
  условию задачи#ed-note[При $epsilon = 1$ подынтегральное выражение равно
    $abs(h')$, поэтому $H(u, 1) = h(u)$ при всех $u$, лишь если $h' >= 0$. Так,
    для тора $r = 2 + cos u$, $h = sin u$, $0 <= u <= 2 pi$, имеем
    $H(2 pi, 1) - H(0, 1) = 4$, а не 0; нужное изгибание тора дают торы
    $r = 2\/B + B cos v$, $h = B sin v$, $0 < B <= 1$, причем параллель $u$
    переходит в параллель $v$, для которой
    $2 u + sin u = 2 v + B^2 sin v$.].] <ans:revolution-area-bending>

#answer[@pr:weierstrass-representation][а)~$F'^2_1 lr((w)) + F'^2_2 lr((w))
  + F'^2_3 lr((w)) = 0$; б)~$dd s^2 = Lambda^2 (w)(dd u^2 + dd v^2)$, где
  $
    Lambda^2
    = (abs(F'^2_1 lr((w))) + abs(F'^2_2 lr((w))) + abs(F'^2_3 lr((w))))/2.
  $
] <ans:weierstrass-representation>

#answer[@pr:associated-minimal-surfaces][#run-in[Указание]Использовать связь
  между тремя квадратичными формами поверхности.]
<ans:associated-minimal-surfaces>

#answer[@pr:incomplete-positive-metric][Кривизну $K$ считаем по формуле
  $K = - 1/(2 Lambda) Delta ln Lambda$, где $Lambda = e^(-2 u^2)$, и находим,
  что $K = 2 e^(2 u^2) > 0$. Неполнота метрики следует из существования
  уходящего в бесконечность пути конечной длины, а именно, $v = 0$.
  Изометрическое вложение метрики в $RR^3$ в виде выпуклой поверхности
  невозможно, так как интегральная кривизна
  $
    integral.double K dd S = integral.double 2 dd u dd v = infinity,
  $
  #source(354)а интегральная кривизна выпуклой поверхности, равная площади ее
  сферического изображения, не превышает $4 pi$.]
<ans:incomplete-positive-metric>
