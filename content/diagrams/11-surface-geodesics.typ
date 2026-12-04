// The figures of § 11: a self-intersecting geodesic of a cone and the
// development of the cone; the theorem of Clairaut on a vase, a surface of
// revolution.
#import "common.typ": (
  cetz, hidden, lettered-drawing, orthographic, sample, seen-hidden, spot,
  thick-line, vec-add, vec-dot,
)
#import "10-connections.typ": (
  revolution-meridian, revolution-outline, revolution-parallel,
  revolution-point, revolution-profile,
)

// Рис. 65. A round cone whose development is the angle α = 120° (the half
// angle β at its vertex has sin β = α / 2π = 1/3), slant length 49 mm, and
// its geodesic γ, the line at the distance d = 0.3 of the slant length from
// the vertex of the development. A point at the distance ρ from the vertex
// and the angle θ in the development lies on the cone at the longitude
// ψ = 2πθ/α. The geodesic comes up from the base, passes behind the cone
// nearest to the vertex at the longitude 100°, crosses itself in front at
// the distance 2d from the vertex and ends with an arrow. Beside it the
// development: the angle α with its arc, and the chord that is the loop of
// the geodesic between the points identified by the gluing (the distance
// 2d from the vertex), at 0.85 of the length of the rays, as in the book.
#let cone-geodesic() = {
  let elevation = 10.5deg
  let view = orthographic(0deg, elevation)
  let at = view.project
  let alpha = 120deg
  let beta = calc.asin(1 / 3)
  let slant = 49.1
  let apex = slant * calc.cos(beta)
  let turns = 360deg / alpha
  let cone(rho, psi) = (
    rho * calc.sin(beta) * calc.cos(psi),
    rho * calc.sin(beta) * calc.sin(psi),
    apex - rho * calc.cos(beta),
  )
  let seen(psi) = (
    vec-dot(
      (
        calc.cos(beta) * calc.cos(psi),
        calc.cos(beta) * calc.sin(psi),
        calc.sin(beta),
      ),
      view.toward,
    )
      > 0
  )
  let d = 0.3 * slant
  let theta0 = 100deg / turns
  // The geodesic from the base to the distance 0.74 of the slant length.
  let start = theta0 - calc.acos(d / slant)
  let end = theta0 + calc.acos(d / (0.74 * slant))
  let geodesic = sample(
    theta => {
      let psi = turns * theta
      (psi, cone(d / calc.cos(theta - theta0), psi))
    },
    start,
    end,
    n: 240,
  )
  let edge = calc.asin(calc.tan(beta) * calc.tan(elevation))
  let base = sample(psi => (psi, cone(slant, psi)), -90deg, 270deg, n: 180)
  // The development, its vertex at `corner`.
  let corner = (13.6, apex * calc.cos(elevation) / 2)
  let ray = 27
  let chord = 22.9
  let polar(rho, angle) = vec-add(corner, (
    rho * calc.cos(angle),
    rho * calc.sin(angle),
  ))
  lettered-drawing({
    import cetz.draw: *
    for psi in (edge, 180deg - edge) {
      line(at((0, 0, apex)), at(cone(slant, psi)))
    }
    seen-hidden(p => at(p.at(1)), p => seen(p.at(0)), base)
    // The geodesic: its runs in front solid and bold, behind dashed.
    let runs = ()
    for p in geodesic {
      let s = seen(p.at(0))
      if runs.len() == 0 or runs.last().at(0) != s {
        let first = if runs.len() == 0 { () } else {
          (runs.last().at(1).last(),)
        }
        runs.push((s, first))
      }
      runs.last().at(1).push(at(p.at(1)))
    }
    for (i, (s, run)) in runs.enumerate() {
      if not s { line(..run, ..hidden) } else if i == runs.len() - 1 {
        line(..run, stroke: thick-line, mark: (end: "stealth"))
      } else { line(..run, stroke: thick-line) }
    }
    let label-at = geodesic.at(10)
    content(at(label-at.at(1)), $gamma$, anchor: "east")
    // The development.
    line(polar(ray, alpha / 2), corner, polar(ray, -alpha / 2))
    arc(
      corner,
      start: -alpha / 2,
      stop: alpha / 2,
      radius: 3.9,
      anchor: "origin",
    )
    line(polar(chord, alpha / 2), polar(chord, -alpha / 2))
    spot(polar(chord, alpha / 2))
    spot(polar(chord, -alpha / 2))
  })
}

