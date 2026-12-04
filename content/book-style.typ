#import "main-defs.typ": (
  dd, empty-atom, nil, paragraph-indent, petit, petit-leading, petit-size,
  reference-rules, spaced,
)
#import "numbering.typ": reset-section
#import "statements.typ": (
  after-opening, new-paragraph, numbered-display, prepend-heading, sequence,
)

// The page of the book, 60×90/16, 145×215 mm. The type area is 113.4 mm
// wide with 44 lines of 10 pt on an 11 pt baseline under the running head,
// as printed; the answers are set in 9 pt on 10 pt. The text is set in
// Libertinus Serif, the formulas in New Computer Modern Math, as in the
// companion «Курс дифференциальной геометрии и топологии» of the authors.
#let page-width = 145mm
#let page-height = 215mm
#let body-margin = (left: 15.8mm, right: 15.8mm, top: 21mm, bottom: 24mm)
#let text-font = "Libertinus Serif"
#let head-font = "Libertinus Serif"
#let math-font = "New Computer Modern Math"
#let baseline-skip = 11pt
// Libertinus Serif has a cap height of 0.658 em: the gap between the lines
// gives the baseline skip.
#let line-gap = baseline-skip - 6.58pt

// Capitals, a hyphen between letters not broken.
#let upper-word(value) = upper(value).replace(
  regex("(\p{L})-(\p{L})"),
  m => m.captures.first() + "\u{2011}" + m.captures.last(),
)
// A title in capitals except its formulas.
#let upper-text(body) = {
  if type(body) == str { upper-word(body) } else if (
    body.func() == math.equation
  ) {
    body
  } else if body.func() == [].func() {
    body.children.map(upper-text).join()
  } else if body.func() == text { upper-word(body.text) } else if (
    body.func() in (emph, strong)
  ) {
    body.func()(upper-text(body.body))
  } else { body }
}

// A title the book breaks into lines stands in one line in the running head
// and the contents.
#let one-line(body) = {
  if type(body) != content { body } else if (
    body.func() == linebreak
  ) [ ] else if (
    body.func() == [].func()
  ) { body.children.map(one-line).join() } else { body }
}

