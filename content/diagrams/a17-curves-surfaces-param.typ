// The figure of the answers to § 17: the semicubical parabola.
#import "common.typ": cetz, drawing, sample, thick-line

// Рис. 153. The curve x = t², y = t³, −1 ⩽ t ⩽ 1, in units of 36 mm along
// the axis x and 12 mm along the axis y; the axes without arrows.
#let semicubical-parabola() = drawing({
  import cetz.draw: *
  line((-7.5, 0), (42, 0))
  line((0, -16.5), (0, 17))
  line(..sample(t => (36 * t * t, 12 * t * t * t), -1, 1), stroke: thick-line)
})
