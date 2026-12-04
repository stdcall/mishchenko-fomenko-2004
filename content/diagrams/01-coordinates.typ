// The figures of § 1: the coordinate surfaces of the curvilinear systems of
// problems 1.6–1.12, each drawn from the equations of its system, except
// Рис. 4, a vector image of the book's free drawing.
#import "common.typ": (
  book-picture, drawing, orthographic, vec-add, vec-dot, vec-scale,
)
#import "space.typ": axis, perspective, shade, space-picture, surface

#let turn(n) = range(n + 1).map(k => 2 * calc.pi * k / n)
#let steps(a, b, n) = range(n + 1).map(k => a + (b - a) * k / n)

// The view of the pictures of § 1: the axis x towards the reader on the
// left, y to the right, z up.
#let view = orthographic(120deg, 27deg)

// Рис. 1. The cylindrical system, a₁ = a₂ = 1: the cylinders u₁ = 1, 2, the
// planes u₃ = −3/2, 1/2 and the half-planes u₂ = 2π/3, −π/6, the planes and
// half-planes out to u₁ = 3.
#let cylindrical-system() = {
  let point(r, phi, z) = (r * calc.cos(phi), r * calc.sin(phi), z)
  let heights = steps(-1, 1.5, 5)
  let radii = steps(0, 3, 6)
  space-picture(
    view,
    13.2,
    for r in (1, 2) {
      surface((phi, z) => point(r, phi, z), turn(16), heights, fill: shade)
    },
    for z in (-1.5, 0.5) {
      surface(
        (r, phi) => point(r, phi, z),
        radii,
        turn(20),
        bend: 2,
        hide: (r, phi) => r < 1,
      )
    },
    for phi in (2 * calc.pi / 3, -calc.pi / 6) {
      surface(
        (r, z) => point(r, phi, z),
        radii,
        steps(-2, 1.5, 7),
        fill: shade,
        bend: 1,
      )
    },
    axis((0, 0, 0), (6.3, 0, 0), $x$, anchor: "north-west"),
    axis((0, 0, 0), (0, 4.8, 0), $y$, anchor: "north"),
    axis((0, 0, 0), (0, 0, 3.2), $z$, anchor: "east"),
  )
}

// Рис. 2. The spherical system, a₁ = a₂ = a₃ = 1: the sphere u₁ = 1, the cone
// u₂ = π/4 up to the sphere u₁ = 2, and the half-plane u₃ = 2π/3 between the
// spheres u₁ = 1 and u₁ = 7/4.
#let spherical-system() = {
  let point(r, theta, phi) = (
    r * calc.sin(theta) * calc.cos(phi),
    r * calc.sin(theta) * calc.sin(phi),
    r * calc.cos(theta),
  )
  let cone = calc.pi / 4
  let half = 2 * calc.pi / 3
  space-picture(
    view,
    21,
    surface(
      (theta, phi) => point(1, theta, phi),
      steps(0, calc.pi, 16),
      turn(32),
      bend: 2,
    ),
    surface(
      (r, phi) => point(r, cone, phi),
      steps(0, 2, 8),
      turn(24),
      bend: 2,
    ),
    surface(
      (r, theta) => point(r, theta, half),
      steps(1, 1.75, 3),
      steps(0, calc.pi, 16),
      fill: shade,
      bend: 2,
    ),
    axis((0, 0, 0), (2.3, 0, 0), $x$, anchor: "north-west"),
    axis((0, 0, 0), (0, 2.3, 0), $y$, anchor: "north"),
    axis((0, 0, 0), (0, 0, 2.2), $z$, anchor: "east"),
  )
}

// The ellipsoidal system of problem 1.8 in Рис. 3: a₁ = 6,5, a₂ = 2,8,
// a₃ = 1.
#let confocal = (6.5, 2.8, 1)

