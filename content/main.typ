#set document(
  title: "Сборник задач по дифференциальной геометрии и топологии",
  author: ("А. С. Мищенко", "Ю. П. Соловьев", "А. Т. Фоменко"),
  date: none,
)
#import "book-style.typ": answer-style, book-contents, book-style
#import "main-defs.typ": answers, answers-part, unnumbered-chapter
#import "frontmatter/cover.typ": cover
#import "frontmatter/title.typ": colophon-page, imprint-page, title-page
#cover()
#show: book-style
// The cover stands outside the count: the title page is page 1.
#counter(page).update(1)
#title-page()
#imprint-page()
#unnumbered-chapter(outlined: false)[Содержание]
#book-contents
#include "00-preface.typ"
#include "01-coordinates.typ"
#include "02-curve-surface-equations.typ"
#include "03-classical-metrics.typ"
#include "04-curves.typ"
#include "05-riemannian-metric.typ"
#include "06-second-form.typ"
#include "07-manifolds.typ"
#include "08-tensors.typ"
#include "09-vector-fields.typ"
#include "10-connections.typ"
#include "11-surface-geodesics.typ"
#include "12-curvature-tensor.typ"
#include "13-differential-forms.typ"
#include "14-topology.typ"
#include "15-homotopy-degree.typ"
#include "16-coordinates-more.typ"
#include "17-curves-surfaces-param.typ"
#include "18-curves-more.typ"
#include "19-riemannian-metric-more.typ"
#include "20-gauss-mean-curvature.typ"
#include "21-known-surfaces.typ"
#include "22-surfaces-r3.typ"
#include "23-surface-topology.typ"
#include "24-lines-on-surfaces.typ"
#include "25-manifolds-more.typ"
#include "26-tensor-analysis.typ"
#include "27-manifold-geodesics.typ"
#include "28-curvature-tensor-more.typ"
#include "29-vector-fields-more.typ"
#include "30-transformation-groups.typ"
#include "31-differential-forms-more.typ"
#include "32-homotopy-theory.typ"
#include "33-coverings-bundles.typ"
#include "34-critical-points.typ"
#include "35-variational-problems.typ"
#include "36-general-topology.typ"
#answers[Ответы и решения]
#[
  #show: answer-style
  // «Часть 1» here, not in the file of the answers: the blank line that opens
  // a file would part it from the title above.
  #answers-part(1)
  #include "a01-coordinates.typ"
  #include "a02-curve-surface-equations.typ"
  #include "a03-classical-metrics.typ"
  #include "a04-curves.typ"
  #include "a05-riemannian-metric.typ"
  #include "a06-second-form.typ"
  #include "a07-manifolds.typ"
  #include "a08-tensors.typ"
  #include "a09-vector-fields.typ"
  #include "a10-connections.typ"
  #include "a11-surface-geodesics.typ"
  #include "a12-curvature-tensor.typ"
  #include "a13-differential-forms.typ"
  #include "a14-topology.typ"
  #include "a15-homotopy-degree.typ"
  #answers-part(2)
  #include "a16-coordinates-more.typ"
  #include "a17-curves-surfaces-param.typ"
  #include "a18-curves-more.typ"
  #include "a19-riemannian-metric-more.typ"
  #include "a20-gauss-mean-curvature.typ"
  #include "a21-known-surfaces.typ"
  #include "a22-surfaces-r3.typ"
  #include "a23-surface-topology.typ"
  #include "a24-lines-on-surfaces.typ"
  #include "a25-manifolds-more.typ"
  #include "a26-tensor-analysis.typ"
  #include "a27-manifold-geodesics.typ"
  #include "a28-curvature-tensor-more.typ"
  #include "a29-vector-fields-more.typ"
  #include "a30-transformation-groups.typ"
  #include "a31-differential-forms-more.typ"
  #include "a32-homotopy-theory.typ"
  #include "a33-coverings-bundles.typ"
  #include "a34-critical-points.typ"
  #include "a35-variational-problems.typ"
  #include "a36-general-topology.typ"
]
#include "80-bibliography.typ"
#colophon-page()
