// The figures of § 15: free drawings of tori and spheres with glued discs
// and points, two stippled spaces glued at points. Vector images of the
// drawings with the labels of the book set over them.
#import "common.typ": book-picture, lettered-drawing

// Рис. 69. The tori and spheres of problem 15.12, а)–е).
#let glued-tori-spheres() = lettered-drawing(book-picture(
  "/assets/figures/glued-tori-spheres.svg",
  102.25,
  labels: (
    ((25.97, 64.79), emph[а]),
    ((77.07, 65.23), emph[б]),
    ((80.04, 78.13), $approx$),
    ((49.47, 36.74), emph[в]),
    ((91.71, 36.78), emph[г]),
    ((46.71, 4.67), emph[д]),
    ((82.99, 4.39), emph[е]),
  ),
))

// Рис. 70. The spaces X and Y with k pairs of points identified.
#let spaces-glued-points() = lettered-drawing(book-picture(
  "/assets/figures/spaces-glued-points.svg",
  53.03,
  labels: (
    ((11.37, 1.48), $X$),
    ((48.83, 1.38), $Y$),
  ),
))
