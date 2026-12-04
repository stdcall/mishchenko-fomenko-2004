// The figure of the answers of § 10: the sphere and the cone tangent to it
// along a parallel, with the development of the cone.
#import "common.typ": (
  arrowed, cetz, hidden, lettered-drawing, orthographic, sample, seen-hidden,
  spot, thick-line, vec-add, vec-dot, vec-scale,
)

// Рис. 132. A sphere of radius 12.6 mm about the origin and the round cone
// with its vertex on the axis 24.6 mm above the centre, tangent to the
// sphere along the parallel γ (the half angle β at the vertex: sin β =
// 12.6 / 24.6), its base 37.7 mm below the vertex; the vector at the point
// P of γ along the generator towards the vertex. The sphere hides the lines
// behind it, the cone does not: the hidden lines of the cone are dashed.
// Beside it the development of the cone at 0.355 of the scale: a sector of
// the angle 2π sin β, the arc γ in it and the vector at the two ends P of
// γ, one vector of the plane.
#let cone-sphere-transport() = {
  let elevation = 8.8deg
  let view = orthographic(0deg, elevation)
  let at = view.project
  let radius = 12.6
  let vertex = 24.6
  let beta = calc.asin(radius / vertex)
  let depth = 37.7
  let cone(rho, psi) = (
    rho * calc.sin(beta) * calc.cos(psi),
    rho * calc.sin(beta) * calc.sin(psi),
    vertex - rho * calc.cos(beta),
  )
  let slant = depth / calc.cos(beta)
  let touch = calc.sqrt(vertex * vertex - radius * radius)
  let cone-seen(psi) = (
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
  // Behind the sphere: a point whose image falls inside the disc of the
  // sphere and lies behind its centre.
  let behind-sphere(p) = {
    let (x, y) = at(p)
    x * x + y * y < radius * radius and vec-dot(p, view.toward) < 0
  }
  let edge = calc.asin(calc.tan(beta) * calc.tan(elevation))
  let psi-p = -125deg
  let p = cone(touch, psi-p)
  let up = vec-scale(8.3 / touch, vec-add((0, 0, vertex), vec-scale(-1, p)))
  // The development: its centre `corner` 17.2 mm above the centre of the
  // base on the page, the sector from the angle −δ/2 to 180° + δ/2, where
  // δ = 2π sin β − π.
  let scale = 0.355
  let corner = (34, (vertex - depth) * calc.cos(elevation) + 17.2)
  let half = (360deg * calc.sin(beta) - 180deg) / 2
  let polar(rho, angle) = vec-add(corner, (
    rho * calc.cos(angle),
    rho * calc.sin(angle),
  ))
  let (inner, outer) = (scale * touch, scale * slant)
  let (left, right) = (180deg + half, -half)
  let carried = vec-scale(4.5, (
    calc.cos(left + 180deg),
    calc.sin(left + 180deg),
  ))
  lettered-drawing({
    import cetz.draw: *
    // The cone.
    for psi in (edge, 180deg - edge) {
      line(at((0, 0, vertex)), at(cone(slant, psi)))
    }
    let base = sample(psi => (psi, cone(slant, psi)), -90deg, 270deg, n: 240)
    // The base: the part hidden by the sphere is left out.
    let runs = ()
    let previous = none
    for q in base {
      let gone = behind-sphere(q.at(1))
      let s = cone-seen(q.at(0))
      let key = if gone { none } else { s }
      if previous == none or runs.last().at(0) != key {
        runs.push((key, ()))
      }
      runs.last().at(1).push(at(q.at(1)))
      previous = key
    }
    for (key, run) in runs.filter(r => r.at(1).len() > 1) {
      if key == true { line(..run) } else if key == false {
        line(..run, ..hidden)
      }
    }
    // The sphere, its strokes of shading and the parallel γ.
    circle((0, 0), radius: radius)
    arc(
      (0, 0),
      start: -90deg,
      stop: -2deg,
      radius: radius - 1.1,
      anchor: "origin",
    )
    arc((0, 0), start: -70deg, stop: -31deg, radius: 8.7, anchor: "origin")
    seen-hidden(
      q => at(q),
      q => vec-dot(q, view.toward) > 0,
      sample(psi => cone(touch, psi), -90deg, 270deg, n: 180),
    )
    arrowed(at(p), at(vec-add(p, up)), stroke: thick-line)
    spot(at(p))
    content(at(p), $P$, anchor: "north-east")
    content(at(cone(touch, -75deg)), $gamma$, anchor: "north")
    // The development.
    line(polar(outer, left), corner, polar(outer, right))
    arc(corner, start: right, stop: left, radius: outer, anchor: "origin")
    arc(corner, start: right, stop: left, radius: inner, anchor: "origin")
    for (angle, side) in ((left, "north-west"), (right, "north-east")) {
      let q = polar(inner, angle)
      arrowed(q, vec-add(q, carried), stroke: thick-line)
      spot(q)
      content(q, $P$, anchor: side)
    }
    content(polar(inner, 90deg), $gamma$, anchor: "north")
  })
}
