// The figures of § 2.
#import "common.typ": (
  cetz, drawing, hidden, label-along, sample, spot, thick-line,
)

// Рис. 8. The torus of problem 2.26 cut by the plane xOz: the meridians of
// radius R about (±a, 0), the outline z = ±R between them, and the plane
// tangent to the torus at two points, seen edge-on: the line through the
// centre of the torus tangent to both meridians. It touches them at the
// saddle points (θ₀ = π − arccos(R/a) and −θ₀ on opposite meridians). The
// halves of the meridians facing the axis are hidden by the torus.
#let bitangent-plane() = {
  set text(size: 8.5pt)
  // a and R in millimetres, as printed; the plane is drawn 1.25 a either way.
  let (a, r) = (18.2, 6.4)
  let reach = 1.25 * a
  let rise = calc.asin(r / a)
  let along = (calc.cos(rise), -calc.sin(rise))
  // The saddle on the meridian about (a, 0): the foot of the perpendicular
  // from its centre to the plane; the other is opposite to it.
  let foot = (a * along.at(0) * along.at(0), a * along.at(0) * along.at(1))
  let saddles = (foot, foot.map(c => -c))
  drawing({
    import cetz.draw: *
    for side in (-1, 1) {
      let meridian(from, to) = sample(
        t => (side * a + r * calc.cos(t), r * calc.sin(t)),
        from,
        to,
        n: 60,
      )
      // The outer half seen, the inner half hidden.
      let outer = if side < 0 { 90deg } else { -90deg }
      line(..meridian(outer, outer + 180deg))
      line(..meridian(outer + 180deg, outer + 360deg), ..hidden)
    }
    line((-a, r), (a, r))
    line((-a, -r), (a, -r))
    line(
      (-reach * along.at(0), -reach * along.at(1)),
      (reach * along.at(0), reach * along.at(1)),
      stroke: thick-line,
    )
    for p in saddles { spot(p) }
    // Each saddle named beyond the outline of the torus, on the side away
    // from the plane: above it on the right of the upper saddle, below it
    // on the left of the lower one.
    content((saddles.at(1).at(0), r), [Седло], anchor: "south-west")
    content((saddles.at(0).at(0), -r), [Седло], anchor: "north-east")
    content((0.05 * a, -r), [Тор], anchor: "north")
    label-along((0.05 * a, 0.05 * a * along.at(1) / along.at(0)), -rise, [
      Плоскость
    ])
  })
}
