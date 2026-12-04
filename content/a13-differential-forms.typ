#import "main-defs.typ": *
#import "statements.typ": *
#answers-section(<sec:differential-forms>)

#answer[@pr:exterior-derivative-examples][а)~$2(z - 1) dd x and dd y
  and dd z$; б)~$y z dd x and dd z + x z dd y and dd z$;
  в)~$6 y^2 dd x and dd y and dd z$; г)~0; д)~0; е)~0; ж)~$dd f and dd g$;
  з)~0.] <ans:exterior-derivative-examples>

#answer[@pr:cartan-one-form][Свести задачу к случаю постоянных
  коэффициентов.] <ans:cartan-one-form>

#answer[@pr:spherical-gradients][а)~$(2 r cos theta, -r sin theta, 0)$;

  б)~$(6 r sin theta + e^r cos phi - 1, 3 r cos theta,
    -(e^r sin phi)/(r sin theta))$;

  в)~$(-(2 cos theta)/r^3, -(sin theta)/r^3, 0)$.] <ans:spherical-gradients>

#source(303)#answer[@pr:divisibility-one-form][#run-in[Указание]Рассмотреть
  векторное поле $bf(X)$, двойственное форме $omega$. Показать, что существует
  система локальных координат $(x^1, dots, x^n)$, в которой
  $bf(X) = partial/(partial x^1)$. Далее рассмотреть формы $Omega$ и $omega$ в
  этой системе координат.] <ans:divisibility-one-form>
