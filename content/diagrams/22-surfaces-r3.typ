// The figure of § 22: two surfaces touching a plane at one point, one
// inside the other, built from their equations in the view of the book.
#import "common.typ": (
  cetz, inside-polygon, lettered-drawing, orthographic, runs-where, sample,
  seen-hidden, spot, thick-line,
)

// Рис. 96. The cups z = x²/2R + y²/2R′ touching the plane z = 0 at the
// origin from above: M₂ with R = R′ = 7.75 mm up to the height 26.9 mm, M₁
// inside it with R = 2.14, R′ = 1.37 mm up to 26.8 mm; a parallelogram of
// the plane. The view: the plane tilted by 24° towards the viewer, the
// picture turned by 25.6°. M₁ is dashed where M₂ hides it; the plane is cut
// where the cups hide it.
#let tangent-surfaces() = lettered-drawing({
  import cetz.draw: *
  let tilt = 24deg
  let flat = orthographic(0deg, tilt)
  let roll = 25.6deg
  let at(p) = {
    let (x, y) = (flat.project)(p)
    (
      x * calc.cos(roll) - y * calc.sin(roll),
      x * calc.sin(roll) + y * calc.cos(roll),
    )
  }
  // The rim at the height h and the outline of the cup: the curve of its
  // points where the line of sight touches it, y = −R′ tan 24°.
  // Its far arc runs from the right end of the outline to the left one.
  let cup(r, r2, h) = {
    let height((x, y)) = x * x / (2 * r) + y * y / (2 * r2)
    let (a, b) = (calc.sqrt(2 * r * h), calc.sqrt(2 * r2 * h))
    let y = -r2 * calc.tan(tilt)
    let rim-at(t) = (a * calc.cos(t), b * calc.sin(t), h)
    let start = calc.asin(y / b)
    (
      rim: sample(rim-at, 0, 2 * calc.pi, n: 160),
      far: sample(rim-at, start, 180deg - start, n: 100),
      outline: sample(
        x => (x, y, height((x, y))),
        -a * calc.cos(start),
        a * calc.cos(start),
        n: 80,
      ),
    )
  }
  let outer = cup(7.75, 7.75, 26.9)
  let inner = cup(2.14, 1.37, 26.8)
  // M₂ hides what lies within its outline and below its rim.
  let rim = outer.rim.map(at)
  let shape = (outer.outline + outer.far).map(at)
  let seen-through(p) = inside-polygon(at(p), rim)
  let hidden-by-outer(p) = inside-polygon(at(p), shape)
  set-style(stroke: thick-line)
  // The plane: a parallelogram of z = 0, its far side behind the cups.
  let (a, b, c, d) = (
    (-17.9, 3.7, 0),
    (-22.6, -18.1, 0),
    (18.2, -8.1, 0),
    (
      22.9,
      13.7,
      0,
    ),
  )
  line(at(a), at(b), at(c), at(d))
  let far = sample(
    t => (
      d.at(0) + (a.at(0) - d.at(0)) * t,
      d.at(1) + (a.at(1) - d.at(1)) * t,
      0,
    ),
    0,
    1,
  )
  for run in runs-where(far, p => not hidden-by-outer(p)) {
    line(..run.map(at))
  }
  // The cups.
  line(..rim)
  line(..outer.outline.map(at))
  seen-hidden(at, seen-through, inner.rim)
  seen-hidden(at, seen-through, inner.outline)
  spot(at((0, 0, 0)), radius: 0.55mm)
  // The names beside the right ends of the rims: M₁ between the rims, M₂
  // outside.
  content(at(inner.rim.first()), $M_1$, anchor: "west")
  content(at(outer.rim.first()), $M_2$, anchor: "west")
})