// The point (u₁, u₂, u₃) of the system with the signs (s₁, s₂, s₃) of
// (x₁, x₂, x₃). As in the book, the longest axis, that of x₁, is drawn as
// y, and x₂ as x.
#let confocal-point((u1, u2, u3), (s1, s2, s3)) = {
  let (a1, a2, a3) = confocal
  // |xᵢ| for a = aᵢ, b and c being the other two.
  let part(a, b, c) = calc.sqrt(calc.max(
    (a - u1) * (a - u2) * (a - u3) / ((b - a) * (c - a)),
    0,
  ))
  (s2 * part(a2, a3, a1), s1 * part(a1, a2, a3), s3 * part(a3, a1, a2))
}

// The signs of the eight octants.
#let octants = for a in (1, -1) {
  for b in (1, -1) {
    for c in (1, -1) { ((a, b, c),) }
  }
}

// The values `grid` with `value` among them.
#let with-value(grid, value) = (..grid, value).sorted().dedup()

// Рис. 3. The ellipsoid u₁ = 0 and, between it and the ellipsoid u₁ = −2,8,
// the hyperboloid of one sheet u₂ = 1,9 and the two sheets of the
// hyperboloid u₃ = 5,575, which cut each other. The coordinate lines go by
// steps of 0,56 in u₁, 0,225 in u₂ and 0,37 in u₃, with the line u₃ = 5,575
// besides. Stippled are the hyperboloid of two sheets and the cells of the
// hyperboloid of one sheet above the plane x₃ = 0 seen from outside.
#let ellipsoidal-system() = {
  let (a1, a2, a3) = confocal
  let (inner, outer) = (0, -2.8)
  let (waist, sheet) = (1.9, 5.575)
  let eye = 24.2
  let view = perspective(118.8deg, 36.7deg, eye)
  let across = steps(a3, a2, 8)
  let along = with-value(steps(a2, a1, 10), sheet)
  let between = steps(outer, inner, 5)
  // The normal of the hyperboloid of one sheet at p away from its axis.
  let outward((x, y, z)) = (
    x / (a2 - waist),
    y / (a1 - waist),
    z / (a3 - waist),
  )
  let seen-outside(cell) = {
    let p = cell.center
    let to-eye = vec-add(vec-scale(eye, view.toward), vec-scale(-1, p))
    p.at(2) > 0 and vec-dot(outward(p), to-eye) > 0
  }
  space-picture(
    view,
    13.67,
    for s in octants {
      surface(
        (u2, u3) => confocal-point((inner, u2, u3), s),
        across,
        along,
        bend: 4,
      )
      surface(
        (u1, u3) => confocal-point((u1, waist, u3), s),
        between,
        along,
        bend: 4,
      ).map(cell => if seen-outside(cell) { cell + (fill: shade) } else {
        cell
      })
      surface(
        (u1, u2) => confocal-point((u1, u2, sheet), s),
        between,
        across,
        fill: shade,
        bend: 4,
      )
    },
    axis((0, 0, 0), (4.2, 0, 0), $x$, anchor: "north-west"),
    axis((0, 0, 0), (0, 4, 0), $y$, anchor: "north-east"),
    axis((0, 0, 0), (0, 0, 3.2), $z$, anchor: "north-east"),
  )
}

// Рис. 4. The surfaces of the ellipsoidal system apart, a free drawing of the
// book: on the right the hyperboloid of one sheet by its rulings with the
// ellipsoid at its waist, between the pieces beyond the sheets of the
// hyperboloid of two sheets; on the left the surfaces cut open. A vector
// image of the drawing.
#let ellipsoidal-system-parts() = drawing(book-picture(
  "/assets/figures/ellipsoidal-system-parts.svg",
  87.7,
))

// The pieces of `items` (lines of `axis` or `plane-line`) whose middle
// satisfies `keep`, brought `by` towards the viewer in the order of drawing:
// they lie on a half-plane and are drawn over its cells.
#let forward(items, by, keep: p => true) = items.map(it => if (
  it.kind == "piece" and keep(it.center)
) {
  it + (center: vec-add(it.center, vec-scale(by, view.toward)))
} else { it })

