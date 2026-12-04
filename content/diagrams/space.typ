// The computer pictures of surfaces in space. A surface is drawn as the
// mesh of its coordinate lines, its cells white or stippled; the cells and
// the pieces of the axes go from the farthest to the nearest (the painter's
// rule), so that the near cover the far. Where two surfaces meet, both
// should have a coordinate line on the curve of meeting: then no cell
// reaches through another and the rule holds.
#import "common.typ": (
  cetz, dot-stipple, drawing, orthographic, thin-line, vec-dot,
)

// The line of the computer pictures: their coordinate lines, outlines,
// level curves and axes. The book draws them with the pen of its plane
// figures.
#let mesh = (thickness: thin-line, join: "round")

// The stippled cells of the pictures: on a white ground, so that they cover
// what lies behind them.
#let shade = dot-stipple(0.5mm, offset: 0.16mm, ground: white)

// The view of the computer pictures: the eye `distance` units from the
// origin in the direction of `orthographic(azimuth, elevation)`, the page
// through the origin across the line of sight. Points nearer to the eye are
// drawn larger, by distance / (distance − depth).
#let perspective(azimuth, elevation, distance) = {
  let flat = orthographic(azimuth, elevation)
  (
    project: p => {
      let q = distance / (distance - vec-dot(p, flat.toward))
      (flat.project)(p).map(c => c * q)
    },
    toward: flat.toward,
  )
}

// The cells of the surface `f(u, v)`, a point (x, y, z), between its
// coordinate lines u = `us` and v = `vs`; each side of a cell is drawn
// through `bend` points, so that it follows the curve. A side whose middle
// (u, v) satisfies `hide` is not drawn, such as the radii of a disc near
// its centre.
#let surface(f, us, vs, fill: white, bend: 4, hide: (u, v) => false) = {
  let cells = ()
  for (u0, u1) in us.windows(2) {
    for (v0, v1) in vs.windows(2) {
      // The sides in turn, each from its corner to the next.
      let corners = ((u0, v0), (u1, v0), (u1, v1), (u0, v1))
      let sides = range(4).map(k => {
        let (a, b) = (corners.at(k), corners.at(calc.rem(k + 1, 4)))
        let at(t) = (
          a.at(0) + (b.at(0) - a.at(0)) * t,
          a.at(1)
            + (
              b.at(1) - a.at(1)
            )
              * t,
        )
        (
          points: range(bend + 1).map(j => f(..at(j / bend))),
          drawn: not hide(..at(1 / 2)),
        )
      })
      cells.push((
        kind: "cell",
        sides: sides,
        center: f((u0 + u1) / 2, (v0 + v1) / 2),
        fill: fill,
      ))
    }
  }
  cells
}

// An axis from `from` to `to`, the arrowhead and `label` at `to` (the
// label on the side `anchor` of the tip), cut into `pieces` for the
// painter's rule.
#let axis(from, to, label, anchor: "south", pieces: 40) = {
  let at(t) = from.zip(to).map(((a, b)) => a + (b - a) * t)
  let parts = range(pieces).map(k => (
    kind: "piece",
    from: at(k / pieces),
    to: at((k + 1) / pieces),
    center: at((k + 0.5) / pieces),
    head: k == pieces - 1,
  ))
  parts.push((kind: "label", at: to, body: label, anchor: anchor))
  parts
}

// The picture of `items` (cells and axes) seen in `view` (`orthographic`
// of common.typ), `unit` millimetres to the unit of length.
#let space-picture(view, unit, ..items) = drawing({
  import cetz.draw: content, line
  let project(p) = (view.project)(p).map(c => c * unit)
  let items = items.pos().flatten()
  let shapes = items.filter(it => it.kind != "label")
  for it in shapes.sorted(key: it => vec-dot(it.center, view.toward)) {
    if it.kind == "cell" {
      let outline = it.sides.map(side => side.points.slice(1)).join()
      let all-drawn = it.sides.all(side => side.drawn)
      line(
        ..outline.map(project),
        close: true,
        fill: it.fill,
        stroke: if all-drawn { mesh } else { none },
      )
      if not all-drawn {
        for side in it.sides.filter(side => side.drawn) {
          line(..side.points.map(project), stroke: mesh)
        }
      }
    } else {
      line(
        project(it.from),
        project(it.to),
        stroke: mesh,
        mark: if it.head { (end: "stealth") } else { none },
      )
    }
  }
  for it in items.filter(it => it.kind == "label") {
    content(project(it.at), it.body, anchor: it.anchor)
  }
})