// The plain text of a title, or none if it holds more than words.
#let title-text(body) = {
  if type(body) == str { body } else if body.has("text") { body.text } else if (
    body == [ ]
  ) { " " } else if body.func() == [].func() {
    let parts = body.children.map(title-text)
    if parts.all(part => part != none) { parts.join() }
  }
}
// A centred title too long for one line falls into two lines of nearly
// equal length, as printed: «§ 1. Криволинейные системы / координат.
// Простейшие примеры». A title with a formula, or one that needs three
// lines, is broken by the paragraph.
#let balanced-title(lead, title, width) = context {
  let full = [#lead#title]
  let plain = title-text(title)
  if plain == none or measure(full).width <= width { return full }
  let words = plain.split(" ")
  let best = none
  for k in range(1, words.len()) {
    // A preposition or a conjunction does not end a line: «в», «и», «на».
    if words.at(k - 1).clusters().len() <= 2 { continue }
    let first = measure([#lead#words.slice(0, k).join(" ")]).width
    let second = measure(words.slice(k).join(" ")).width
    let widest = calc.max(first, second)
    if widest <= width and (best == none or widest < best.at(0)) {
      best = (widest, k)
    }
  }
  if best == none { return full }
  let k = best.at(1)
  [#lead#words.slice(0, k).join(" ")#linebreak()#words.slice(k).join(" ")]
}

// A page that opens a part, the answers, the preface or another unnumbered
// piece has neither running head nor folio; nor has the frontispiece
// (main-defs.typ).
#let opening-page() = {
  let page = here().page()
  (
    query(heading.where(level: 1)).map(it => it.location().page())
      + query(<bare-page>).map(it => it.location().page())
  ).contains(page)
}

// The title in the running head: its short form if it has one.
#let running-title(it) = {
  if it.supplement in (auto, none) { it.body } else { it.supplement }
}

// «Часть 1» letterspaced, as in the heads of the book.
#let part-name(number) = text(tracking: 0.12em)[Часть~#number]

// The running head over a rule, the folio outside: even pages «10 Часть 1»,
// odd pages «§ 1. _Системы координат_ 11», the last section begun on the
// page or before it; before § 1 of a part the part on both. An unnumbered
// piece gives its title in italic on both, «Ответы и решения», «Предисловие».
#let running-header = context {
  if opening-page() { return }
  let tops = query(heading.where(level: 1).before(here()))
  if tops.len() == 0 { return }
  let top = tops.last()
  let even = calc.even(counter(page).get().first())
  let part-head = part-name(counter(heading).at(top.location()).first())
  let middle = if top.numbering == none {
    emph(one-line(running-title(top)))
  } else if even { part-head } else {
    let here-page = here().page()
    let sections = query(heading.where(level: 2).after(top.location()))
    let begun = sections.filter(it => it.location().page() <= here-page)
    if begun.len() == 0 { part-head } else {
      let number = counter(heading).at(begun.last().location()).at(1)
      [§~#number. #emph(one-line(running-title(begun.last())))]
    }
  }
  let folio = counter(page).display()
  set par(first-line-indent: 0pt, justify: false)
  set text(font: head-font, size: 10pt)
  block(
    width: 100%,
    inset: (bottom: 2pt),
    {
      // A title too long to stand centred between the folio and its
      // counterpart runs from the margin up to the folio, as the book sets
      // «§ 15. Гомотопия, степень отображения и индекс векторного поля 101».
      layout(size => {
        let reserve = 2.5em.to-absolute()
        if measure(middle).width <= size.width - 2 * reserve {
          grid(
            columns: (2.5em, 1fr, 2.5em),
            align: (left + bottom, center + bottom, right + bottom),
            if even { folio }, middle, if not even { folio },
          )
        } else {
          grid(
            columns: if even { (auto, 1fr) } else { (1fr, auto) },
            column-gutter: 0.4em,
            align: (left + bottom, right + bottom),
            ..if even { (folio, middle) } else { (middle, folio) },
          )
        }
      })
      v(2.2pt)
      line(length: 100%, stroke: 0.5pt)
    },
  )
}

// A formula in the line stands in text style; a line is opened up only as far
// as a tall formula needs, as in TeX: it may reach a little into the gap above
// and below, where the next line has its descenders and capitals. Only formulas
// with a tall construction are measured.
// The large signs carry their limits above and below them, also in the line
// (the rule of text-math-rules).
#let large-signs = "∫∬∭∮∑∏⋃⋂⋁⋀⨁⨂"
#let tall-marks = (
  "frac(",
  "binom(",
  ..large-signs.clusters(),
  "limits",
  "lr(",
  "mat(",
  "vec(",
  "cases(",
  "sqrt(",
  "root(",
  // An arrow or a bar over a letter would touch the descenders of the line
  // above.
  "overline(",
  "arrow(",
  "accent(",
  "t: attach(",
)
#let inline-equation-spaced(it) = {
  let source = repr(it.body)
  if tall-marks.any(mark => source.contains(mark)) {
    context {
      // The parts of the formula above and below the baseline, each
      // measured in a line beside a strut that stands wholly above or wholly
      // below the baseline.
      let strut = 100pt
      let part(shift) = (
        measure({
          set text(top-edge: "bounds", bottom-edge: "bounds")
          box(height: strut, baseline: shift)
          it
        }).height
          - strut
      )
      let below = part(0%)
      let above = part(100%)
      // The formula reaches into the space between the lines as far as the
      // text does: above the capital height no higher than a bracket, below
      // the baseline no lower than a descender.
      // The large signs carry their limits above and below, as does
      // `limits(…)`.
      let limited = ("limits", ..large-signs.clusters()).any(mark => (
        source.contains(mark)
      ))
      let hang = if limited { 0.1em } else { 0.25em }
      // Where the lines stand wider apart than in the text (the answers,
      // 9 pt on 14.5 pt), as in TeX a tall formula takes also the extra
      // gap: half of it above, half below, so that two tall formulas in
      // neighbouring lines keep clear of each other.
      let spare = calc.max(0pt, par.leading.to-absolute() - line-gap) / 2
      text(
        top-edge: calc.max(
          calc.max(above, 0.75em.to-absolute()) - 0.067em.to-absolute() - spare,
          0.683em.to-absolute(),
        ),
        bottom-edge: calc.min(
          -calc.max(below, hang.to-absolute()) + hang.to-absolute() + spare,
          0pt,
        ),
        it,
      )
    }
  } else { it }
}
// A short formula stays whole in its line, «$n + 1$»: TeX discourages a break
// after a relation or an operation by a penalty, Typst breaks there as
// readily as between words.
#let short-formula = 6em
// A formula in the line is set in the style of a display, as printed: its
// fractions at full size.
#let display-style = math.display([]).func()