// A line through `points` of space, cut into pieces for the painter's rule.
#let plane-line(points) = {
  points
    .windows(2)
    .map(((a, b)) => (
      kind: "piece",
      from: a,
      to: b,
      center: a.zip(b).map(((p, q)) => (p + q) / 2),
      head: false,
    ))
}

// Рис. 5. The degenerate ellipsoidal system of problem 1.10: the prolate
// spheroid u₁ = 0,7, the sheet of the hyperboloid u₂ = π/3 outside it up to
// u₁ = 1,35 and the half-plane u₃ = π/2 (that of the axis y) between the
// spheroids u₁ = 0,7 and u₁ = 1,4.
#let prolate-spheroidal-system() = {
  let point(u1, u2, u3) = (
    calc.sinh(u1) * calc.sin(u2) * calc.cos(u3),
    calc.sinh(u1) * calc.sin(u2) * calc.sin(u3),
    calc.cosh(u1) * calc.cos(u2),
  )
  let (inner, outer) = (0.7, 1.4)
  let brim = calc.pi / 3
  let half = calc.pi / 2
  space-picture(
    view,
    21,
    surface(
      (u2, u3) => point(inner, u2, u3),
      steps(0, calc.pi, 18),
      turn(36),
      bend: 2,
    ),
    surface(
      (u1, u3) => point(u1, brim, u3),
      steps(inner, 1.35, 6),
      turn(36),
      bend: 2,
    ),
    surface(
      (u1, u2) => point(u1, u2, half),
      steps(inner, outer, 5),
      steps(0, calc.pi, 12),
      fill: shade,
      bend: 2,
    ),
    axis((0, 0, 0), (3.2, 0, 0), $x$, anchor: "north-west"),
    axis((0, 0, 0), (0, 3.2, 0), $y$, anchor: "north"),
    axis((0, 0, 0), (0, 0, 2.5), $z$, anchor: "east"),
  )
}

// Рис. 6. The degenerate ellipsoidal system of problem 1.11: the oblate
// spheroid u₁ = 0,7, the hyperboloid of one sheet u₂ = π/6 above it up to
// u₁ = 1,3 and the half-plane u₃ = π/2 between the spheroids u₁ = 0,7 and
// u₁ = 1,15, under the rim of the cup.
#let oblate-spheroidal-system() = {
  let point(u1, u2, u3) = (
    calc.cosh(u1) * calc.sin(u2) * calc.cos(u3),
    calc.cosh(u1) * calc.sin(u2) * calc.sin(u3),
    calc.sinh(u1) * calc.cos(u2),
  )
  let (inner, outer) = (0.7, 1.15)
  let cup = calc.pi / 6
  let half = calc.pi / 2
  space-picture(
    view,
    21,
    surface(
      (u2, u3) => point(inner, u2, u3),
      steps(0, calc.pi, 18),
      turn(36),
      bend: 2,
    ),
    surface(
      (u1, u3) => point(u1, cup, u3),
      steps(inner, 1.3, 6),
      turn(36),
      bend: 2,
    ),
    surface(
      (u1, u2) => point(u1, u2, half),
      steps(inner, outer, 5),
      steps(0, calc.pi, 12),
      fill: shade,
      bend: 2,
    ),
    axis((0, 0, 0), (3.2, 0, 0), $x$, anchor: "north-west"),
    axis((0, 0, 0), (0, 3.6, 0), $y$, anchor: "north"),
    axis((0, 0, 0), (0, 0, 2.4), $z$, anchor: "east"),
  )
}