// The vase of Рис. 66 and 67: the surface of revolution of the profile r(z)
// through the radii given (millimetres), drawn from the outline of the book,
// seen at the elevation 10°; its meridian at the longitude −52°.
#let clairaut-vase = revolution-profile(
  (
    7.4,
    7.93,
    8.51,
    9.29,
    10.26,
    11.4,
    12.79,
    14.47,
    16.12,
    17.15,
    17.33,
    16.94,
    16.08,
    14.8,
    13.19,
    11.34,
    9.25,
  ),
  40.11,
)
#let clairaut-elevation = 10deg
#let clairaut-longitude = -52deg

// The vase with its axis (from the height `axis-top` down, dashed inside),
// mouth, foot, outline and meridian, and the parallel at the height z.
#let clairaut-body(z, axis-top) = {
  import cetz.draw: *
  let vase = clairaut-vase
  let top = vase.height
  let view = orthographic(0deg, clairaut-elevation)
  let at = view.project
  // The axis shows through the mouth down to its front rim and below the
  // front of the foot, hidden between them.
  let mouth = (0, -(vase.r)(top), top)
  let foot = (0, -(vase.r)(0), 0)
  line(at((0, 0, axis-top)), at(mouth))
  line(at(mouth), at(foot), ..hidden)
  line(at(foot), at((0, 0, -6.4)))
  line(
    ..sample(a => revolution-point(vase, top, a), 0deg, 360deg, n: 120).map(at),
  )
  for side in (1, -1) {
    line(
      ..revolution-outline(view, clairaut-elevation, vase, 0, top, side).map(
        at,
      ),
    )
  }
  revolution-parallel(view, vase, 0, back: false)
  revolution-parallel(view, vase, z)
  revolution-meridian(
    view,
    vase,
    clairaut-longitude,
    0,
    top,
    stroke: thick-line,
  )
}

// Рис. 66. The theorem of Clairaut: the tangent to the meridian at its
// point on the parallel at the height 32.5 meets the axis; the radius of
// the parallel to that point.
#let clairaut-radius() = {
  let vase = clairaut-vase
  let at = orthographic(0deg, clairaut-elevation).project
  let z = 32.5
  let p = revolution-point(vase, z, clairaut-longitude)
  let meet = z - (vase.r)(z) / (vase.slope)(z)
  lettered-drawing({
    import cetz.draw: *
    clairaut-body(z, meet + 6.4)
    line(at((0, 0, meet)), at(p))
    line(at((0, 0, z)), at(p))
    spot(at((0, 0, meet)))
    spot(at((0, 0, z)))
  })
}

// Рис. 67. A geodesic crossing the meridian on the parallel at the height
// 20.25 at the angle 30° to it; by the relation of Clairaut r sin θ = c
// along it, ψ′(z) = c √(1 + r′²) / (r √(r² − c²)). The radius of the
// parallel to the point of crossing.
#let clairaut-angle() = {
  let vase = clairaut-vase
  let at = orthographic(0deg, clairaut-elevation).project
  let z0 = 20.25
  let c = (vase.r)(z0) * calc.sin(30deg)
  let rate(z) = {
    let (r, s) = ((vase.r)(z), (vase.slope)(z))
    c * calc.sqrt(1 + s * s) / (r * calc.sqrt(r * r - c * c))
  }
  // ψ(z) by the midpoint rule, from z0 up and down in steps of 0.1 mm.
  let walk(to) = {
    let step = if to > z0 { 0.1 } else { -0.1 }
    let (z, psi) = (z0, clairaut-longitude / 1rad)
    let points = ((z, psi),)
    while calc.abs(to - z) > 0.05 {
      psi += rate(z + step / 2) * step
      z += step
      points.push((z, psi))
    }
    points
  }
  let geodesic = walk(7).rev() + walk(26.5).slice(1)
  lettered-drawing({
    import cetz.draw: *
    clairaut-body(z0, 50.5)
    let p = revolution-point(vase, z0, clairaut-longitude)
    line(at((0, 0, z0)), at(p))
    line(
      ..geodesic.map(((z, psi)) => at(revolution-point(vase, z, psi * 1rad))),
      stroke: 1.5 * thick-line,
    )
    spot(at((0, 0, z0)))
  })
}