// A differential right after a sign or a solidus stands close to it,
// «−du dv», «(−du² + dv²)», «dk/ds»: Typst, as TeX, would set the empty
// operator of `dd` (main-defs.typ) a thin space off a sign that opens an
// expression and off the solidus; a binary sign keeps its own space either
// way. The body of a formula, a bracket, a fraction or a cell of a matrix
// with such a differential set without its operator; none if it holds none.
#let signed(body) = {
  let flat(it) = if it.func() == [].func() {
    it.children.map(flat).flatten()
  } else { (it,) }
  let atoms = flat(body)
  let (operator, spacing, letter) = dd.children
  // The atom before the current one: spaces and the records of a numbered
  // display are left out.
  let unseen = (
    [ ].func(),
    metadata,
    counter("").step().func(),
    state("").update(none).func(),
    (context none).func(),
  )
  let kept = ()
  let before = none
  let dropped = false
  let changed = false
  for (i, atom) in atoms.enumerate() {
    if dropped and atom == spacing {
      dropped = false
      continue
    }
    dropped = false
    if atom.func() in unseen {
      kept.push(atom)
      continue
    }
    let mark = if before != none { before.at("text", default: none) }
    let close = mark in ("−", "+", "±", "∓", "/")
    if (
      close and atom == operator and atoms.at(i + 1, default: none) == spacing
    ) {
      dropped = true
      changed = true
      continue
    }
    if close and atom.func() == math.attach and atom.base == dd {
      let scripts = atom.fields()
      let _ = scripts.remove("base")
      atom = math.attach(letter, ..scripts)
      changed = true
    }
    kept.push(atom)
    before = atom
  }
  if changed { kept.join() }
}
#let close-signs(body) = {
  let closed = signed(body)
  if closed == none { body } else { closed }
}

// Typst breaks a longer formula in the line after any relation or operation,
// also inside brackets, as readily as between words; TeX discourages these
// breaks by penalties, and the book avoids them. So a longer formula keeps
// whole a bracket narrower than `short-group`, «ℂ × (ℂ ∖ {0})»,
// «dd s² = λ (du² + dv²)», and does not end in a piece narrower than
// `short-tail`: no line ends in «… x² + y² = r² <» with «1.» on the next one,
// or in «K =» with the fraction alone on the next line. The kept parts are
// boxed formulas, ordinary atoms like a bracket, so the spacing stays. The
// rules of the signs (text-math-rules) reach such a part from the formula
// around it; its own supplement marks it so that they do not apply twice.
#let short-group = 8em
#let short-tail = 4em
#let relation-signs = "=≠<>≤≥⩽⩾≈≅≃∼≡≢∈∉∋⊂⊃⊆⊇⊄→←↔↦⟶⇒⇔⊥⟂⋈∶:".clusters()
#let binary-signs = "+−±∓×·⋅∗∘∧∨∖∩∪⊕⊗⊙".clusters()
#let kept-part = [kept part]
// The formula in the style of a display, a short one or one kept whole in a
// box.
#let kept-together(body) = {
  let shown(part) = math.equation(math.display(part), block: false)
  let width(part) = measure(shown(part)).width
  if width(body) < short-formula.to-absolute() { return box(shown(body)) }
  let kept(part) = box(math.equation(
    math.display(part),
    block: false,
    supplement: kept-part,
  ))
  let sequence = [].func()
  let space = [ ].func()
  let parts(it) = if it.func() == sequence { it.children } else { (it,) }
  // A call, «ch(k u)», is a sequence of the name and the bracket.
  let children = parts(body).map(parts).flatten()
  if children.any(it => it.func() == linebreak) { return shown(body) }
  let signs = relation-signs + binary-signs
  let sign(it) = {
    let base = if it.func() == math.attach { it.base } else { it }
    let mark = base.at("text", default: none)
    if mark in relation-signs { "relation" } else if mark in binary-signs {
      "binary"
    }
  }
  // The places where Typst breaks: after a relation not followed by another
  // one, after an operation that is not unary.
  let breaks(atoms) = {
    let seen = atoms
      .enumerate()
      .filter(((i, it)) => it.func() != space)
      .map(((i, it)) => i)
    let found = ()
    for (k, i) in seen.enumerate() {
      let kind = sign(atoms.at(i))
      if kind == none or k == seen.len() - 1 { continue }
      if kind == "relation" and sign(atoms.at(seen.at(k + 1))) == "relation" {
        continue
      }
      let before = if k > 0 { atoms.at(seen.at(k - 1)) }
      if (
        kind == "binary"
          and (
            before == none
              or sign(before) != none
              or before.at("text", default: none) in (",", ";")
          )
      ) { continue }
      found.push(i)
    }
    found
  }
  // The atoms with their last piece kept with the pieces before it while it
  // is narrower than `short-tail`; none if no piece is wide enough to end a
  // line.
  let glued(atoms) = {
    let found = breaks(atoms)
    if found.len() == 0 { return atoms }
    let last = found
      .rev()
      .find(i => (
        width(atoms.slice(i + 1).join())
          >= (
            short-tail.to-absolute()
          )
      ))
    if last == none { return none }
    if last == found.last() { return atoms }
    (..atoms.slice(0, last + 1), kept(atoms.slice(last + 1).join()))
  }
  // The atoms kept whole from their first break on, when no piece is wide
  // enough to end a line: the line may still break inside a bracket before
  // it, «((1 + f′²) u′² + … + h² H′²) = 1». The sign is spaced inside the
  // part, after an empty atom, as in the formula; the part, set as a
  // closing bracket, adds no space before it, also after an operator,
  // «C̃at = Cat − 1».
  let closed(atoms) = {
    let start = breaks(atoms).first()
    while (
      start > 0
        and (
          atoms.at(start - 1).func() == space
            or sign(atoms.at(start - 1)) != none
        )
    ) { start -= 1 }
    let rest = kept((nil, ..atoms.slice(start)).join())
    (..atoms.slice(0, start), math.class("closing", rest))
  }
  // A bracket with a sign inside, also with scripts or after the name of a
  // function, «f(x + 1)²»; an operator keeps its space before it,
  // «cos(u + v)²».
  let group(it) = {
    let base = parts(if it.func() == math.attach { it.base } else { it })
    let inner = repr(base.last())
    (
      base.first().func() != math.op
        and inner.starts-with("lr(")
        and signs.any(sign => inner.contains("[" + sign + "]"))
    )
  }
  // A short bracket is kept whole; a wider one keeps its last piece,
  // «{(x, …, x) | σ ∈ G}», and the brackets inside it are treated alike,
  // «(… + (h² + u²(r)) H′²(r)) = 1».
  let prepared(children) = {
    let short = children.map(it => (
      group(it) and width(it) < short-group.to-absolute()
    ))
    let opened(it) = {
      let inside = parts(it.body)
      if inside.len() < 3 { return it }
      let inner = inside.slice(1, -1).map(parts).flatten()
      let atoms = prepared(inner)
      let middle = glued(atoms)
      if middle == none { middle = closed(atoms) }
      if middle == inner { return it }
      let rebuilt = (inside.first(), ..middle, inside.last()).join()
      if it.has("size") { math.lr(rebuilt, size: it.size) } else {
        math.lr(rebuilt)
      }
    }
    // A space of the source beside a box would be set as a word space.
    children
      .enumerate()
      .filter(((i, it)) => {
        not (
          it.func() == space
            and (i > 0 and short.at(i - 1) or short.at(i + 1, default: false))
        )
      })
      .map(((i, it)) => if short.at(i) { kept(it) } else if (
        it.func() == math.lr and group(it)
      ) { opened(it) } else { it })
  }
  let atoms = prepared(children)
  let line = glued(atoms)
  shown((if line == none { closed(atoms) } else { line }).join())
}
#let inline-equation(it) = context {
  if it.body.func() != display-style {
    return kept-together(close-signs(it.body))
  }
  // A part kept whole stands at its full height, so that a bracket around
  // it grows as around the formula itself; the formula decides the line.
  if it.supplement == kept-part {
    return text(top-edge: "bounds", bottom-edge: "bounds", it)
  }
  inline-equation-spaced(it)
}