// Рис. 7. The toroidal system of problem 1.12: the torus u₁ = 1, the cap of
// the sphere u₂ = π/4 outside it and a rectangle of the half-plane u₃ = π/2,
// 0 ⩽ r ⩽ 5, −2,5 ⩽ z ⩽ 3,8, with the circles u₁ = 0,02, 0,04, …, 0,36 of
// its bipolar coordinates (r, z).
#let toroidal-system() = {
  let point(u1, u2, u3) = {
    let d = calc.cosh(u1) - calc.cos(u2)
    (
      calc.sinh(u1) * calc.cos(u3) / d,
      calc.sinh(u1) * calc.sin(u3) / d,
      calc.sin(u2) / d,
    )
  }
  let (tube, dome) = (1, calc.pi / 4)
  let (reach, bottom, top) = (5, -2.5, 3.8)
  // The part of the segment from (r0, z0) to (r1, z1) within the
  // rectangle, cut at its sides, or none.
  let cut((r0, z0), (r1, z1)) = {
    let (t0, t1) = (0, 1)
    for (a, b, lo, hi) in ((r0, r1, 0, reach), (z0, z1, bottom, top)) {
      if calc.abs(b - a) < 1e-12 {
        if a < lo or a > hi { return none }
      } else {
        let (s0, s1) = ((lo - a) / (b - a), (hi - a) / (b - a))
        t0 = calc.max(t0, calc.min(s0, s1))
        t1 = calc.min(t1, calc.max(s0, s1))
      }
    }
    if t0 >= t1 { return none }
    let at(t) = (r0 + (r1 - r0) * t, z0 + (z1 - z0) * t)
    (at(t0), at(t1))
  }
  // The runs of the polyline `points` within the rectangle.
  let inside(points) = {
    let runs = ()
    for (p, q) in points.windows(2) {
      let part = cut(p, q)
      if part == none { continue }
      let (a, b) = part
      if runs.len() > 0 and runs.last().last() == a {
        runs.last().push(b)
      } else { runs.push((a, b)) }
    }
    runs
  }
  // The parts of the rectangle within the torus or under the cap.
  let covered((r, z)) = {
    let u1 = calc.ln(calc.sqrt(
      ((r + 1) * (r + 1) + z * z) / ((r - 1) * (r - 1) + z * z + 1e-12),
    ))
    u1 > tube or (z > 0 and r * r + (z - 1) * (z - 1) < 2)
  }
  let near(a, b) = calc.abs(a - b) < 1e-6
  let rectangle = surface(
    (r, z) => (0, r, z),
    steps(0, reach, 25),
    steps(bottom, top, 30),
    fill: shade,
    bend: 1,
    hide: (r, z) => {
      not (
        near(r, 0) or near(r, reach) or near(z, bottom) or near(z, top)
      )
    },
  ).filter(cell => not covered(cell.center.slice(1)))
  let lines = ()
  // The circles u₁ = c of the bipolar coordinates (r, z), centre (cth c, 0)
  // and radius 1/sh c, for c = 0,02, 0,04, …, 0,36; of each only the arc
  // with r ⩽ `reach` is sampled.
  for k in range(1, 19) {
    let c = 0.02 * k
    let (centre, radius) = (1 / calc.tanh(c), 1 / calc.sinh(c))
    let side = calc.max(-1, calc.min(1, (reach - centre) / radius))
    let t0 = calc.acos(side) / 1rad
    let arc = range(121).map(i => {
      let t = t0 + (2 * calc.pi - 2 * t0) * i / 120
      (centre + radius * calc.cos(t), radius * calc.sin(t))
    })
    for run in inside(arc) {
      lines.push(plane-line(run.map(((r, z)) => (0, r, z))))
    }
  }
  space-picture(
    view,
    10.6,
    surface(
      (u2, u3) => point(tube, u2, u3),
      steps(-calc.pi, calc.pi, 16),
      turn(32),
      bend: 2,
    ),
    surface(
      (u1, u3) => point(u1, dome, u3),
      steps(0, tube, 10),
      turn(32),
      bend: 2,
    ),
    rectangle,
    forward(lines.flatten(), 0.15),
    axis((0, 0, 0), (6.3, 0, 0), $x$, anchor: "north-west"),
    forward(
      axis((0, 0, 0), (0, 6, 0), $y$, anchor: "north"),
      0.15,
      keep: p => p.at(1) > 2.2,
    ),
    axis((0, 0, 0), (0, 0, 4.9), $z$, anchor: "east"),
  )
}
