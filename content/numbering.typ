// The parts «Часть 1», «Часть 2» count on the first level of
// counter(heading), the sections § 1–§ 36 on its second level through the
// book: a part does not restart them (main-defs.typ, `part`). The problems
// of a section count in it and print with its number, «1.1», «16.4»; the
// figures count through the book, the answers going on with the series of
// the problems, «Рис. 113». Formulas are not numbered in the book; a
// formula label <eq:…> numbers it in its section, should one be needed.
//
// A reference prints the number of its target as the book does: «1.1» for a
// problem, «3» for a figure or a section.
#let section-families = ("pr", "eq")
#let book-families = ("fig",)
#let family-counter(family) = counter("numbered:" + family)
#let reset-section() = {
  for family in section-families { family-counter(family).update(0) }
}

// The section of a location, 0 before § 1.
#let section-of(location) = counter(heading).at(location).at(1, default: 0)

// A primed object «(3′)» shares the number of its base: its label is the
// label of the base with the ending -prime or -dprime, <eq:name> and
// <eq:name-prime>.
#let prime-suffixes = (prime: "′", dprime: "″")
#let label-prime(name) = {
  let found = name.match(regex("^(.+)-(prime|dprime)$"))
  if found == none { return none }
  (
    base: label(found.captures.first()),
    mark: prime-suffixes.at(found.captures.last()),
  )
}

// The number of an object: (section, own) for a problem, (own,) otherwise.
// A primed object counts nothing: it reads the number of its base. An object
// with a number given in the source keeps it (`fixed`).
#let object-number(family, location, prime: none, fixed: none) = {
  if prime != none {
    let base = query(selector(<numbered>).within(prime.base)).filter(it => (
      it.value.family == family
    ))
    return if base.len() == 1 {
      (str(base.first().value.number.last()) + prime.mark,)
    } else { ("?",) }
  }
  if fixed != none { return (fixed,) }
  let own = family-counter(family).at(location).first()
  if family == "pr" { (section-of(location), own) } else { (own,) }
}

// The number as printed: «1.1» for a problem, «3» otherwise.
#let printed-number(number) = number.map(str).join(".")

// The number of a record, counted at its place. The value that the record
// stores is right only from the second pass of the layout on, a reference
// that reads it from the third, and the book has no pass to spare.
#let record-number(record) = {
  let value = record.value
  let at = record.location()
  if "flags" in value {
    object-number(value.family, at, ..value.flags)
  } else if value.family == "heading" {
    (counter(heading).at(at).at(value.level - 1),)
  } else { value.number }
}
#let numbered-record(target) = {
  let found = query(target)
  if found.len() != 1 { return none }
  query(selector(<numbered>).within(target)).at(0, default: none)
}
#let record(family, ..flags) = context [#metadata((
  kind: "numbered",
  family: family,
  number: object-number(family, here(), ..flags.named()),
  flags: flags.named(),
))<numbered>]