// Rules of the text and of formulas, shared by the book and the
// corrections sheet.
#let text-math-rules(body) = {
  // The blank line of the source opens a paragraph with its indent, also
  // after a display, a list or a heading; text without a blank line after a
  // display goes on with the sentence from the margin.
  show parbreak: it => {
    new-paragraph
    it
  }
  // Abbreviations and initials stand with a thin space and do not break
  // inside: «т. е.», «А. Н. Колмогоров».
  show regex("\b\p{L}{1,2}\.(?:\u{a0}\p{L}{1,2}\.)+"): it => box(
    it.text.replace("\u{a0}", "\u{2009}"),
  )
  // A text hyphen following inline math belongs to the preceding symbol.
  show regex("-"): it => [#text("\u{2060}")#it]
  // A short ending stays with the formula before it: «$n$-мерный» breaks
  // after the hyphen only, «$j$-й» not at all. Defined after the rule for
  // every hyphen, so that it applies first.
  show regex("-\p{Cyrillic}{1,3}\b"): it => [#sym.wj#box(it.text)]
  show regex("^-"): [#sym.wj#"-"#sym.wj]
  // No line begins with a dash: «$X$~— метрическое пространство».
  show "—": it => [#sym.wj#it]
  show "–": it => [#sym.wj#it]
  // Words inside formulas take the text face; the math font has no
  // Cyrillic.
  show math.equation: set text(font: math-font, weight: "regular")
  // A formula in bold text is bold too.
  show strong: it => {
    show math.equation: set text(weight: "bold")
    it
  }
  // As in TeX: delimiters keep their size around indices unless a formula
  // asks for growing ones, `grow((…))`. Around a fraction, a sum, a
  // product, an integral with limits they grow, as the book prints them:
  // «(∂u/∂r)²», «⟨∑ rᵢ dqⁱ, ∑ rⱼ dqʲ⟩»; around a union or a bouquet not,
  // «π₁(⋁_A S¹)».
  set math.lr(size: 1em)
  let grows(group) = ("frac(", "limits(", .."∫∬∭∮∑∏".clusters()).any(
    mark => repr(group.body).contains(mark),
  )
  let parts(group) = group.body.at("children", default: ())
  let delimiter(part, char) = part.at("text", default: none) == char
  // Braces mark their contents for the rule of the colon.
  let set-builder = [set-builder]
  show math.lr: it => {
    let closed = signed(it.body)
    if closed != none {
      return if it.size == 1em { math.lr(closed) } else {
        math.lr(closed, size: it.size)
      }
    }
    if grows(it) and it.size == 1em { return math.lr(it.body, size: 100%) }
    // A function or an operator stands a thin space off its bracket, as
    // printed, «ln (u + v)», «div (bi(xi))», «⋂ (…)»: Typst would set them
    // close. After a letter or a sign the empty atom adds nothing.
    let braces = parts(it).len() > 1 and delimiter(parts(it).first(), "{")
    set math.equation(supplement: set-builder) if braces
    [#nil#it]
  }
  // A differential after a sign or a solidus in a numerator or a
  // denominator, `(dd x \/ dd t)/(dd y \/ dd t)` (signed).
  show math.frac: it => {
    let num = signed(it.num)
    let denom = signed(it.denom)
    if num == none and denom == none { return it }
    let fields = it.fields()
    let _ = fields.remove("num")
    let _ = fields.remove("denom")
    math.frac(
      if num == none { it.num } else { num },
      if denom == none { it.denom } else { denom },
      ..fields,
    )
  }
  // A script on a bracketed group sits on its closing bracket, as in TeX
  // without \left…\right: «(x¹)²», «|xᵢ|²» keep the exponent at its height
  // instead of lifting it over the indices inside. A growing group carries
  // its scripts as a whole.
  show math.attach: it => {
    // An exponent of the differential sits on its letter, «d²y», `dd^2 y`.
    if it.base == dd {
      let (operator, spacing, letter) = dd.children
      let scripts = it.fields()
      let _ = scripts.remove("base")
      return operator + spacing + math.attach(letter, ..scripts)
    }
    let group = it.base
    if group.func() != math.lr or group.has("size") or grows(group) {
      return it
    }
    let sign(part) = type(part.at("text", default: none)) == str
    let children = parts(group)
    if (
      children.len() < 2
        or not sign(children.first())
        or not sign(children.last())
        or delimiter(children.first(), "{")
    ) { return it }
    let scripts = it.fields()
    let _ = scripts.remove("base")
    let (..rest, close) = children
    [#nil#close-signs(rest.join())#math.attach(close, ..scripts)]
  }
  show math.equation: it => {
    // A part kept whole has the rules from the formula around it.
    if it.supplement == kept-part { return it }
    // The colon of «f: A -> B» is punctuation followed by a space a little
    // wider than after a comma, and the line may break after it, as
    // printed. In braces, «{x : x > 0}», it is a relation, spaced on both
    // sides, as in TeX.
    show regex("^:$"): colon => context {
      if math.equation.supplement == set-builder {
        math.class("relation", colon)
      } else {
        math.class("punctuation", colon)
        empty-atom("relation")
      }
    }
    // A comma is followed by a third of an em, as printed, «(1, 1, 1)»,
    // «f(x, y)»; in an index by nothing, «a_(i,j)». A decimal comma, `"0,5"`,
    // is text and stays close. So is a semicolon, «P(X; A, B)»,
    // «H = {…}; V = {…}».
    show regex("^[,;]$"): comma => {
      math.class("punctuation", comma)
      nil
      empty-atom("punctuation")
    }
    // An ellipsis is three periods a thin space apart, as in TeX:
    // «x_1, …, x_n». Between factors it stands a thin space off them,
    // `dotsm`.
    let period = math.class("punctuation", ".")
    show "…": math.class("normal", [#period#nil#period#nil#period])
    show regex("\p{Cyrillic}+"): word => text(font: text-font, word)
    // The limits of integrals, sums, unions, bouquets stand above and below
    // them, also in the line, as printed. There the sign itself keeps the
    // size of the text, «тогда, когда ∫_(S¹) ω = 0», «X = ⋃_i X_i», though
    // the rest of the formula is set in the style of a display: the book
    // sets most integrals in the line at the size of a display, some at
    // the size of the text; here all at the size of the text, as in TeX.
    let large(sign) = if it.block { math.limits(sign) } else {
      math.limits(math.inline(sign))
    }
    show regex("[" + large-signs + "]"): large
    // ≥ and ≤ are slanted, as printed.
    // ∇ with its index is a letter of the formula, «∇_k ∇_l − ∇_l ∇_k»:
    // Typst would take it for an operator and lose the space of the minus.
    show "∇": math.class("normal", sym.nabla)
    show "≥": sym.gt.eq.slant
    show "≤": sym.lt.eq.slant
    it
  }
  show math.equation.where(block: false): inline-equation
  // The entries of a matrix stand at the size of a display, fractions
  // included, as printed; the rebuilt matrix carries a label so that the
  // rule does not apply to it again. Its columns stand an em apart, as
  // printed and as in TeX, and each row holds a strut, as in TeX, so that
  // rows of letters stand as far apart as printed; rows of fractions keep
  // the gap of the style.
  set math.mat(column-gap: 1em)
  let strut = math.class("closing", hide(box(height: 1.1em, baseline: 0.3em)))
  show math.mat: it => {
    if it.at("label", default: none) == <displayed-mat> { return it }
    let fields = it.fields()
    let rows = fields.remove("rows")
    let _ = fields.remove("label", default: none)
    // A partition line keeps the stroke of the style when it has none of
    // its own: the constructor takes no `auto`.
    let augment = fields.at("augment", default: none)
    if (
      type(augment) == dictionary
        and augment.at("stroke", default: none) == auto
    ) {
      let _ = augment.remove("stroke")
      fields.insert("augment", augment)
    }
    let cells = rows.map(row => row.map(cell => (
      math.display(close-signs(cell)) + strut
    )))
    [#math.mat(..fields, ..cells)<displayed-mat>]
  }
  // The lines of a system in a brace stand at the size of a display, as the
  // entries of a matrix: «z = ½ (u² − v²)» with a fraction of full size
  // (5.26), as printed; Typst sets them at the size of the text. The label
  // of the matrix rule marks the rebuilt system.
  show math.cases: it => {
    if it.at("label", default: none) == <displayed-mat> { return it }
    let fields = it.fields()
    let rows = fields.remove("children")
    let _ = fields.remove("label", default: none)
    let rows = rows.map(row => math.display(close-signs(row)) + strut)
    [#math.cases(..fields, ..rows)<displayed-mat>]
  }
  // A differential after a sign that opens a display, `$ dd s^2 = -dd t^2
  // … $` (signed): the display is rebuilt; a numbered one when the style
  // has numbered it (statements.typ), the label stays with the original.
  show math.equation.where(block: true): it => {
    let closed = signed(it.body)
    if closed == none or it.has("label") { it } else {
      math.equation(closed, block: true, numbering: it.numbering)
    }
  }
  body
}

// A line of a display as tall as a display of its own: three lines of the
// text, an integral with its limits and a bracket around another one
// (book-style below).
#let tall-row = 3 * baseline-skip

// The gap between the rule under «Часть 1» and the title of its first
// section, as printed.
#let part-sink = 30mm

#let book-style(body) = {
  set page(
    width: page-width,
    height: page-height,
    margin: body-margin,
    numbering: "1",
    header: running-header,
    header-ascent: 3.5mm,
    footer: none,
  )
  set text(font: text-font, size: 10pt, lang: "ru")
  set par(
    justify: true,
    leading: line-gap,
    spacing: line-gap,
    first-line-indent: paragraph-indent,
  )
  // The bookmarks carry the printed numbers: «Часть 1», «§ 1. Системы
  // координат».
  set heading(numbering: (..numbers) => {
    let n = numbers.pos()
    if n.len() == 1 { "Часть " + str(n.first()) } else if n.len() == 2 {
      "§ " + str(n.last()) + "."
    }
  })
  // The editorial notes «*1)» at the foot of the page, as small type.
  set footnote.entry(separator: line(length: 25%, stroke: 0.4pt))
  show footnote.entry: it => {
    let note = it.note
    let mark = numbering(
      note.numbering,
      ..counter(footnote).at(note.location()),
    )
    set text(size: petit-size)
    set par(leading: petit-leading, first-line-indent: 1em)
    // The build compares the page of each entry with the page of its mark. A
    // note is not split across pages: Typst may begin a split note on the page
    // before the line of its mark (typst#5314).
    block(width: 100%, breakable: false)[#metadata((
        kind: "footnote-entry",
      ))#link(note.location(), mark)#h(0.3em)#note.body]
  }
  show heading: set text(weight: "bold")
  // A part opens a page: «Часть 1» letterspaced over a rule where the
  // running head would be, its first section sunk below. An unnumbered
  // piece, «ПРЕДИСЛОВИЕ», «СОДЕРЖАНИЕ», «ОТВЕТЫ И РЕШЕНИЯ», opens a page
  // with its title in bold capitals (the answers sink it, main-defs.typ).
  show heading.where(level: 1): it => {
    let numbered = it.numbering != none
    if numbered {
      context [#metadata((
        kind: "numbered",
        family: "heading",
        level: 1,
        number: (counter(heading).at(it.location()).first(),),
      ))<numbered>]
    }
    set par(first-line-indent: 0pt, justify: false, leading: 0.5em)
    if numbered {
      v(-9mm)
      // The rule 8 pt under the baseline of the title (pp. 9, 109).
      block(width: 100%, above: 0pt, below: part-sink, sticky: true, {
        set block(spacing: 0pt)
        align(center, text(size: 19pt, part-name(context counter(heading)
          .at(it.location())
          .first())))
        v(8.1pt)
        line(length: 100%, stroke: 0.6pt)
      })
    } else {
      block(width: 100%, above: 0pt, below: 7mm, sticky: true, align(
        center,
        text(size: 13pt, upper-text(it.body)),
      ))
    }
  }
  // «§ 1. Системы координат» in bold, centred, a long title in lines of
  // nearly equal length; in the answers «Часть 1» letterspaced. A section
  // begins the numbers of its problems and formulas anew.
  show heading.where(level: 2): set par(
    first-line-indent: 0pt,
    justify: false,
    leading: 0.45em,
  )
  show heading.where(level: 2): it => {
    // «Часть 1» of the answers: the baselines step 31 pt from «ОТВЕТЫ И
    // РЕШЕНИЯ» and 23.5 pt to the first answer (p. 241).
    if it.numbering == none {
      return block(width: 100%, above: 23.2pt, below: 17.6pt, sticky: true, {
        set text(size: 12pt, tracking: 0.12em)
        align(center, it.body)
      })
    }
    reset-section()
    context [#metadata((
      kind: "numbered",
      family: "heading",
      level: 2,
      number: (counter(heading).at(it.location()).at(1),),
    ))<numbered>]
    // 11 pt bold; the baselines step 26.5 pt from the text above to the
    // title and 18 pt from the title to the text below (pp. 17, 62).
    block(width: 100%, above: 19.3pt, below: 11.5pt, sticky: true, {
      set text(size: 11pt)
      let number = context counter(heading).at(it.location()).at(1)
      align(center, balanced-title(
        [§~#number. ],
        it.body,
        0.86 * (page-width - body-margin.left - body-margin.right),
      ))
    })
  }
  // The bookmarks of the answers to a section stand hidden (main-defs.typ).
  show heading.where(level: 3): it => it.body
  show: text-math-rules
  // Emphasis is italic type, not the toggle of emph.
  show emph: it => text(style: "italic", it.body)
  show math.equation.where(block: true): set block(above: 0.7em, below: 0.7em)
  // A display of four lines or more may break across pages between its lines,
  // as printed, rather than leave the foot of a page empty; so may one of two
  // or three lines whose first and last lines are each as tall as a display
  // of their own (`tall-row`): «∫₀ˢ cos (∫₀ˢ k(t) dt + C) ds = 0» over the
  // same with sin (18.117). Other displays of up to three lines, and
  // numbered ones, stay whole. Typst splits a display wherever the page
  // ends, so its first two lines (its first tall line) go first as an empty
  // block that gives its room back: where they do not fit, the display
  // begins on the next page, and no short line of it stands alone at the
  // foot of a page. (A last line alone at the head of the next page can
  // remain.) After a one-line opening kept with it (`after-opening`) the
  // first line is enough: it stands with its opening.
  show math.equation.where(block: true, numbering: none): it => {
    let lines = if it.body.func() == [].func() { it.body.children } else {
      (it.body,)
    }
    let breaks = lines
      .enumerate()
      .filter(((i, child)) => child.func() == linebreak)
      .map(((i, child)) => i)
    if breaks.len() == 0 { return it }
    context {
      let rows(from, to) = math.equation(
        block: true,
        lines.slice(from, to).join(),
      )
      let first = if breaks.len() >= 3 {
        if after-opening.get() { 1 } else { 2 }
      } else {
        let top = measure(rows(0, breaks.first())).height
        let bottom = measure(rows(breaks.last() + 1, lines.len())).height
        if calc.min(top, bottom) < tall-row { return it }
        1
      }
      let room = measure(rows(0, breaks.at(first - 1))).height
      // The space above a display (the rule above).
      let above = 0.7em.to-absolute()
      block(width: 100%, height: room, above: above, below: 0pt)
      v(-room - above)
      set block(breakable: true)
      it
    }
  }
  // Formula numbers «(3)» at the right margin, on the last row of the
  // formula, as printed.
  set math.equation(number-align: end + bottom)
  show math.equation.where(block: true): it => {
    let parts = if it.body.has("children") { it.body.children } else {
      (it.body,)
    }
    let done = parts.any(part => (
      part.func() == metadata
        and part.value.at("kind", default: none) == "book-display"
    ))
    if done or not (it.has("label") and str(it.label).starts-with("eq:")) {
      it
    } else { numbered-display(it) }
  }
  // Lists «1) … 2) …» as printed: upright labels also inside italic
  // statements, the items at the paragraph indent; «а) … б) …» with
  // `numbering: letter-item`.
  set enum(
    indent: paragraph-indent,
    body-indent: 0.5em,
    numbering: (..n) => text(style: "normal", numbering("1)", ..n)),
  )
  set list(indent: paragraph-indent)
  // The items of a list are paragraphs led by their numbers at the indent,
  // their next lines at the margin, as printed: «1) Длина кривой …».
  show enum: it => {
    let pattern = it.numbering
    let number = if it.start == auto { 1 } else { it.start }
    for item in it.children {
      let given = item.at("number", default: auto)
      if given != auto and given != none { number = given }
      let label = text(style: "normal", if type(pattern) == str {
        numbering(pattern, number)
      } else { pattern(number) })
      // An item that is a display alone runs on after its label, the signs
      // at the size of a display, as printed: «а) ∭_V (φΔψ − ψΔφ) dV = …».
      let parts = if item.body.func() == sequence {
        item.body.children
      } else { (item.body,) }
      let parts = parts.filter(it => it.func() not in ([ ].func(), parbreak))
      let body = if (
        parts.len() == 1
          and parts.first().func() == math.equation
          and parts.first().block
      ) { box(parts.first()) } else { item.body }
      block(
        width: 100%,
        above: par.spacing,
        below: par.spacing,
        prepend-heading(body, [#h(paragraph-indent)#label ]),
      )
      number += 1
    }
  }
  // Figures float near their place (statements.typ).
  set figure(placement: auto, gap: 0.5em)
  show figure: set block(above: 1.2em, below: 1.2em)
  // A table stands centred between paragraphs.
  set table(stroke: 0.4pt, inset: (x: 0.5em, y: 0.35em))
  show table: it => block(
    width: 100%,
    above: 1em,
    below: 1em,
    breakable: false,
    align(center, it),
  )
  show: reference-rules
  body
}

// The contents as printed: «Предисловие . . . 4», «Часть 1» letterspaced
// and centred, the sections «§ 1. Системы координат . . . 9» under it, a
// long title running on under its first word; «О т в е т ы и р е ш е н и я
// . . . 241» letterspaced. Every entry links to its place.
#let contents-line(number, number-width, title, location) = {
  let page = counter(page).at(location).first()
  set par(first-line-indent: 0pt, justify: false, hanging-indent: 0pt)
  grid(
    columns: (number-width, 1fr, 2.4em),
    if number != none { link(location, number) },
    link(location, [#title#h(0.3em)#box(width: 1fr, repeat(gap: 0.3em)[.])]),
    align(right + bottom, link(location, str(page))),
  )
}
#let book-contents = context {
  let headings = query(heading).filter(it => it.outlined)
  set text(size: 9pt)
  set par(leading: 0.4em)
  let spaced-title(body) = text(tracking: 0.12em, body)
  let previous = none
  for it in headings {
    let location = it.location()
    let numbers = counter(heading).at(location)
    if it.level == 1 and it.numbering == none {
      // The prefaces stand together at the head, the answers and the list of
      // literature letterspaced after the parts.
      let after-parts = query(heading.where(level: 1).before(location)).any(
        h => h.numbering != none,
      )
      let first-of-group = previous != none and previous.level == 2
      block(
        width: 100%,
        above: if first-of-group { 1.1em } else { 0.4em },
        below: 0.4em,
        contents-line(
          none,
          0pt,
          if after-parts { spaced-title(one-line(it.body)) } else {
            one-line(it.body)
          },
          location,
        ),
      )
    } else if it.level == 1 {
      block(
        width: 100%,
        above: 1.3em,
        below: 0.8em,
        sticky: true,
        align(center, link(location, text(weight: "bold", part-name(
          numbers.first(),
        )))),
      )
    } else if it.level == 2 and it.numbering != none {
      block(width: 100%, above: 0.35em, below: 0.35em, pad(
        left: 1.2em,
        contents-line(
          [§~#numbers.at(1).],
          2.3em,
          one-line(it.body),
          location,
        ),
      ))
    }
    previous = it
  }
}

// The answers and solutions: the small type of the book on a wide baseline,
// 9 pt on 14.5 pt, as printed; the answers follow each other at it. A tall
// formula in a line takes a part of the wide gap (inline-equation-spaced).
#let answer-baseline = 14.5pt
#let answer-style(body) = {
  set text(size: petit-size)
  let gap = answer-baseline - 0.658 * petit-size
  set par(leading: gap, spacing: gap)
  body
}
