// The figures of § 10: two surfaces touching along a curve, a free drawing
// set as a vector image; a vase, a surface of revolution, with the vectors
// tangent to its parallels carried along a meridian. The helpers of the
// surfaces of revolution serve the figures of § 11 as well.
#import "common.typ": (
  arrowed, book-picture, cetz, drawing, lettered-drawing, orthographic,
  runs-where, sample, seen-hidden, spot, vec-add, vec-dot, vec-scale,
)

// A surface of revolution about the axis z, its radius r(z) for 0 ⩽ z ⩽
// `height` the Catmull–Rom curve through `radii` at equal steps of z: the
// radius `r` and its derivative `slope` as functions of z.
#let revolution-profile(radii, height) = {
  let n = radii.len() - 1
  let step = height / n
  let tangent(i) = if i == 0 { radii.at(1) - radii.at(0) } else if i == n {
    radii.at(n) - radii.at(n - 1)
  } else { (radii.at(i + 1) - radii.at(i - 1)) / 2 }
  // The piece of the curve and the place in it, 0 ⩽ t ⩽ 1.
  let piece(z) = {
    let x = calc.clamp(z / step, 0, n)
    let i = calc.min(calc.floor(x), n - 1)
    (i, x - i, radii.at(i), radii.at(i + 1), tangent(i), tangent(i + 1))
  }
  (
    height: height,
    r: z => {
      let (i, t, p0, p1, m0, m1) = piece(z)
      let (t2, t3) = (t * t, t * t * t)
      (
        (2 * t3 - 3 * t2 + 1) * p0
          + (t3 - 2 * t2 + t) * m0
          + (3 * t2 - 2 * t3) * p1
          + (t3 - t2) * m1
      )
    },
    slope: z => {
      let (i, t, p0, p1, m0, m1) = piece(z)
      let t2 = t * t
      let change = (
        (6 * t2 - 6 * t) * (p0 - p1)
          + (3 * t2 - 4 * t + 1) * m0
          + (3 * t2 - 2 * t) * m1
      )
      change / step
    },
  )
}

// The point of the surface at the height z and the longitude ψ.
#let revolution-point(profile, z, psi) = {
  let r = (profile.r)(z)
  (r * calc.cos(psi), r * calc.sin(psi), z)
}

// Whether the surface faces the viewer of `view` at (z, ψ): its outward
// normal (cos ψ, sin ψ, −r′(z)) points towards the viewer.
#let revolution-seen(view, profile, z, psi) = (
  vec-dot(
    (calc.cos(psi), calc.sin(psi), -(profile.slope)(z)),
    view.toward,
  )
    > 0
)

// The outline of the surface in the view `orthographic(0deg, elevation)`
// from the height `from` to `to`: the points where the surface is tangent
// to the line of sight, on the right (`side: 1`) or on the left (`-1`).
#let revolution-outline(view, elevation, profile, from, to, side) = sample(
  z => {
    let s = calc.clamp(-(profile.slope)(z) * calc.tan(elevation), -1, 1)
    let psi = calc.asin(s)
    revolution-point(profile, z, if side > 0 { psi } else { 180deg - psi })
  },
  from,
  to,
  n: 160,
)

// The parallel at the height z: solid where the surface faces the viewer,
// dashed behind; `back: false` leaves the hidden half out.
#let revolution-parallel(view, profile, z, back: true, ..style) = {
  let points = sample(
    psi => (psi, revolution-point(profile, z, psi)),
    -90deg,
    270deg,
    n: 180,
  )
  let seen(p) = revolution-seen(view, profile, z, p.at(0))
  if back {
    seen-hidden(p => (view.project)(p.at(1)), seen, points, ..style)
  } else {
    // The seen arc may wrap around the ends of the sample (ψ = −90°, 270°):
    // its two pieces are joined there, not across the hidden half.
    let runs = runs-where(points, seen)
    if runs.len() > 1 and seen(points.first()) and seen(points.last()) {
      runs = (runs.last() + runs.first().slice(1),) + runs.slice(1, -1)
    }
    for run in runs {
      cetz.draw.line(..run.map(p => (view.project)(p.at(1))), ..style)
    }
  }
}

// The meridian at the longitude ψ from the height `from` to `to`.
#let revolution-meridian(view, profile, psi, from, to, ..style) = (
  cetz.draw.line(
    ..sample(z => revolution-point(profile, z, psi), from, to, n: 120).map(
      view.project,
    ),
    ..style,
  )
)

// Рис. 63. Two surfaces touching along a curve, with the vectors carried
// along it: a free drawing.
#let tangent-submanifolds() = drawing(book-picture(
  "/assets/figures/tangent-submanifolds.svg",
  65.93,
))

// Рис. 64. A vase, the surface of revolution of the profile r(z) through
// the radii given (millimetres), drawn from the outline of the book; its
// meridian γ at the longitude −62°, and at its points from P up to Q the
// vectors tangent to the parallels, all of them one and the same vector of
// space (problem 10.28 a). The axis shows above the mouth and below the
// foot.
#let meridian-transport() = {
  let elevation = 11deg
  let view = orthographic(0deg, elevation)
  let at = view.project
  let vase = revolution-profile(
    (
      7.51,
      7.88,
      9.1,
      11.11,
      13.27,
      14.62,
      15.17,
      14.99,
      13.98,
      12.4,
      10.61,
      8.94,
      7.49,
      6.36,
      5.8,
      5.74,
      5.94,
      6.43,
      7.26,
      8.39,
      9.55,
    ),
    56.64,
  )
  let top = vase.height
  let psi = -62deg
  let (low, high) = (13.75, 38.3)
  let point(z) = revolution-point(vase, z, psi)
  // The vector tangent to the parallels, pointing to the left.
  let carried = vec-scale(8, (calc.sin(psi), -calc.cos(psi), 0))
  lettered-drawing({
    import cetz.draw: *
    line(at((0, 0, top)), at((0, 0, top + 7)))
    line(at((0, -(vase.r)(0), 0)), at((0, 0, -5.3)))
    line(
      ..sample(a => revolution-point(vase, top, a), 0deg, 360deg, n: 120).map(
        at,
      ),
    )
    for side in (1, -1) {
      line(..revolution-outline(view, elevation, vase, 0, top, side).map(at))
    }
    revolution-parallel(view, vase, 0)
    revolution-parallel(view, vase, low)
    revolution-parallel(view, vase, high)
    revolution-meridian(view, vase, psi, 0, top)
    group({
      set-style(mark: (length: 2.2mm, width: 1mm, inset: 0.6mm))
      for k in range(16) {
        let p = point(low + (high - low) * k / 15)
        arrowed(at(p), at(vec-add(p, carried)))
      }
    })
    spot(at(point(low)))
    spot(at(point(high)))
    content(at(point(high)), $Q$, anchor: "north-west")
    content(at(point(low)), $P$, anchor: "north-west")
    content(at(point(26)), $gamma$, anchor: "west")
  })
}
