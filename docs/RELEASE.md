# Releasing Arris

## Cutting a release

1. Set `VERSION` in `src/arris/version.py` (the fonts' version string,
   `head.fontRevision` and the unique ID all follow it; outside the drawing
   cache's key, so it redraws nothing).
2. Rebuild everything: `tools/rebuild.sh` (every static weight in a
   process of its own, then both variable fonts with their interpolation
   check, then pytest and fontbakery side by side, and the zip;
   `tools/rebuild.sh extras` also remakes the proofs, the specimen's
   WOFF2s and the presentation). A timing line per phase goes to
   `build/scripts/logs/time.log`.
3. Read `build/scripts/logs/post.log`: pytest passes, fontbakery reports
   no FAIL and no ERROR for the static, variable and Mono sets.
4. Package: `uv run python tools/package.py` writes
   `build/release/Arris-<version>.zip` (static, variable, web, OFL.txt,
   AUTHORS.txt, README.md). It refuses fonts that do not carry the release
   version, the licence URL and installable embedding.
5. Tag the commit `v<version>`; attach the zip to the GitHub release.

Or let GitHub do steps 2 to 5: write the release's section below, set
`VERSION`, merge to `main`, and push the tag (`git tag v<version> &&
git push origin v<version>`). The Release workflow
(`.github/workflows/release.yml`) builds each static family and each
variable font on a runner of its own, keeping each job's drawing cache
between runs, then runs pytest and fontbakery (any FAIL or ERROR stops
it), packages the zip, and publishes the release with the zip and this
file's section for the version. Run it by hand (Actions, Release, Run
workflow) to build and check without publishing: the zip is the run's
artifact; run it on main with "publish" ticked to release that commit
without pushing a tag (it tags `v<version>` itself, and refuses a version
already tagged). The runners have no GPU, so the workflow skips
`tools/vf_spikes.py`; run it on a GPU machine before tagging when the
variable fonts' masters or interpolation change.

After the GitHub release is public, the Release workflow dispatches
`npm.yml` on the release tag and waits for it to publish `@arristype/arris`.
npm authorizes `npm.yml` in `huntrontrakkr/arris-type` as a trusted
publisher. To retry, run the npm workflow with the font version.

## Licence and metadata

The fonts and the glyph drawings (`src/arris/glyphs/`): SIL Open Font
License 1.1 (`OFL.txt`); the engine, tools, tests and documentation: MIT
(`LICENSE`). Copyright The Arris Project Authors (`AUTHORS.txt`); no
Reserved Font Name. Every font carries the copyright
(name 0), the licence and its URL (13, 14), embedding installable (fsType
0). The vendor ID is `NONE` (unregistered): register one with Microsoft
before a commercial distribution if wanted.

## 2.004

With `cv27` enabled, Arris Mono and Mono Narrow now draw a box for each
`[]` next to an exclamation mark, as in `vec![]` and `[]![]`. The fix
applies to upright and italic styles. Each character keeps its monospace
cell, and Rust's `#![` ligature still takes precedence when `calt` is on.
[Issue #40](https://github.com/huntrontrakkr/arris-type/issues/40)

## 2.003

Arris Mono and Arris Mono Narrow now join the Rust inner attribute prefix
`#![`, as in `#![no_std]`. Both hash bars leave a gap on either side of
the exclamation mark and continue to the bracket. The ligature spans
three monospace cells and follows the editor’s contextual alternates
(`calt`) setting. [Issue #39](https://github.com/huntrontrakkr/arris-type/issues/39)

## 2.002

A focused correction for Arris Mono's optional `cv27` bracket ligature
([issue #34](https://github.com/huntrontrakkr/arris-type/issues/34)).

- Consecutive empty-bracket pairs such as `[][]` and `[][][]` now each form
  their own box ligature with `cv27` enabled. The previous context guards
  treated neighboring `[` and `]` from another pair as operators that
  blocked both substitutions.
- Keep the guards against nested or unmatched brackets (`[[]]`, `[[]`,
  and `[]]`), and preserve the optional feature's default-off behavior.
- Add HarfBuzz regressions for adjacent pairs with `calt` on and off,
  plus checks that all monospace advances remain 600 font units.
- No unrelated ligature geometry or metrics change.

## 2.001

Version 2: how the letters stand together. A true Bold and a true Black,
one bar for a height, every corner broken by one rule, five letters
redrawn and the rest checked glyph by glyph along every cut's ladder and
grade, in Arris, its italic, Arris Watch, Arris Mono and Mono Narrow.

- A true Bold and a true Black. Past the Regular each weight has the stem
  that gives a line of its lowercase the colour other families' weight of
  that name has (`instances.STEMS`: Medium 110, SemiBold 133, Bold 155,
  ExtraBold 178, Black 200), read on sixty families at every weight they
  have. On the ladder of the next entry (130 at Bold, 158 at Black)
  Arris's Bold had their SemiBold's colour and its Black their Bold's (the
  owner: "a true bold at the same color as other sets and a true black").
  Past the Regular a bowl's outside cut holds the Regular's size and its
  inside goes square, which is what the counters lacked at 175. Arris Mono
  keeps the next entry's stems, Arris Watch the watch's.
- One bar for a height. Every letter of the lowercase stands on the bar
  the a's and the e's hooks hang from (`lower.hook_ref`), every capital
  and figure on the 5's (`draw._cap_bar`), upright and italic. Each had
  thinned for itself: at Black the O and the E stood on 170 units, the S
  on 154, the 5 on 147, the 3 and the Q on 119 (the owner: "Let's make
  sure that we're extremely consistent like this across everything").
- The hooks of c, a, e and s hang from that bar and end on one line, at
  every weight, in Arris and Arris Mono; the a and the e are as they were
  and the c and the s moved ("a and e are perfect. C needs to change").
  The a's and the e's outer bars are one thickness, the s is drawn on
  their three bars, and at Black the a is the e turned half round, all
  but its notch (`lower.a_like_e`, from Bold).
- One overshoot for a height: the o's on the x-height, the O's on the cap
  height, for every letter and figure that stands over its line
  (`draw._zone_over`). Each had taken what its own outline asked, the C
  3.3 units at Regular by the O's 1.3.
- Every middle bar stands on the centre of its height (H E B S 8 3 e a
  s). It stood 2.5% over it at Regular, about twice what 37 families
  measured do, and the a and the e alone let it go toward Black; the
  owner, shown the options: "I trust your feeling about this". A rise, if
  one is set again, is every letter's alike and fades out from Bold
  (`draw.OPTICAL['counters']`).
- A beak hangs from the bar its letter draws. C, G, Э, Є, the euro and
  thirty more measured it from the weight's own bar, 170 units at Black
  where the capitals stand on 147, and the C's beak ended 23 units under
  the S's and the 2's.
- The Q's square corner is cut as the O's are from Bold, and at Black the
  Q is the O with its tail. The 3's top and foot are the height's bar and
  its waist alone thins, to a notch (the owner, shown it on full bars:
  "Don't fix the italic 3 or the old three. I like the way that it
  notches"). The j stands on the l's foot, turned left, and the hooked j
  is `cv03`; the l and the j end in one cut at every weight; the g's and
  the y's hooks are one hook; an arm's end keeps a small beak at every
  weight.
- The italic at the new weights. Its capitals and figures stand on the
  height's bar too, and an italic capital's bars give a little past the
  stack's least for its bays (the S's, 20 units wide at Black, are 54).
  The cursive q, g and y keep the bowls' notch to Black
  (`lower.BOWL_NOTCH_ITAL`: it was gone from ExtraBold), and their join
  no longer cuts the bar it joins (the q's foot was 137 units for its
  top's 168 at Black). A mouth's own rule never draws its beak out (the
  italic Ә and Ҽ stood 31 units open at Black for 55; the Ҩ, 5). The
  cursive j's body keeps 0.85 of a break inside its hook.
- The italic's lowercase stands on the upright's bar. It kept the weight's
  own horizontal, and from SemiBold a line of it was the darker of the
  two: by 2.6% at Black, on bars of 170 units beside the upright's 118,
  every counter of the cursive the tighter for it. The cursive e's top is
  that bar and its diagonal alone gives for its eye.
- Cyrillic widths, read on eighteen families that have it
  (`tools/script_shares.py`: each letter's advance as a share of the
  Н's). Arris stood inside their range for 48 of the 66 basic letters at
  Regular; Л Д Ж Ф Ш Щ and their small letters stood under it (the Ш 1.23
  of the Н for their 1.29 to 1.50: the three-stem letters had the m's
  fault before it was widened) and keep their drawings in wider bodies
  (`cyrillic.EL_BODY` and the rest). 57 of 66 now. Left: и й И Й, which
  are the N's width, 18% over the Н's at Bold and 25% at Black where no
  family goes past 5% (the Latin N the same against the H: its diagonal
  holds one slope and the letter widens for it), and у У, the Latin y's
  drawing, heavier than any family's.
- The letters built on the 3. The Ze stands on the height's bar, as the Э,
  the Є and the Ҙ: thinned under the squint, which gives all or nothing,
  its three bars stood at seven tenths of the others' from Bold and its
  waist came to a point (the owner, of the italic's at 850: "The middle
  thing just looks so crappy here. It's super thin"). Its small capital
  and the small Ҙ keep the squint, their bays having no room without it.
  The ezh and the Abkhasian dze thin their bars for the wedge under their
  diagonal (`figures.wedge_bars`): in the italic the small ezh's two bars
  met at Black and the diagonal's end stood out of the join in teeth.
- Outlines. A stroke's outline that runs out and straight back loses the
  spike (`geom._despike`: a notch in the Black a's counter); rings and
  their points come out in one order whatever the float noise (the Mono
  Bold ø was drawn two ways).

The six causes:

- (Arris Mono's ladder now; Arris's is the one above.) Black draws a stem
  of 158 units, where it drew 175, and every weight
  past the Regular is rescaled to it: each adds to the Regular's stem four
  fifths of what it added (`instances.STEMS`: Medium 102, SemiBold 114,
  Bold 130, ExtraBold 144, Black 158, for 105, 120, 140, 158 and 175). At
  175, in the widths the letters now have past the Regular (next), the
  n's counter was narrower than its stems, 164 units, and this round's
  repairs gathered there: the j's hook shut, the k's loop all but, the
  f's and the t's crossing a knot, a dot a speck. At 158 the counter is
  184 units, and at every weight of Arris it is wider than the stems
  beside it (the owner, 2026-11-11, to dropping that Black and making the
  ExtraBold the heaviest: "we should do that but we need to rescale
  everything after regular").

  Nothing is drawn that was not. Black is the ExtraBold of before, Bold
  the 650 the f's and the t's crossing was chosen at, and so each weight:
  every glyph of each was compared with the drawing the old ladder has at
  its stem, upright, italic and Mono. A rule of the engine that names a
  weight (the measured optics' ends, the weight a cut's forms are chosen
  at, the weights a heavier one is held against) still names the old
  ones, whose stems the new have (`instances.drawn`, `WATCH_STEMS`). In
  the notes below, written before this one, Black and the weights given
  by number are those: Arris's Black is their 800, its Bold their 650.
  Stem to cap height is now 0.18 at Bold and 0.22 at Black (measured
  neutral faces' Bold 0.23, chamfered ones' 0.20:
  `docs/research/reference-fonts.md`): a Bold lighter than most.

  Arris Mono takes the same weights (its Bold 130 units). Arris Watch
  and the watch's end of the variable font keep the watch's own (the
  owner: "Watch cut keeps its weights"): its SemiBold is the watch's
  figures pixel for pixel, as before, and at one name it is heavier than
  Arris, 5% at SemiBold and 11% at Black; along the watch axis the
  variable font goes from one stem to the other. A positive grade fades
  out to a cut's own Black.

  Between the two ladders the watch axis is a slope, not a step. Along it
  the stem goes straight from Arris's to the watch's, and everything a
  rule reads off the stem goes one way with it: what of the stem is past
  the Regular, the white the letters give, their bodies, the r's share of
  the H (the owner: "we treat that as a gradient that you can go across").
  The f's and the t's rule has a threshold, and read on Arris's share of
  the stem it came on somewhere along the axis, later the heavier the
  weight: at Black the stub was Arris's half way to the watch's drawing
  and the watch's two thirds of the way, and shrank three units before it
  grew. Between Arris and the watch's drawing it is now as far from the
  one as from the other (`lower.between`), as the variable font carries
  it; at either end it is what it was.

  The grade is held to the same (the owner: "we have looked at the watch
  axis but what about the other one?"). Along it, from -100 to 100 at
  each weight from Light to Black, at Arris's end, at the watch's and
  half way between, the stem never thins for a heavier grade, what a rule
  reads as the weight is the ungraded weight's, the f's stub by its stem
  and the r's share run one way, and no advance moves
  (`tests/test_grade_advance.py`); scanned in twenty steps on 78 letters,
  figures and signs, upright, italic and in the watch's drawing, no
  advance moves and none fails to draw. The scan found two faults, both
  mended. A narrow letter thickens outward from its middle in the body
  its drawing has at the grade, and that body was read off the upright's
  drawing: the cursive l, whose body gives another share from ExtraBold,
  stood 27 units to the right of its ungraded self at any grade at Black,
  in the same advance (`font._place_drawn` reads the drawing it has). And
  the a at Black broke its bowl's left corners 55 units for 131 at grade
  80 and 100 and not at 85 or 90: its foot is cut along its bar's own
  edge, the cut's end and the corner before it are one point to the last
  bit, and which side of the other each fell on decided whether the
  stroke's outline crossed itself; when it did, the stroke was taken for
  one whose bowls do not fit and they were shrunk to whatever size
  passed. Two points of a stroke's side that are one are one edge the
  less (`geom.SAME`). The jumps that remain along the grade are the at
  sign's and the dollar's, as before the rescale.

  With it the engine knows a font's own parameters at any weight
  (`draw._cut`); until now only at one round to a thousandth, and a rule
  that searches along the weights (an opening held from where it first
  falls short) read the drawings between as a derived set's, small
  capitals', which are filled otherwise. It moves the cursive e's eye,
  and with it the thirty letters built on that e, by a tenth of a unit of
  advance at the heaviest weights, and nothing else.

- Under each arch of the cursive m the counter has one top, the same in
  both, at every weight (the owner, 2026-11-11: "some funky stuff going on
  under the loops ... This was a problem before ... if we have some
  consistency there that'd be really good"). An arch leaves its stem by a
  branch, three modules under the arch in the italic, and in the m's
  narrow counters the branch has little room: 0.8 of an edge break showed
  under the arch at SemiBold, under a tenth at Bold, and from ExtraBold it
  lay inside the arch, the white beside it running up into the arch in a
  pocket. And the first arch's corner, cut deeper than the bar is thick,
  took a wedge out of the middle stem under the second arch, so the
  pocket there was another shape. The upright has had the rule since
  2.001's first round: nothing of a shoulder is drawn smaller than an
  edge break. The italic has it now (`lower.shoulder`): a branch that
  would show under a break below its arch is cut along the arch's
  underside, the counter's top the arch's alone; and the cursive m's
  middle stem stands up to its own arch, as the upright m's does. The
  Cyrillic т, the same letter, with it. The n and the h, with more room,
  keep their branch to Bold (1.7 breaks under the arch there) and take
  the rule from ExtraBold, where the upright n loses its step too.
  In Arris Mono's cell the m's arches run out of room to rise: from
  SemiBold upright, from Medium in the italic, which draws the upright's
  m in a narrower body so that its slanted ink fits the cell. With no
  room the second arch began square on the stem's centre, and the notch
  the arches meet in was what the corner rule made of that: it shrank
  with the weight to 36 units at Medium and stood at 48 again from
  SemiBold (Mono Narrow: 27 at SemiBold, 48 at Bold), with an upright
  step in one side where the italic first ran out of room. The italic
  also had the pocket under its second arch at Regular and Retina, and at
  Bold its middle stem stopped 0.9 of a unit under its arch (the italic's
  horizontals are cos(slant) thinner than their name) and the second
  counter bit into it. An arch that joins another keeps its cut at every
  weight, set where the notch it leaves is an edge break deep
  (`lower.notch_meet`: nothing of a shoulder is drawn smaller than a
  break), and the stem stands to the underside as it is drawn
  (`lower.bar_half`). In all four Mono cuts the m is joined one way from
  Light to Bold: two counters of one shape, and one V over the middle
  stem that shrinks with the weight to a break and stays there (Mono: 81,
  54, 45, 36, 28, 32 units from Light to Bold).
- The beak of the a, the e and the s keeps its bay open (the owner,
  2026-11-11: "a weird optical effect ... with the hooks ... the a's upper
  storey, the way it meets it ... at the bolder weights. If I were to
  zoom out ... where it meets the bottom storey or where it does not
  meet"). Each ended in the c's beak at every weight, and the white
  between the beak's end and the bar it turns toward ran out as the bars
  grew: on the a 90 units at Regular, 57 at Bold, 46 at ExtraBold, 37 at
  Black, 0.23 of a stem, a slit as long as the beak is wide. Measured the
  same way on 339 fonts of 60 families from Regular up (the least width
  of the passage into each bay, by the n's stem), the families of
  Arris's boldness keep 0.41 of a stem at its ExtraBold and 0.36 at its
  Black, and none under 0.24; Arris stood below every one of them at
  Black. A beak that turns into a bay now keeps 0.6 of the least white
  off the next bar, 0.36 of a stem from Bold (`lower.beak_in`), its
  corner cut that much shorter: the gap is 57 units at Bold, 52 at
  ExtraBold, 57 at Black. Bold and lighter are as they were; æ, œ, ә and
  the accented letters take the rule with their letters. The c, with its
  whole mouth for room, keeps its beak.
- The italic's hooks keep their white too, by another way. A capital's
  beak keeps a flank a break and a quarter longer in the italic than
  upright, which its corners need to be curved, and at the heavy weights
  it closed on what it turns toward: the S's stood 29 units off its spine
  at Black, 0.18 of a stem, for the upright's 78; the beaks of З, Э and Є
  came down beside their bar's end, 37 units off it; ε, a letter of the
  x-height with a capital's beaks, held 12 units between its two; Ә and Ҽ
  0.19 of a stem. Shortened as the a's is, to what the white wanted, the
  beaks lost their curves at ExtraBold and Black and kept them below. So
  the beak stays and what it turns toward gives. The S's bars thin, as
  the 3's and the 5's do, no further than leaves the beak's white
  (`figures.bay_stack`: by 2% at ExtraBold and a fifth at Black, in the
  italic; upright Arris not at all), and Ә's and Ҽ's with it. A bar's end
  steps back from a beak that passes it (`figures.off_the_beak`: З, Э, Є
  and their small capitals, in the italic; upright their corners are
  broken and stand clear). The question mark's bars thin as the S's do. ε takes the small capital's beak in the
  italic, the lowercase c's, as the italic з it mirrors has. The curved
  corners of all of them are the ones they had, at every weight. The
  capital ẞ's foot, which ended on the third module 39 units from its
  stem at Black, keeps a beak's white off it.
- The at sign's whites give way a gap at a time. Four uprights cross it
  and four bars stack up it, and where one white ran short the whole row
  went even at once: at Medium the inner a stood 75 units higher in its
  ring than at Regular or SemiBold, and along the grade the sign changed
  by a hundred squares of an edge break in one step of a twentieth
  (found going along the grade axis). A gap that is short now takes what
  it lacks from the others, by their shares of what they have over
  (`punct.spread`), and the row stands evenly only where there is no more
  room than that. The dollar's changes along the grade are its form's,
  the stem through the S or in stubs, which the variable font switches
  as a glyph; they are left.
- A sign that could not be drawn at one width while its Mono body was
  being found stopped the build (℃ in Arris Mono Narrow SemiBold: its C,
  tried 59 units wide with a stem of 108, folded on itself and the union
  of its strokes raised). `geom.ink` mends such an outline before the
  union, and the fit goes on to a body it can be drawn in.
- The variable italic's build stopped on the ǎ. To find hairlines of
  white the ink is closed by a share of the chamfer (`geom._fill_slits`);
  two parts standing just nearer than twice that share are bridged at a
  point, and the closed outline crosses itself there. The italic ǎ at
  850, grade 100, on the watch's ladder has its caron 29 units over the
  letter with a share of 15, and drawn without the jog closing, as the
  variable font tries a glyph it cannot interpolate well, the measure of
  its white raised. The fold is taken out and the white measured as any
  other. No drawing the fonts carry changes: only one that could not be
  made.
- Two letters in one cell (ǆ ǉ ǌ ǳ and their capitals, in Arris Mono)
  are drawn small, at the size where their bodies fit side by side. The
  size was taken from the upright's bodies, and the italic draws its
  cursive l and j, twice as wide as the upright's since those were
  narrowed: in Arris Mono Italic the ǉ ran out of its cell on both sides
  (30 and 38 units at Light, 3 at Regular). And nothing kept the first
  letter's tail off the second: the ǌ's n ran into its j's hook, the ǆ's
  and ǳ's d into their z. The size is now the bodies' as drawn, and the
  two inks stand half a sidebearing apart, as the proportional digraph's
  do (`latin_plus._digraph`). The upright Mono digraphs are unchanged to
  the unit.
- A sign of bars keeps its share of the line. The dashes, the underscore,
  the plus, the minus and the equals were measured as the letters are, in
  stems and modules of white: the white widened toward Thin, and past the
  Regular gave way to stems they have not got, so as the letters grew the
  signs shrank. Against the H's advance the hyphen stood 1.24 of its
  Regular's share at Thin and 0.60 of it at Black, a square of ink
  between its letters; the en and the em dash the same; the plus and the
  equals 1.12 and 0.81, the plus at Black four stubs. In sixty other
  families each keeps its share from Thin to Black (1.00 or 1.01 of the
  Regular's at the median at every weight; none over 1.17 at Thin or
  under 0.83 at Bold). Their modules are the length of their bars: at
  every weight the body keeps the share of the H's body it has at the
  Regular (`letterframe.kept_width`), in the watch's own drawing too.
  Every operator stands in the plus's body again: the ones that kept the
  watch's own white were a body of their own past the Regular (52 units
  wider than the equals at Black), and a sign drawn with lighter strokes
  to keep its whites took its body from those strokes (the plus and the <
  54 units narrower than the equals). In Arris Mono, whose signs are
  drawn to their cell, nothing moves.
- The dashes are as long as other families'. At six, nine and sixteen
  modules the hyphen stood 0.81 of the H's advance, the en dash 1.10 and
  the em dash 1.77, and the underscore, nine modules too, 1.10: of sixty
  families the en dash, the em dash and the underscore were longer than
  all but two or three, the hyphen than all but three (their middle ones
  0.60, 0.79, 1.23 and 0.75). They are four, six, ten and a half and five
  and a half modules (`punct.HYPHEN` and the names beside it): 0.62, 0.81,
  1.24 and 0.76 at the Regular, and within 0.07 of the families' at every
  weight. The double low line and the overline are the underscore's
  length. Arris Mono's are its cell's, as they were.
- The ≤ and the ≥ stand between the baseline and the cap height at every
  weight. The <'s own chevron over a bar, the equals' white between: at
  the Regular the pair fills the cap height to 38 units, and bolder every
  part of it grew, 805 units tall at SemiBold and 997 at Black, 150 under
  the baseline and 127 over the capitals. The white gives first, to the
  least white a counter keeps, and then the chevron is drawn as large as
  the height leaves, its bar as wide. The ≠'s slash passes its bars by a
  module: four modules each way from the axis took it 98 units past the
  Regular's bars and left it 66 inside Black's, two bars and a tick.
- The Greek Ξ stands in the Σ's body. Three bars and no stem, it was nine
  modules of white: 1.05 of the H's advance at Light, 0.97 at Regular and
  0.55 at Black, where it was three stubs. Other families' Ξ is 0.85 of
  their H at Regular and at Bold, a little over their Σ; Arris's is 0.90
  at every weight. The rest of the Greek was read against twenty-one
  families the way the Cyrillic was against eighteen
  (`tools/script_shares.py`, which reads either now): forty-five of
  forty-nine letters stood in their range at Regular and forty-three at
  Bold. The π was the narrowest of them all, 0.98 of its n's advance for
  their least 1.01 and their middle one 1.08: its legs stand a module
  further apart, as far as the n's stems, in ten modules for nine (1.08).
  With it, the Ξ and the N's width (the next note) forty-six stand in
  range at both weights; what stands outside is the Latin letter it
  shares (Α Κ Μ, the ν's walls) or a bowl's ink measured against the n
  (φ).
- The N keeps its share of the H. Its diagonal runs at 2:1 between its
  stems, and with its joins held a stroke from the cap and the baseline
  the stems and the diagonal each added their whole growth to the width:
  against the H's advance the N stood 1.06 at Regular, 1.18 at Bold and
  1.25 at Black, and the small и the same against its н (1.06, 1.16,
  1.23). Sixty-eight families' N stands 1.01 to 1.02 of their H at every
  weight (the widest 1.17), eighteen families' и 1.00 to 1.01 of their н
  (the widest 1.05). Past the Regular the body keeps the share of the H's
  it has there (`caps.n_width`: 1.07 of the advance from Medium to Black)
  and the joins deepen instead, as a heavy N's do in every face: the
  diagonal and the stem are one block to a third of the height at Black.
  No counter is under the least white where it opens: at Black the N's
  open 305 units across and the small и's 227. With it go И Й и й, the
  Greek Ν, the
  accented N's, № ₦ Ɲ. The Regular and the lighter weights are as they
  were; the watch's own drawing keeps its master's N (ten modules to the
  H's nine) and Arris Mono its cell's.
- One font from one source. A reference that others are measured by is
  drawn once and kept: a height's overshoot from its o, its bar from the
  5, the hooks' lines from the e, a glyph's Regular, the weight a Mono
  letter's counters shut at. It was drawn as a part of whichever glyph
  asked for it first, and in Arris Mono a part of another glyph is not
  fitted to the cell while a glyph of its own is: in Mono Italic the
  x-height's overshoot was 1.50 units at Bold where a plain letter had
  been drawn first and 1.09 where an accented letter's base had. The
  build shares its glyphs out among workers, so the same source gave two
  fonts: about a hundred accented letters and the tabular figures of
  Mono Bold Italic differed from one run to the next, by under half a
  unit. A reference is now drawn as a glyph of its own, whoever asks
  (`draw._as_own`), and a check draws in several orders, each in a
  process of its own.
- An accent takes half of what its letter gains. Accents were drawn with
  their letter's own strokes at a size that grew with them: at Black an
  acute carried 1.48 times the ink other families give it for its letter
  and stood 1.35 times as tall, a circumflex 1.88, a caron 1.99, a tilde
  1.63, and a dieresis's dots stood 160 units apart for the Regular's 72
  (the owner: "all bloated and ugly at black"; of a first trial, "They
  are still too far apart"). Held at the Regular's weight outright they
  were hairlines on a Black letter, four tenths of its stem ("It looks
  wrong. Can we look at what other heavy or black weights look like on
  other languages and try to figure out what we can do better?"). Read
  off fifty-nine families at Regular and at their heaviest weight, each
  mark's thickest stroke over its letter's stem: an accent's is 0.76 to
  0.86 of the stem at Regular and 0.62 to 0.71 at the heaviest, half of
  what the stem gains between the two (0.49 to 0.63 at the median, accent
  by accent); the white between it and its letter closes a little, and a
  dieresis's dots thicken without drifting apart. Past its cut's Regular
  a mark's strokes take half of the letter's gain (`marks.MARK_GAIN`,
  `marks.mark_params`), and its corner breaks, its size and its whites
  stay the Regular's: 0.62 to 0.66 of the stem at Black, the dots of ë as
  far apart as at Regular. Every accent over a letter and under one, the
  apostrophe of ď ľ ť, the Greek tonos and its capitals' room for it, the
  accents alone (´ ` ˆ ¨ ˜ ˇ) and the combining marks. To the Regular
  nothing moves. A letter's own dot (i, j) is its letter's. In Arris Mono
  the apostrophe of ď ľ ť is its letter's too: the cell has no room for
  white between them, and the two are drawn as one.
- The cedilla is a flat tab. It was a hook, a neck down and a foot
  turning left, and at Black it stood 0.92 of the stem thick and 0.62 of
  its letter wide where those families have 0.68 and 0.48: a second foot
  under the letter. After Tomorrow's (the owner: "the cedilla under the
  c ... just turns into a little flat tab"; of the tab at a third, two
  thirds and the whole of the letter's weight, "F. Definitely"): a short
  stroke leaning two down for one across, its top in the letter, cut
  level underneath, two modules deep and as wide as the letter's stem at
  every weight (`marks.cedilla`); 0.46 of the c's width at Black. Ç ç Ş ş
  and their kin, the ¸ alone and the combining cedilla, one drawing from
  Thin to Black.
- The ogonek is a small hook on a third of its letter's gain
  (`marks.HANG_GAIN`; the horn the same): 0.67 of the stem and 0.46 of
  its letter's width at Black, for the families' 0.71 and 0.45. Its foot
  is 15 units longer at the Regular and hangs lower as its notch would
  close, as the cedilla's did. In the italic it stays six tenths of a
  stem, the most it can be before it changes the letter it hangs from (at
  seven tenths the Į's stem was drawn another way at the Regular); the ˛
  alone was a whole stem there and matches now. Its join is finished with
  its letter's ink under it, so nothing steps where it stops being the
  letter's own stroke. (Finished with the letter stamped in a second time
  under it, the italic ą lost the curve of its bowl's upper left corner
  at Bold and ExtraBold; only the mark and the fills of its join are
  stamped in, and a check holds the ą to the a above the baseline.)
- The ring is an octagon, after Tomorrow's ("Do Tomorrow because it's
  better"). It was a square on four bowl corners, whose diagonals are as
  thick as the alphabet's and thicker than the ring's sides: the counter
  came out a diamond and the outside all but square, a block with a
  pinhole at Black. Eight sides of one thickness, a regular octagon
  inside and out (`marks.ring`), at every weight; its size as before.
- A mark stamped into a heavier letter keeps the corners it was finished
  with (`Glyph.outline`, `finished`). A part drawn at other parameters
  than its host's was finished a second time on the host's breaks, which
  a level or 45-degree stroke passes unchanged; a corner cut where a
  steep edge meets a level one (the tab's) was cut again, half as deep
  again, and the ¸ changed by 1,700 square units between weights 400 and
  401.
- The dollar with stubs for a stem is drawn in its weight's strokes.
  Found reading every symbol at four weights against other families
  (thirty at their heaviest: the dollar's thickest stroke 0.86 to 1.45 of
  the H's stem, Arris 0.80). From 690 the stem stops running through the
  S, and the S that is left has two bays, not the four counters the stem
  cut; the rules that keep a symbol's white went on measuring it against
  the Regular's four, could not find them, and lightened it as far as
  they go: bars of 106 units at Bold on an S of 133, 96 at Black on 160,
  28% of its ink gone between 680 and 690. The variable font, which
  carries the two forms as two glyphs, never did this, so the static
  fonts and the variable font disagreed. A second form is now a glyph of
  its own in the engine too (`draw._second_spec`), measured against its
  own Regular by every rule: bars of 133 at Bold and 170 at Black, and
  its body grows with the S's again (an advance of 713 units at Black
  for 654). The ¢ with stubs gains a twentieth of its ink at Bold and
  Black the same way. Arris Watch's and Arris Mono's are unchanged (Mono
  keeps the stem through at every weight).
- Signs that outgrew the capitals, from the same reading (the owner: "I
  agree with it"):
  - The equals and every sign stacked from bars. The white between the
    bars was 1.6 bars at every weight, 272 units at Black: the = stood
    from 0.07 to 0.93 of the cap height there (thirty families' heaviest
    0.11 to 0.81 at the outside), the ≡ and the ≈ past the capitals both
    ways. In 397 fonts read by their boldness the white stands 1.72 bars
    at Arris Regular's, 0.86 at its Bold's, 0.62 at its Black's: past
    the Regular it gives a third of what the stem gains
    (`punct.eq_white`). The = stands 0.20 to 0.80 at Black.
  - The tilde signs. Two of the ~ itself with the whole white between
    their boxes stood 0.74 of the cap height tall at Regular and 1.15 at
    Black. A stacked tilde rises six tenths of its stroke, two of them
    stand as two bars do, a tilde over bars stays in the capitals, and
    all stand in the operators' body (`operators.stack`): the ≈ 0.46 of
    the cap height tall at Regular, 0.74 at Black.
  - The signs of dots. ÷ ∶ ∷ ∴ ∵ were set by the ellipsis's step and grew
    with their dots, from under the baseline to over the capitals at
    Black; each is as tall as the plus (`operators.dot_reach`), the
    division sign's dots smaller where the weight's would leave no white
    beside the bar.
  - The daggers. The bar went down the stem as the weight rose, to keep
    two stems of stem over it, and crossed at 0.39 of the cap height at
    Black: a plus, and the double dagger's bars one blob. It crosses at
    0.71 to the Bold and 0.66 at Black (`punct.dagger_bar`), the body
    0.69 to 0.82 of the H's (0.96 at Black).
  - The radical. Its tick was two modules long and gone into its own
    stroke from Bold: a slash under a bar. It starts at 0.45 of the
    sign's height, at the steep 2:1 (368 fonts: 0.50); ∛ ∜ with it, their
    tick as high as leaves the index room.
- Small signs that grew with the stem, from the same reading. Of the
  H's ink across, at Black, against twenty-one families' heaviest: the
  “ 1.16 (theirs 0.77, 0.91 at the outside), the bullet 0.79 (0.51,
  0.77), the brace 1.04 (0.56, 0.71), the bracket 0.66 (0.45, 0.54), the
  multiplication sign 0.95 (0.78, 0.93). Past the Regular a quotation
  mark's dot and the bullet take half of what the weight's would gain,
  as an accent does (`punct.quote_dot`, `bullet_width`): “ ” „ ‘ ’ ‚ 0.84
  and 0.36 at Black, the bullet 0.57. A bracket's arm stands out a
  little over half a stem past its spine at least (it was a whole one):
  0.51. The brace's arm stands out as the bracket's, its point is as
  deep as the Regular's and half the stem's gain, and what of the point
  would stand out further than the Regular's is cut off flat
  (`punct._brace_cut`): 0.62, and the engine draws it a fifth lighter
  at Black to keep its bays, as it does the parenthesis. The
  multiplication sign's arms ran corner to corner of the plus's square,
  root two as long as the plus's: 0.85 of the square across at every
  weight (0.81 of the H). The comma and the semicolon are as they were.
- Signs that outgrew their line or lost their form toward Black, from
  the same reading:
  - Struck arrows. A negation is held at the Regular's weight past it;
    its reach past the shafts and the room the arrow makes for it are
    now the Regular's too (`arrows.strike_at`). Of the H's advance at
    Regular, Bold and Black: ↛ 1.53, 1.77, 1.98 (was 1.53, 2.05, 2.49),
    ↮ 1.71, 2.00, 2.32 (2.27, 2.80), ⇏ 1.63, 1.71, 1.70 (1.89, 1.96);
    the plain arrow goes 1.18, 1.18, 1.40.
  - Wavy and zigzag arrows. The whites in a wave or a tooth, the wave's
    flats and the lead to the head are measured in the Regular's stem
    past it (`arrows.pattern_stem`): ↝ 1.30, 1.37, 1.39 (was 1.54,
    1.64), ⇝ 1.52, 1.67, 1.73 (1.82, 1.94), ↭ 1.57, 1.63, 1.73 (1.80,
    1.98).
  - The interrobang's exclamation stroke is added to the question mark:
    past the Regular it holds the Regular's weight, laid over
    (`draw.lay_bar`), running on down into the question mark's own stem
    and, where that stem has gone, standing on the end of the bowl's
    return. At the weight's own it filled the
    bowl's left half by Bold, the whole mark was lightened to 0.8 to
    keep the counter that was left, and it read as a P.
  - ⁝ ⁞ keep 0.55 of the Regular's stem between their dots past it, and
    a dot smaller than the period's is broken in proportion
    (`genpunct.column_dot`): four dots are 143 units at Bold and at
    Black, where they were 119 and 98, and diamonds at Black.
  - The Tironian et is a bar on the x-height turning down at its right
    end into a stem to the descender, as in Inter, DejaVu and Noto. It
    was a T: its bar ran on past the stem and the stem stopped on the
    line.
  - The watch, the keyboard, the alarm clock, the stopwatch, the timer
    and the two erase keys are the Regular's drawing at every heavier
    weight (`technical.picture`), as other families draw one picture for
    every weight. Their whites are the least a drawing may have at the
    Regular, so every unit a stroke gained past it went to the picture's
    size: at Black the watch stood 1.68 of the cap height tall for 1.25,
    the keyboard 1.48 for 0.90 and 2.36 of the H's advance for 1.62, the
    alarm clock 1.52 for 0.95. The white rule reads a picture by the
    strokes it is drawn in (`draw._heaviest_stroke`).
  - ∬ ∭: a hook's end keeps the least white off the next integral's
    stem (`operators.int_step`; the step left the beak's own half out:
    22 units at Regular, 50 at Black), and the group is drawn as a stack
    of parts, lighter toward Black. ∬ 1.43, 1.58, 1.63 of the H's
    advance (was 1.38, 1.64, 1.82), ∭ 1.94, 2.18, 2.28 (1.83, 2.24,
    2.52). In the monospaced cell they are as they were.
- Currency signs and the ellipsis, from the same reading (of the H's
  ink across, Regular to Black):
  - The pound and the lira stand in the E's body
    (`letterframe.letter_width`: a letter with one stem makes room for
    its arms as they thicken). On the stem's growth alone they went 0.95
    to 0.74, the narrowest of twenty-one families at Black. The tenge
    and the tugrik stand in the T's (they went 1.21 to 0.87, wider than
    any family at Regular and narrower than all but one at Black).
  - A bar's reach past the letter it crosses is the Regular's past it
    (`currency.bar_out`), as the bar itself is: at 0.9 of the weight's
    own stem a bar 79 units thick stood 180 out at Black. ₦ 1.40 to 1.35
    (was 1.68), ₴ 1.32 to 1.27 (1.59), ₩ 1.75 to 1.73 (2.06), ₽ 1.16 to
    1.14 (1.30), ₣ 1.11 to 1.07 (1.24), € 1.17 to 1.10 (1.27), and ₱ ₭ ₳
    with them. The yen's bars, which cross a stem with room either side,
    keep the weight's own reach (`currency.bar_own`).
  - The sheqel's four stems are a stack of parts, lighter toward Black,
    a module and a half of white between them at every weight: 1.24,
    1.40 at Bold, 1.44 at Black (was 1.71, 2.06; seven families'
    heaviest 1.36, none over 1.55).
  - The bitcoin and the colón stand in their letters' bodies and the
    Turkish lira in a two-stem letter's (they widened with the stem for
    strokes that are now the Regular's: 1.00 to 1.18). The cedi's stroke
    runs through the middle of its counter, in the C's body and 0.7 of a
    unit more for every unit of stem past the Regular, so it keeps the
    least white off the C's stem and beaks at Black: 1.00 to 1.13 (was
    1.27). The currency sign is larger: 0.96 to 0.88 (0.70 at Regular,
    under all of nineteen families).
  - The ellipsis's dots stand the Regular's white apart past it
    (`punct.dot_step`): 0.95, 1.20 at Bold, 1.35 at Black (was 1.48,
    1.78; twenty-one families' heaviest 1.29, none over 1.62), and ⋮ ⋯ ⋰
    ⋱ with it (⋮ stood from a quarter of the cap height under the line
    to a quarter over the capitals at Black).
  - Arris Mono's ellipsis is drawn for its cell (`punct.ellipsis_dot`)
    and stands on the baseline at every weight. Drawn with the period's
    dots and fitted to the cell, it was drawn smaller about the math
    axis from Medium up and left the line: 24 units over it at Medium,
    59 at SemiBold, 89 at Bold (since 1.015).
- The at sign is one line round an a, after Tektur's (the owner: "our at
  symbol and the ligatures involved with that symbol should look a little
  bit more like [Tektur's] at symbol"): from its foot, open at the right,
  along the bottom, up the left side, over the top and down the right
  side, which is the a's stem, the a's bowl hanging on it (`punct.at`).
  Three uprights cross it where four did, in a body a module narrower,
  and its foot stands a fifth of the cap height under the baseline, as
  most families' does. It was an a in a ring open at its foot, on the
  baseline. One drawing for every cut: Arris and its italic, Arris Mono
  and Mono Narrow and their italics, and the `~@` ligature, whose tilde
  runs over the sign's top and down into the a.
- The index of ∛ and ∜ is drawn as the small figure it is and left as
  drawn (`operators._root`), its stem at most 2.2 of its own module
  (`ROOT_HEFT`). It was finished a second time on the radical's breaks,
  which closed the step in the 4's diagonal: from Bold the diagonal ran
  up past the stem's top a few units off it, and in the italic at Bold
  and ExtraBold the outline crossed itself; and at Black its stem was 3.3
  of its module, a smudge. Found by scanning every sign changed in this
  round in all seven cuts (3,939 drawings; nothing else faulted).
- Arris Mono Narrow, read through after these changes (the owner:
  "sometimes it will break"). Its six fonts built and checked whole:
  - Bold Italic's ą and Ą carried a scrap of the ogonek's join, three
    units by four, as a contour of its own across their outline (new
    with the ogonek's join: `marks.JOIN_FILL`).
  - The forward slash of Arris Mono Italic and Mono Narrow Italic was
    drawn 0.8 and 0.7 of its height with half and a third of its ink,
    and the // /* */ of a comment with it (since 1.015): leaned again
    by the slant it did not fit its cell and was drawn smaller until it
    did. It leans as the upright's does (`punct.slash_lean`).
  - A sign fitted into the cell was fitted to the narrow letters' body,
    468 units, where Arris Mono fits it to 540: 143 glyphs of Mono
    Narrow Italic stood smaller than their uprights (the ≤ 0.78 as tall
    with 0.6 of its ink, the × 0.82 and 0.68). They are fitted to Arris
    Mono's body (`symkit.sign_room`) and stand as they do in Arris Mono
    Italic.
- The cursive e's eye is the upright e's in little (the owner: "There's
  gotta be a way to make the italic e black have a bigger hole"). Its bar
  rises at 45 degrees and stands 1.4 of its own thickness tall on the
  back, 182 units at Black where the upright's level bar is 104, and the
  eye, the triangle over it, had 0.56 of the upright e's area at the
  Regular, 0.39 at Bold and 0.24 at Black: 3,000 square units, 73 a side,
  beside a stem of 200. It now keeps 0.55 of the upright's from the
  Regular to Black (`italic_forms.EYE_OF_UPRIGHT`): 6,800 square units at
  Black, 2.3 times what it was, and 8,800 at Bold for 6,200.
  - The head reaches to the right, by 7 units at Medium, 21 at Bold and
    37 at Black, and the bar, which runs into its corner, leaves the back
    as much lower (`_e_strokes`, ``reach``). Both legs of the eye grow by
    the reach; the top, the bar, the back and the foot are as thick as
    they were, and the advance is what it was. The mouth gives what the
    eye gains (the channel under the bar, 110 units across at Black, is
    84), and the reach stops where the eye's inscribed circle would be as
    wide as the channel.
  - Nothing moves at the Regular or lighter, nor in Arris Mono Italic and
    Mono Narrow Italic, whose e, in its cell, has an eye the upright's
    size.
  - The æ's eye is the e's at every weight. At Black it had shut, the
    rule that keeps it read the smallest counter left, the a's bowl, and
    stood by, and the eye came back at 1,650 square units by the topology
    lock lightening the whole letter. An opening that holds a counter's
    area now reads none where its own measure finds the counter shut
    (`draw._opened`).
  - Read every ten units of weight from 400 to 900, at the corners of
    grade and watch, and in ℯ: a clean outline everywhere. Only Arris
    Italic from Medium up moves, and in it only e, æ, ℯ, œ and what is
    stamped from them (é ę ё …).
  - A trial variable italic of e, æ and ℯ: the small faults of the
    outline across the design space fall (2,888 places to 435 on the e,
    3,936 to 1,526 on the æ) and the mean difference from the drawings
    is what it was (worst 6.9 units for 7.3), but 19 places stand over 3
    units where 4 did, and the æ has one point 68 units off its drawing
    at ExtraBold, halfway along the watch axis: new, and not yet looked
    into.
- Every glyph along every cut, character by character (the owner: "go
  through character by character and try different weights and different
  combinations and try to fix them"). Each glyph drawn every 50 units of
  weight from 100 to 900 upright and italic, at grade ±100 at Thin,
  Regular, Bold and Black, and at the six weights of the four monospaced
  cuts (175,000 drawings), and read for faults, pointed ends, pieces and
  counters that come and go between neighbouring weights, outlines and
  advances that jump from one weight to the next, and counters closing.
  Fixed so far:
  - The ogonek (ą ę į ų ǫ ǭ Ą Ę Į Ų Ǫ Ǭ): its joined fills, cut a hair
    clear of the letter and the hook, lay beside them and met them at a
    point, a ring of their own, at every weight in ę ǫ Ę Ų and from Medium
    in į ą ų Ą Į; at 450 one was a diamond off the stem's side. They are
    grown back over the hair, and only a fill at the join is kept (above
    it was the letter finished again, a sliver up the Į's whole stem at
    600, a wedge that leaned the Ą's right leg at Bold).
  - The brace's point is cut, just past the Regular, from where the
    Regular's stands, its tip cut back by its break, an allowance that
    fades out over half a stem's gain (`punct._brace_cut`): read from the
    point's full reach at once, the cut began a unit past the Regular at
    nothing, the tip stood 20 units further out and near sharp, and the
    brace was a fifth of a stem wider at 401 than at 400. At Black it is
    as wide as it was.
  - The Q's tail keeps half a break of white from the counter's left wall:
    from 850 it ran on to the wall and shut off a pinhole under it.
  - ↵ and ⏎ keep their shaft long enough for the head's barb to stand
    half a stem from the leg (`arrows.LArrow`): drawn to the letter's
    width alone, the head grew into the leg at 850 and Black.
  - ϰ keeps its curls at every weight: drawn in one stroke its outline
    crossed itself at the diagonal's foot from 840, and the letter fell
    back to flats without them, 701 units wide at 830 and 517 at 840. Where
    the one stroke fails it is drawn in three, the same path.
  - ť's apostrophe reads the t's stem from its crossbar's top: from a bar's
    thickness over it, the stem stood under the line from 850 and was read
    as none, then at 890 as a sliver of its top, and the apostrophe jumped
    49 units right.
  - The digraphs (Ǆ ǅ ǆ Ǉ ǈ ǉ Ǌ ǋ ǌ Ǳ ǲ ǳ) set each letter at its own
    width, centred in its ungraded body, as a letter alone is set at a
    grade: drawn to the ungraded body with the grade's strokes, the l's and
    the j's feet came to a point at grade -100, at every weight. Their
    second letter's place is measured slanted in the italic (the slant
    carries the j's hook back under the l's foot: ǉ ǌ met from 850, with
    half a break more for the corners the italic curves) and against the
    heaviest grade's strokes as well as the ungraded ones, so grade still
    moves nothing and the white holds at grade 100.
  - ↈ and ↂ in the monospaced cuts: their stems and whites want more
    than the cell (ↈ's seven stems and six whites 1176 units at the
    Regular, the cell 540), and at the weight's own stems the whites came
    to nothing: ↈ was a block from Arris Mono Regular, ↂ from SemiBold. In
    a body that narrow stems, whites, bars and the corners' legs are drawn
    lighter together, in proportion (`numberforms._rings`); Arris and Arris
    Italic, where the body is as wide as they take, draw them as they were.
  - Ҝ ҝ: the short stem through the arm is a stroke added to the K, held
    at the Regular and laid over it as every added stroke is
    (`draw.lay_bar`), and crosses the arm where arm and leg have parted
    enough for it to show a stem and a half of itself under the arm, its
    foot's near corner half its thickness clear of the leg, as much above,
    up to the cap
    height (`cyrillic_ext.Kavertical`). Two modules from K's stem at the
    weight's own thickness, it stood where arm and leg meet: from SemiBold
    a bump on the arm with no white under it, the Ҝ a block at Black and
    the ҝ's stem gone; in Arris Mono a stub on the ҝ's arm at Light and
    Regular. The ҝ from Bold has too little x-height for its arm and a stem
    across it: the stem keeps the white under it and shows above the arm
    only what the x-height leaves.
  - A point where the outline runs back on itself goes with the collinear
    ones before the corners are broken (`geom._ring_rule`): where two edges
    fell exactly on one line the union left a spike of no width along it,
    at one weight and not a tenth either side. The italic ρ ϱ ₯ had one at
    Medium (500), k ķ ǩ at Bold with grade -100, ӌ at 850, its advance 8
    units short for it.
  - The jog closer, moving an edge onto its neighbour's line, could leave a
    wall under a unit between two cuts; the polish now closes those as it
    closes any micro-flat (`geom._unjogged`): the italic Ң Ҷ Ԥ Ҭ Ӌ where the
    descender turns into its tick at Black, ε and έ at 850, the small italic
    3 of ¾ ⅓ ⅔ and the superiors at SemiBold, ↈ ₢ ⎶ in Arris Mono Italic.
  - Έ Ή Ί Ύ in the italic: the italic rounds the capital's top left corner
    out toward its tonos, the more the heavier; they kept 9 units of white
    at the Regular and met from SemiBold. Half a break more between them
    keeps 20 at every weight, the upright's 13 to 19 (`greek._italic_room`).
  - Đ Ð: the bar stops the least white short of the bowl's inside
    (`extra_latin.Dcroat`): in Arris Mono Narrow at Bold, the D drawn
    narrow for its cell, it ran on to the bowl and cut the counter in two;
    at Black in Arris it came 39 units nearer the bowl than that.
  - ℞ (the owner: "the way that it crosses the bottom is not legible at
    deep black"; "the R will retain its stem, while the cross to make the
    X, that part should be thinned out ... move the cross up on the stem
    as it gets bolder"): the R keeps its leg at the weight's own thickness;
    the stroke across it is held at the Regular and laid over it, as every
    stroke added to a letter is, and the crossing climbs the leg as the leg
    grows past the Regular's (`letterlike.RX_CLIMB`), toward the baseline.
    Crossed at the Regular's place by a stroke as heavy as the leg, the x
    filled in from SemiBold and was a boot under the R from ExtraBold.
    Light and Regular are as they were.
  - The question mark kept 0.8 of the weight's stem of white over its dot
    at every weight, 160 units at Black (`punct.dot_gap`), where faces of
    this kind keep a third of a stem (Tomorrow, Barlow, Kanit, Exo 2,
    Oxanium, Inter): the dot came up into the bowl, its stem was gone from
    750, the stroke turned down into its own end as a tail to the right,
    and at Black it was another drawing again (❔ ❓ ‽ ¿ ⁇ ⁈ ⁉ with it).
    The white over a dot is now the Regular's past the Regular, never under
    0.55 of a stem (`punct.DOT_WHITE`: a tenth over the half stroke the
    white rule reads as white, under which the exclamation mark had none
    and was lightened); and the bowl's return rises where the dot comes up
    under it, so a quarter of a stem of the stem shows below it
    (`punct.question_return`), its bars giving way above as the S's do for
    its bays (`figures.bay_stack`, which now reads where a rule of the
    letter's own sets the lower bar). The italic, whose beak hangs two fifths
    deeper, keeps its stem to ExtraBold and at Black ends the stroke flush
    with the return. ! and ¡ keep a tighter gap from Bold (110 units at
    Black for 160). Where a bar leads into the ? in place of its beak (the
    `#?` and `??` ligatures, `punct.question_lead`), the bowl keeps the
    beak's white under the bar's underside, the return coming down for it
    toward the dot; the `??`'s bar comes in where the second ?'s own beak
    ends (it came in 30 to 86 units lower, measured on bars the ? had
    thinned). The programming ligatures are Arris Mono's alone, which goes
    to Bold, and there both keep their bowls open; drawn in Arris's ladder
    for the audit they shut in a pinch in the italic from Bold, and at
    ExtraBold and Black `#?` has no room under the # bar for the bowl's
    white at all.
  - ℚ is the Q drawn with its inner stroke (`letterlike.dsQ`), not the Q
    stamped wider: there its counter ran on under the inner stroke, the
    tail was measured on that and cut back from the wrong wall, and from
    850 its end met the inner stroke and shut a pinhole in the italic; in
    Arris Mono from Bold the two crossed. The tail is now the Q's own,
    measured on the counter the inner stroke leaves, the same as the Q's
    in Arris. In the monospaced cell, where ℚ is no wider than the Q, the
    inner stroke thins toward the floor before the tail gives way (the
    tail is a stub at Mono Bold, as the Q's own is at Black).
  - Ҟ in Arris Mono Narrow Italic: the bar through the stem rises to the
    stem's top and the arm, in the narrow cell, still comes in under it.
    Its end met the arm in a pinch from 500 and crossed it at 550; it now
    stops the least white short of the arm (a module past the stem at the
    least), and where that is not clean either (the italic at Black, the
    arm's root at the bar) runs on into the arm as it did.
  - ⋰ ⋱ in a cell narrower than the step across (Arris Mono and Mono
    Narrow) step across as the cell leaves and up by the dots' own step
    (`operators._diagonal_dots`): stepped up as little as across, their
    dots ran into one in Arris Mono Narrow Italic from 650 (143 units each
    way for dots 182 across).
  - δ in the italic: the italic rounds the bowl's top right corner from
    where its chamfer leaves the top, and at Thin on the heavy grade (85
    to 120) the round took the short flat beside the neck's foot and the
    neck's edge with it, and the outline cut across the counter. The neck
    is settled a few hundredths more upright where that happens
    (`Glyph.settle` on the italic outline); everywhere else it is as it was.
  - ₮'s pair of strokes is settled a unit or two down where the lower
    one's underside, cut flat by the baseline, left an edge of half a unit
    beside the stem's foot in the italic (Black on the heavy grade).
  - ∤ and ∦ are struck by the not-equal sign's stroke turned a quarter,
    rising one for two across (`operators.negate_across`): it meets the
    bars at the angle the not-equal sign's meets its own, and reaches past
    the outer bars as far as an arrow's negation reaches past its shafts.
    Struck at 2:1 as the not-equal sign is, ∦'s stroke ended inside both
    bars at every weight and the sign read as a Cyrillic И; every family
    that has them (Noto Sans Math, DejaVu Sans, FreeSans) crosses both bars
    at a lower angle. In a cell narrower than the sign the stroke's reach
    gives way before the white between the bars does; Arris Mono Italic
    draws ∦ a tenth smaller to keep it in its cell, as it does any sign
    whose ink would lean out. ∦ grows to give the stroke its room (731
    units of advance for 653 at Medium, 872 for 681 at 850); ∤ keeps its
    advance.
  - ⇿'s run between its two open heads is counted clear of the heads'
    backs (`arrows.Spec.depth`): counted from the middle of each back, the
    white between the backs was half a stem from 550 (65 units at Black
    for a stem of 200, 35 in Arris Mono Narrow) and the shaft's two joins
    met in a pinch. It is 1.2 to 1.5 stems now in every cut, and the
    advance grows with it, smoothly, to 1,327 units at Black for 1,038.
    ⇽ ⇾ are as they were.
  - ⌬ is the benzene ring as a chemistry textbook draws it, Kekulé's
    (`technical.benzene`): a regular hexagon standing on a point with a
    bond inside along every other side, as Unicode draws BENZENE RING and
    Noto Sans Math and Symbols and FreeMono do. It is a diagram, not a
    letter: one outline in every font, at every weight, grade and watch,
    upright in the italics and small enough for Mono's cell, so nothing in
    it moves (a test holds every cut to the Regular's to under a unit).
    Drawn before with a ring inside (that is ⏣, which Arris does not have),
    at each weight's strokes and 2:1 slopes, it leaned with the italic and
    its ring was squeezed in the monospaced cells to under its own stroke:
    in Arris Mono Narrow Italic the counter shut at 450 and was a dot at
    500.
  - ⌛ ⏳ in a cell narrower than the glass (Arris Mono and Mono Narrow)
    keep its height and run their sides steeper, to 4:1
    (`technical._hourglass`); where even that does not fit, the neck's
    white narrows (to half), then the strokes lighten together (to 0.75),
    and only past that do the sides shorten. Kept at 2:1 and shortened,
    the sides were a third of the glass's height in Arris Mono Narrow at
    Bold, the white a third of the way up as narrow as at the waist, and
    the hourglass read as an I between two bars; ⏳'s sand was gone there
    from 600 and in both italic cells from Bold. Arris is as it was.
  - ‰ ‱: the rings after the % are drawn at the measures the % was
    drawn with (`punct.pct_rings_after`). In the monospaced cell the % is
    fitted to its own cell, its rings drawn smaller, and the rings beside
    it, drawn at the sign's own measures, stood a third larger than the
    %'s (Arris Mono Italic at every weight, Mono Narrow from 500).
  - ₢ is a C with a small r standing on its bottom bar
    (`currency.cruzeiro`). The r is one drawing in one place in each cut
    from the Regular to Black, at the Regular's strokes, its stem run down
    into the bar and a white all round it elsewhere: placed for the cut's
    heaviest weight and grade, it keeps 59 units off the C at Black in
    Arris and 36 in its italic, whose upper beak hangs lower. Drawn before
    at each weight's strokes against the C's mouth, the C's lower beak ran
    into the r's stem from Bold and at Black the two were one shape; in the
    italic the r took the beak's place. The C, the r and its stem are each
    finished on their own and only joined: finished again together, the r
    took the C's breaks, its arm met its stem in a neck of 12 units, and
    in the italic it changed with the weight.
  - ≰ ≱ are struck at 3:1 (`operators._le_strike`, as DejaVu strikes
    them): at the not-equal sign's 2:1 through a sign twice as tall as it
    is wide the stroke ran corner to corner, and its top end met the end
    of ≰'s upper arm, which stood out past it in a notch.
  - ď ľ ť Ľ: the apostrophe is placed by its ink and keeps the least
    white off its letter (its tail reaches past the measure that placed
    it); in Arris Mono it ran into the stem from Regular on. Where the cell
    has no room for that (ď at Mono Bold Italic) the white closes up with
    the rest of the squeeze (`marks._squeeze`) as a stack of marks does,
    and the ink stays in the cell.
  - ₮'s two strokes cross the stem rising one for two (the slope ∤ ∦ are
    struck at), each reaching past it alike on both sides and centred
    between the bar and the baseline, held at the Regular. At 45 degrees,
    from 800 the pair stood so low that the lower stroke's left arm went
    under the baseline and the left of the pair read as one arm.
    ₺, drawn with the same pair of strokes, reaches past its stem alike at
    Bold and Black too, where its left arms had gone to stubs.
  - ℚ in Arris Mono: the Q's left side is split in two lines with a slit
    between them, in the room the stem takes (`letterlike.dsQ`). The inner
    stroke standing in the counter, as in Arris, left the tail a stub from
    Arris Mono Medium and none in Mono Narrow at Bold.
  - ‰ ‱ in Arris Mono: the % inside them is drawn at their own measures
    and never fitted to a cell of its own (`punct.percent_part`). They are
    fitted to the cell as a whole; drawn as a glyph, the % inside was
    fitted again, at some of the measures the fit tried and not at others,
    and Arris Mono Narrow's ‰ stood a ninth taller at 500 than at 490 (‱ a
    fifth wider). Their % is now the Mono %, its rings running into the
    slash, as the % beside them.
  - The rule that lightens a sign to keep its whites (`draw.white_features`)
    acts from the cut's Regular on, as it says (Arris Mono Narrow's is its
    own, `draw._lighter_than_regular`): at the lighter weights, where no
    white closes, a count that fell short (a white that came apart, a
    pinch) lightened the sign as far as the rule goes and let go at the next
    weight: ↯ at 0.8 to 362 and whole from 364, ⌦ ⌫ to 372, ⇜ ⇝ to 176.
  - Spacing: a piece of ink that comes into the spacing zone from
    outside (a tail's tip over the baseline, one stroke with a larger
    piece there; or a piece of its own that only dips into the zone, the
    ŉ's apostrophe under the x-height) sets the body's edge in the measure
    it is tall, wholly from a module and a half (`spacing._edges`,
    `font.HANG`). Counted whole at a unit's height, it moved the edge onto
    itself at the weight where it first came into the zone: the italic
    ȷ's advance jumped 51 units between 350 and 360, the ℘'s 44 between
    230 and 240, the ŉ's 60 between 360 and 370. An arm that reaches into
    the zone (the ℞'s cross, a module and a half and more) sets it as it
    did. The italic j's tail hangs under the letter before it at the
    Regular as it did at the light weights (56 units tighter at 400).
- The outline faults the end scan named, and their kin (the owner:
  "Start fixing").
  - The ҏ's tick (and Ҏ's) ended in a point at Bold and ExtraBold: a
    diagonal's end cut between two level edges, 12 units of face at Bold.
    The tick now stops two breaks short of where its diagonal meets the
    level (`cyrillic_ext.TICK_END`) and keeps the least length that is
    still a tick (`_tick_least`), so its end is flat and fully cut. The
    counters are what they were.
  - A sign inside another keeps its own shape (`operators.INNER_ARM`):
    an arm reaches at least 1.5 of its thickness past the centre, and the
    inner sign is drawn lighter, to 0.6 of the stem, before it gives that
    up. ⊜'s bars were dots, 86 units long for 81 thick at the Regular,
    and in the monospaced cuts from SemiBold a sliver (4 units in Arris
    Mono Italic): now 187 for 62 at the Regular and 143 to 194 in the
    monospaced cuts. ⊛'s star filled 0.73 of its box, a blot: now 0.55,
    white between its spokes at every weight. ⊎'s plus was a square or a
    lozenge from Bold and in Mono at every weight: it has its four inside
    corners (in the monospaced cuts the plus sign itself, drawn small,
    `_small_plus_in_cup`).
  - The erase keys' x (⌦ ⌫) in the monospaced cuts was a unit across at
    every weight: the key, drawn to the cell's width, kept its point, and
    the x was kept to the square part left over, 0.9 units of reach for
    125 in Arris. Drawn at its weight it was a blot (a lozenge from
    SemiBold in Arris Mono Italic), at the Regular a hairline cross. Where
    the square part is short the x now moves toward the point, into the
    white the point holds (the arm that runs into it ends square to its
    wall and keeps the gap from it): a reach of 66 in Arris Mono, 52 in
    Mono Narrow, and its stroke no heavier than leaves each arm 1.5 of
    its thickness. Arris and Arris Italic draw the keys as they were.
  - ⎋ is a picture (`technical.picture`), the Regular's drawing at every
    heavier weight as the clocks and keys are. Drawn at the weight, its
    arrowhead outgrew the ring (barbs of 200 on a ring of 306 at the
    Regular, 322 on 331 at Black), the ring opened round it, and from Bold
    it was a J beside an arrow.
  - In the monospaced cuts a picture is held at the Regular before it is
    fitted to the cell, not after (`technical.pictured`,
    `symkit.mono_fitted`): fitted from the weight's condensed parameters
    it no longer knew its Regular, and ⎋ was drawn at a stem of 114 in
    Arris Mono SemiBold for 90, 124 at Bold; the watch 126 for 86 in
    Mono Italic Bold. Now each stands at its Regular's stem in proportion
    to the cell's module (⏱ in Arris Mono Italic from SemiBold a little
    lighter still, where the topology lock keeps its whites).
  - The keyboard (⌨) in a narrow cell draws its keys smaller, and its
    frame's corners kept their full leg: the corner key ran into the
    frame's inside chamfer in Arris Mono Italic and Mono Narrow Italic at
    every weight, and both top corner keys in Arris Mono and Mono Narrow
    at Light (11 units of white in Arris Mono where the keys keep 25
    between them). Where the keys are made smaller the corners now leave
    the corner keys their gap; Arris draws it as it did.
  - A sign drawn smaller to fit its cell is drawn smaller toward the
    baseline when it stands on it (`symkit._on_the_line`), not about the
    axis: ⁈ and ⁉ stood 8 to 51 units off the line in the monospaced cuts
    from SemiBold, ⅀ 74 in Arris Mono Italic Bold. They stand on it, and
    so do the others drawn smaller there: the fractions (½ ¾ ⅛ … ↉), ‰ ‱
    № ℀ ℁ ℅ ℆ ⅍ √ ∛ ∜ ⁇ ⁒ ⁙ ⁛ ↯ ₠ ₪.
  - The polish that closes slivers left by unions and clips closed the
    face of a stroke's flat end too, where the end was thinner than the
    break it was cut with: the corner rule left cut, face, cut, a third
    each, and the face, under a quarter of the break, went, two cuts and
    a point. It leaves a flat end's face (`geom._end_face`): the spokes
    of the star in ⊛ in Arris Mono Narrow Italic Bold.
  - `tools/end_scan.py` names nothing apart now (`KNOWN` is empty).
- No bar ends in an arrowhead (the owner, of the 3's top bar in Arris
  Italic Black: "Sharp pointy 3 top? I never want to see this shape in
  our typefaces"). The corner rule cut both corners of a stroke's flat
  end by the weight's full break, each taking up to half of the end: an
  end thinner than two breaks came to a point, and one a little thicker
  kept a face of a few units between two full cuts, which reads the
  same. The italic thins the 3's bars to 104 units at Black, on a break
  of 50. Now the two cuts of a flat end take a third of it each at most
  (`geom._share`, `END_CUT`), and an end with no room for two breaks and
  a face is an even three: cut, face, cut.
  - With the 3 went the same point on the number sign's eight ends (from
    Bold), the question mark's hook (ExtraBold), the brace's nib, the
    Cyrillic з's middle arm and ʒ's, Æ's middle bar at Black, the
    double-struck ℕ ℙ ℝ ⅆ ⅈ ⅉ at every weight, and the ogonek's tab in
    the italic: of 2,432 glyphs, 6 of the upright and 20 of the italic at
    Regular, 20 and 20 at Bold, 56 and 86 at Black. And the short face (under half its cuts'
    leg) on the asterisk's arms and on the lowercase bars at Black, the
    z's, the t's and the f's, 18 units between two cuts of 50: now 39,
    39 and 39: 4 glyphs and 6 at Regular, 13 and 24 at Bold, 138 and 308
    at Black.
  - Nothing else moves in the letters and figures below ExtraBold. From
    there a flat end of the capitals' and figures' bars loses a unit of
    its cuts (50, 47, 50 on the E's arm: now 49 each).
  - Three ends keep what their owner gave them and ask for it
    (`lower.POINTED`, `Glyph.end_cut`): the l's foot and the j's, two
    cuts and the point between them, the k's leg's landing ("The L
    should follow the form that K sets"), and the r's arm ("don't fix
    the R"). A hook's beak (a c e s g) is not an end of this kind: a bowl
    corner's chamfer and one cut, the hook's own shape. Nor are the
    italic's entry strokes.
  - `topology.stroke_ends` reads a drawing for the shape and
    `tools/end_scan.py` reads every glyph of every cut at its ladder of
    weights: 2,432 glyphs at 47 places, 114,304 drawings, and no flat end
    comes to a point or keeps a face under half its cuts. Six signs it
    named apart were older faults of another kind, redrawn in the next
    entry: the ҏ's tick at Bold and ExtraBold, and ⊜ ⊎ ⎋ ⌦ ⌫ in the
    monospaced cuts.
  - A trial variable font of the changed glyphs (3 z # ? * { з), upright
    and italic: nothing folds that did not; the italic brace stands up
    to 7 units off its drawing at Black with grade (the question mark's
    fold of 8 there has gone; the italic z's spike at 875 with grade and
    watch at 90 is older and stands).
  - The figures' nearest approach may be half a unit under 0.3 of a
    standard gap: the 2 by the 7 at Black is 0.2997 (0.304), their bars'
    ends a little fuller.
- The ≠ stands on the equals' bars. The rule that lightens a sign to
  keep its whites counted the wedges between the ≠'s slash and its bars,
  outside the bars: six whites at the Regular for the two a reader sees.
  Four went from Medium, and from SemiBold the whole sign was drawn 0.8
  of its weight without getting one back, its bars thinner than the
  equals' beside it (the owner, of Bold: it "looks like crap"). A sign's
  whites are the ones inside the outline of what its slash is laid over
  (`draw.white_features`): the ≠ keeps its two to Black on the equals'
  own bars, its slash the Regular's weight as every laid stroke is.
- Past the Regular the letters give white to their stems, as the letters
  of other families do. Arris got bolder outward: almost every unit a stem
  gained went onto the letter's width. Read at one boldness and one
  x-height against 60 grotesque, geometric and squared families
  (`tools/width_survey.py`), its n's counter was 20% narrower at Black
  than at Regular where theirs is 38%, and a line of lowercase 6% longer
  at Bold and 11% at Black for their 2.4% and 3.9% (the owner: "this gets
  far too bold widthwise"). At Regular it sets as they do (a letter of a
  line 0.92 of the x-height, their median 0.92), so nothing changes there
  or below. Past it a lowercase letter's white now gives 0.59 of a module
  for each watch stem its stem gains, a capital's, a figure's and a
  sign's 0.45 (`instances.white_given`, `letterframe.white_scale`): at
  Black the n's counter is 38% narrower and the H's 29%, a line of
  lowercase 4.5% longer and at Bold 2.5%, a line of capitals 3.7% and
  2.2% (theirs 4.4% and 2.5%). Tabular figures widen three
  quarters of a unit for each unit of stem (a unit and a half before:
  `instances.FIG_GIVEN`; the zero's counter 31% narrower at Black for
  19%). The italic gives as the upright does. The watch's own drawing
  (WTCH 100) keeps its modules and Arris Mono its cell: neither changes.
  The mathematical operators, the arrows and the technical signs keep
  their widths (`draw.white_of`): bars a set white apart and strokes at
  45 degrees have no counter to give, and narrowed with the letters ⊦ lost
  its stem to a wedge at Black, ⊫ its two stems to a slab, and the feet of
  ≎ ran out past its bars. Punctuation and currency give as the capitals
  do, but for the signs that are bars alone (the note on them, below).

  What a narrower body could not hold as it was is kept by rule. A
  one-stem letter (E F K L T Z, k z) gives the share of its body the H or
  the n gives of its own, not the white of its modules
  (`letterframe.narrowed`): its open side holds an arm or a diagonal, and
  with all of it giving the k and the z stood at 0.90 of their share at
  Black. The y, whose foot is measured on the m's arch, is measured in the
  bodies before they gave and gives as the n does. The f and the t give
  on the arm's side only, and no more than leaves the arm 1.1 stems past
  the stem (`lower.narrow_frame`, `lower.narrow_width`; their crossing is
  the next point). The j keeps a break of white in its hook. The kink where an arch or a bowl leaves its
  stem is what it was, to ExtraBold (the owner: "preserving the kink ...
  at later weights to a small degree so that it matches what we had"):
  where no step is drawn under a shoulder its diagonal lies inside the
  arch and needs none of the counter's room (`lower.shoulder`), and
  without that the n was square from 725. The Q's tail is held to the
  bowl's own width where that is less than its share of the stem, and the
  cursive e's eye to as much less as its counter has given
  (`Opening.across`): held to whites the narrower letters cannot have,
  the Q's bars thinned to 0.7 of the O's at Black and the e's top and bar
  to 0.70 (now none, and 0.82; the e's were 0.92). The florin and the ϰ
  keep their bodies (`letterframe.ungiving`): the florin's crossbar and
  hook ran into a wedge at Black as the f's did, and the ϰ lost its curls.
  The cursive's one-stem letters (j l r k) give the n's share as the
  upright's do, with no arm's room added (`italic_forms.letter_width`):
  with all their white giving they stood a seventh narrower at Black,
  where the n is a twelfth. The cursive j gives no more than leaves a
  break of white inside its hook, or what its own body has there
  (`italic_forms.j_width`): with the whole share given the hook held 4
  units of white at Black for 37, a block under the line. The cursive f,
  a stem and a crossbar, keeps
  its body: what it gave came off the bar's two ends, 35 units each at
  Black for 72, and the `ss10` ligatures fi and fj, which run that bar on
  into the next letter, took the stem behind so short a bar for the bar
  itself and came out one black block at ExtraBold and Black
  (`ligatures._bar_on` now finds the bar however short its end is). The
  turned f (ⅎ) takes the body of the f it turns (`letterlike._turned`,
  `draw.drawn_spec`): in the italic it turned the cursive f in the
  upright f's body, which from 650 is no wider than at Regular, and the
  cursive's two hooks ended in spurs.
  Every glyph was compared with its drawing before the narrowing, at
  eighteen places of the family (the Regular and lighter, Arris Mono and
  the watch's own drawing unchanged, to the last point, but for the dot
  below and the italic's turned f).
- The dot in a lunate sigma (ͼ ͽ Ͼ Ͽ) is no speck. It stood half a stem
  clear of the bowl's sides, which the counter of a heavy c has not got:
  37 units at Black for a stem of 175, and in the counters the letters
  have now a speck on the stroke's floor from ExtraBold. It keeps half a
  stem clear, or a quarter of the counter where that is less
  (`greek_ext._lunate`): 82 units at Black, and from SemiBold up in every
  cut where half a stem did not fit (Mono Italic and Mono Narrow at Bold,
  the watch's own drawing at Black).
- The f and the t keep the crossing they have at 650, to Black. The
  crossbar's stub left of the stem is a quarter of the letter's white,
  about 70 units at every weight, while the cuts on it double from Regular
  to Black: at SemiBold its end still has a face between its two cuts, at
  Bold they met in a point, and from ExtraBold the stub was one plane with
  the cut of the t's top and the f's hook, a wedge on the stem's side (the
  owner: "it just turns into this gnarled, ugly thing when it comes to the
  way that everything joins ... especially for smaller ones, it just looks
  like a big old knot"). And the crossbar ended half a stem short of the
  arm, 45 units at Regular and 88 at Black ("they don't keep track of the
  same length"). Shown the stub going into the stem between SemiBold and
  Bold with the crossbar coming out to the arm's end as it went, the owner
  chose the letter half way: "Look at how it is currently at weight 650
  and make it the exact same shape throughout all the way to 900. It needs
  to not move one bit. It needs to be exactly the same for both the
  stems." To SemiBold the two letters are as they were. From 650 the stub
  is a break and a seventeenth deep (two legs of its crotch's fill, at
  Black), a face between two cuts that take its whole depth, the same
  points on the f and on the t, at every weight (`lower.stub`,
  `lower.narrow_stub`). The crossbar ends level with the arm and the foot
  from 650 (`lower.bar_short`): at 650 it stood an edge break short of
  them, and held so to Black it read as short ("they don't seem to be
  sticking out in level with either the foot or the ascender,
  respectively, with the cross"). The stem stands that much nearer the body's left
  edge and the body is as much narrower: 356 units at 650 for 381 at
  SemiBold, 413 at Black. The rule reads the font's weight past its
  Regular (`Params.past`), so the watch's own drawing keeps its f and t.
- The l lands as the k's leg does. Its cut ended upright, an edge break
  of face over its own break; the k's leg, at the same angle and the same
  thickness, ends in a flat on the baseline and one break up to a point
  (the owner: "the L kind of descends and it lands ... the K has descender
  at the same angle, but the way that it hits it is kind of different, the
  way that the chamfering looks. The L should follow the form that K
  sets"). The l's end is now the leg's at every weight, Thin to Black: the
  same flat on the line, to a tenth of a unit, and the same point. Its
  body is what it was; the cut stands a break lower on the stem.
- The r grows against the n as it gets bolder. At six ninths of the H's
  width for every weight (below) its arm shrank as the stem grew, and
  from Bold nothing of it was left but the end of the shoulder's diagonal
  on the stem's corner (the owner: "a little tiny clown nose"). Other
  families' r gains on their n with weight: its advance 0.65 of the n's
  at Regular and 0.69 at Black across the 60. Shown the r at eight
  ninths, seven, six growing to eight, six growing to seven and six, the
  owner chose six to the Regular growing to seven at Black
  (`lower.r_width`): its advance 0.75 of the n's at Regular, 0.78 at Bold
  and 0.80 at Black. It grows by the font's weight past its Regular
  (`Params.past`): the watch's own drawing keeps six ninths.
- Inside corners stop growing at the Regular. One chord cut every corner
  that sticks out and filled every corner that points in, a quarter of
  the stem long. A cut takes ink off the outside of a letter; a fill puts
  it into a counter or a join, and on one leg the fills grew as fast as
  the stems while the whites they stand in shrank: from Bold the insides
  of the letters clogged (the owner: "the interior ... is getting really
  fat because we chamfer the bits at a certain level and it just doesn't
  look right"). Other families tighten their joins as they get bolder:
  across 37 measured, the widest spot at a join is 1.18 stems at Regular
  and 1.10 at Black, where Arris stood at 1.38 at every weight. A fill
  now has the weight's own leg up to the Regular and the Regular's from
  there to Black (`draw.fill_leg`, 22.5 units where Black's cut is 44);
  the cuts grow as they did. A bowl's inside chamfer is what its strokes
  leave of it, down to the same leg: from ExtraBold it was held at an edge
  break (the O's 44 units for 32 at Black), the stroke thicker round the
  corner than along its sides. Nothing changes at Regular or lighter in
  the upright. At Black the widest spot in the upright's b d g p q y goes
  from 1.32 stems to 1.23, the a's and the e's from 1.28 to 1.18. The
  watch's own drawing (WTCH 100) keeps one leg for every corner.
- The italic fills a crotch one leg, as the upright does. Where a
  diagonal meets a stem the italic kept the pixel rule's fill, two legs
  along the stem: twice the upright's ink where a diagonal already lies
  on a stem, 88 units up each side of the cursive e's eye at Black, whose
  sides are 178. This one changes the italic at every weight, a little:
  the notches over its branches (n h m r), its k, v, w, y and z and the
  e's eye end in a smaller cut.
- A shoulder keeps its neck. An arch's or an arm's diagonal started an
  edge break into its stem, and the fill in the crotch over it was the
  rest of the join: with a smaller fill the neck, where the stroke is
  thinnest, would have lost that ink (the cursive r's arm at Black, 0.54
  of a stem across where it leaves the stem, went to 0.37 in the making).
  The diagonal starts deeper by what the fill is short
  (`lower.shoulder_enter`): the notch stands on the stem where it always
  did, and ends in the small cut. The cursive r's neck is 0.71 of a stem
  at Regular (0.60) and 0.73 at Black (0.54); where a shoulder goes
  square, and at which weight, is as it was, and the step under an arch
  keeps a flat the outline holds (`lower.STEP_KEPT`: the cursive m's
  arches, which rise half as far as the n's, would have lost theirs).
- The cursive e gives only its top and its bar for its eye. Its eye was
  kept open by thinning every horizontal of the letter, the foot with the
  top, and then the bar: from SemiBold the foot was 0.70 of every other
  letter's (104 units beside the a's and the o's 149 at Black), the top
  fell from 98 units at 550 to 73 at 600 and the bar from 121 at Bold to
  88 at Black, and the exit, a reach that shrinks with the white, stood
  28 units over the foot at Black for 59 at Regular (the owner: "there's
  definitely something weird going on with the thicknesses towards the
  black ... the little bit at the bottom ... isn't nearly as thick").
  The back and the foot are now the alphabet's strokes at every weight,
  the exit stands a break and a half over the foot at least, and the top
  and the bar give way together, for the eye alone: full to Bold, 0.97 of
  their own at ExtraBold and 0.92 at Black (137 and 135 units beside the
  foot's 149), never thinner than at the weight before
  (`italic_forms._e_strokes`; the æ's e alike). The eye is held from
  where it first falls short of half a stem, shrinking as the stem grows.
- A step never closes past the end of the edge it slides along
  (`geom._close_jogs`): under the ç at Black, where the c's corner, a
  flat of 33 units and the fill into the cedilla's stem stand over a
  stem side of 25, the fill slid 33 down it and the outline crossed
  itself by four units.
- Every descender stands on one line. The g's and the y's hooks went
  deeper than the p, q and j from Bold (to make room under the bowl: 34
  units at Bold, 70 at Black), so a line of text stood on two descender
  lines. A weight now has one: three modules to SemiBold, then what the
  g's hook needs under its bowl (a horizontal and the least white over
  it), 205 units at Bold, 230 at ExtraBold, 250 at Black, the font's
  descent (`params.descender_line`). Brackets, signs and marks keep their
  own depth (`Params.under`).
- The hooks of g and y are as heavy as the letters' other strokes. They
  were thinner from Light up (57 units to the bowl's 79 at Regular, about
  three quarters), and it read as a mistake: a reader on r/typography
  circled it. The hook measured its white past the inner leg of its own
  corner, not from bar to bar, and thinned before it made room. On the
  weight's descender line it keeps its weight at every weight.
- The hooks of g and y end in a beak. They ran left and stopped flat. A
  hook now turns up at its end through a cut corner into a short
  terminal, as the c's arms end, so the swoop is cut at both ends as the
  top of the 8 is (the owner: "a nice kind of bracketed curve to it").
  The terminal's tip, a short end and not a bar, keeps three quarters of
  the least white under what stands over it (`lower.BEAK_WHITE`). The
  italic's hooks are as they were.
- A letter with one stem keeps its share of the line. Stems alone added
  width, so from Regular to Black the H grew a fifth and the E, K, L, T,
  Z, f, k, t and z not at all: each lost a fifth of its share (0.80 to
  0.84 of what it had; in hand-drawn faces 0.93 to 1.08,
  `tools/letter_shares.py`). Their arms, thicker in a body no wider, were
  stubs, and the K's and k's diagonals rooted in one block along the stem.
  Past Regular such a letter now widens by what its stem has grown
  (`letterframe.letter_width`); Regular and lighter are as they were. The
  r takes a share of the H's width instead: it had been a third wider
  than the n at Thin and a tenth at Regular, its arm long for the letter
  (six ninths to the Regular, below, growing to seven at Black, above).
- Open sides are spaced as hand-spaced faces space them. The spacing
  counts the white beside a letter to a depth, and counted it a fifth of
  the zone deep: twice what ten hand-spaced sans faces count (fitted to
  their side bearings, `tools/spacing_depth.py`: 0.07 to 0.17 of the
  x-height, the same for capitals and lowercase). Every open side (C K L
  T E F, c r f t k) took most of its light from inside the letter and
  stood against its neighbour: in DOCK the C stood 79 units from the K and
  141 from the O, and the word read DO CK. The depth is now an eighth of
  the x-height; those gaps are 125 and 148, and the D, with the O's
  corners, stands 147 from the O.
- The lowercase's horizontals thin a little more than the capitals'
  toward Black (0.92 of them at Bold, 0.87 at Black; upright only), and
  where three bars stack in the x-height (a e s) the inner one gives first
  and the bar at the open end keeps its weight, as in hand-drawn faces
  (`tools/stroke_roles.py`). Until now all three thinned alike.
- Every corner takes one break's leg on its horizontal or vertical edge.
  The corner rule broke a right angle by a chord with a leg on each side,
  outside (cut) and inside (filled), and it filled the crotch a diagonal
  makes with a stem by a chord as long: two legs along the stem, twice the
  ink of any other corner, added where two strokes already overlap. The
  joins of K, k, M, R, Q and the 1 were the thickest in the alphabet for
  it (the largest disk that fits them 1.5 to 1.6 strokes across; a T is
  1.45: `tools/stroke_audit.py`). A crotch is now filled one leg along the
  stem; right angles are broken as before, and nothing is left sharp.
  Those joins measure 1.41 to 1.5 at every weight and grade. The watch's
  own drawing and the italic keep the pixel rule's chord.
- The K is the k's drawing at every weight: the arm into the stem, the leg
  off the arm, the crotch a point. From Bold, and in Arris Mono, it had
  changed to the pixel master's form, arm and leg meeting in a block
  beside the stem.
- Every bowl meets its stem through a notch. Each was a closed octagon
  laid square against its stem. A bowl now joins as the n's arch leaves
  its own, at 45 degrees with a notch, at one of its two joins: under
  the ascender on b and d, where the h has its own; over the descender
  on p, q and g; at the foot on a, u and y (`lower.bowl_join`). The other
  join stays square, and as in the n the notch closes by Black. It is a
  rule of its own, half as deep as the arches': a module under the line
  for their two (`lower.BOWL_DROP`). The n, h, m and r are as they were.
  (The owner: "add a little notch into both the u and the lower part of
  the a, like if you took the letter n and flipped it upside down", then
  "if we're going to do it on the a and the u, then we need to do it on
  all the bowls". At the arches' depth, at the light weights, a bowl
  stood a long way off its stem and the line was noisy; shown it at two
  modules, one and 0.6 he chose one, and of the arches: "those remain
  the same. It's just a different rule set.") In the italic the q, the
  g and the y take the notch too, at the foot ("a little teeny weeny
  notch"); its own a, b, d, p and u branch as they always have, and its
  hooks end flat as they always have ("the descender should remain
  flat"). Letters that draw a bowl of their own (þ, the Cyrillic and
  Greek ones) still close square.
- Redrawn, after the chamfered faces (Chakra Petch first), with Arris's
  corners:
  - a: an arch over a bowl. The arm starts in the c's beak and comes into
    the stem through a bowl's corner; the open storey is seven eighths of
    the bowl (it was two thirds, under a bare bar).
  - e and s: their open ends turn through a cut corner into the same
    beak, so a, c, e and s end alike; the e's bar stands above the middle.
  - v: high walls over a 45-degree point, the capital's drawing in the
    x-height (the owner: "it needs to have the 45 degrees with the high
    walls"), and as wide as its two arms: nine tenths of the n. Its arms
    were at 2:1, the 7's slope, in eight modules; the italic's still are.
  - w: the capital's build in the x-height too, high walls, 45-degree
    valleys and its middle stroke a stem standing on the peak ("if we're
    going to modify the v and the y then we should definitely do the w").
    Its arms were at 2:1, and the italic's still are; the `www` ligature
    follows.
  - v, w and y bend at one height: their walls turn into their arms as
    far above the point as the w's valleys are deep ("where the crook
    occurs needs to be consistent"). That is what narrows the v; of the
    ways to it he was shown (a flat foot on the v, longer arms on the w,
    two heights) this is the one that keeps the v pointed, and it reads
    further from the u than the eight-module v did: v/u 0.46 at Regular
    by `tools/letter_confusion.py` at 11 arcminutes (0.77 with the 2:1
    arms, 0.38 with 45-degree arms in eight modules; other families 0.58
    to 0.88).
  - y: the v's left arm, a wall and 45 degrees, come into a stem as a
    bowl comes into its own, with the bowls' notch at its foot, and the
    stem run on down into the g's hook ("make a g like it is today and
    ... take a v and then join it such that it has a little bit of a
    notch to it like the bowls"). Its foot, the flat between arm and
    join, is as long as the flat on top of the m's arch ("measuring the
    top of the m and making the flat part that long"), which sets its
    width: 0.87 of the n's advance at Thin, 0.96 at Regular, 1.05 at
    Bold. It had been a bowl open at the top, its left corner cut all
    the way across to a flat a module short of the stem. The italic
    keeps its own.
  - x: the X's drawing in the x-height. Both step at the crossing at the
    light weights and lose the step as they grow; the x had crossed plain.
  - 1: a stem whose top left corner is cut and run out into a flag that
    ends plumb, no foot (Arris Mono keeps the foot its cell needs). It
    was the watch's 1 on a foot six modules wide; the watch's cut takes
    the new figure too.
  - D: the O's corners. They were a module larger.
  - J: one stroke, an arm along the cap height that turns down into the
    stem and the stem into the U's hook. It wore the 1's foot on top, a
    bar three modules either side of the stem: two short ends, each
    broken at both corners and filled into the stem, at Black a six-sided
    lump. The arm stands to one side and is never shorter than a stem
    past the stem; the hook's white is seven tenths of the U's at every
    weight (0.57 at Black before).
- An arch's shoulder (n h m) is never drawn smaller than an edge break.
  Its room was measured to the outside of the arch's far corner, so from
  Medium the shoulder's edge ran into that corner's cut and the counter
  came to a point under the arch: at Black a spike 39 units tall beside a
  flat of 106, with the arch a third thicker over the flat than its bar.
  The room is now the arch's own underside, which keeps a flat past the
  shoulder; a step under the shoulder shorter than a break is not drawn
  (the counter's top is then the arch's alone), nor a notch over it
  shallower than a break. So the shoulder goes as the X's step does: the
  n keeps both to Bold, the notch alone at ExtraBold, and is square at
  Black, as the m is from SemiBold. The m's middle stem stands up to its
  second arch (the first arch's corner had bitten a wedge out of it at
  the heavy weights, and that counter's corner was all but sharp).
- Six letters stand where faces of this kind put them. Measured on six
  (Chakra Petch, Oxanium, Rajdhani, Exo 2, Tomorrow, Share Tech: each
  letter's ink and advance against the n's or the H's), the masters'
  module widths left the m cramped and five letters in too much white.
  The m's counters are seven eighths of the n's (three quarters before:
  its advance 1.36 of the n's, now 1.47; those faces 1.44 to 1.59). The w
  is a tenth narrower (1.46 of the n to 1.33; 1.24 to 1.42), the M eleven
  modules for twelve (1.29 of the H to 1.19; 1.15 to 1.31), the W thirteen
  for fourteen (1.37 to 1.28), the T the E's eight for ten (0.98 to 0.79;
  0.79 to 0.84), and the r two thirds of the H for eight ninths, to the
  Regular (its advance was 0.94 of the n's, where every one of those
  faces has it under 0.72; it keeps its notch and its arm). In Arris Mono every letter fills
  the cell as before.
- The j is narrower. Against the n it stood wider than any of those six
  faces sets it, its advance 0.65 of the n's (theirs 0.41 to 0.49): its
  hook is three modules of white across for four, the room its two
  corners need (0.54). Arris Mono's and the italic's are as they were.
- The l ends in one cut. Its foot was a corner and three modules of
  tail. The tail is now nothing: the stem turns through the corner's one
  cut and runs on to the baseline (the owner: "only one single notch", no
  flat foot; it ended upright there, two edge breaks tall, until it took
  the k's leg's end, above). It is its stem and
  its cut at every weight (0.46 to 0.49 of the n's advance; it was 0.65,
  in those faces 0.40 to 0.51).
- The f and the t are a module narrower, six for their masters' seven:
  hook, foot and crossbar each a module shorter (0.61 and 0.69 of the n's
  advance at Regular; they were 0.72 and 0.79, in those faces 0.48 to
  0.69), and a line with several of them (little, filter) keeps the
  rhythm its stems set. They keep their hooks: the l's cut was tried on
  the f's top and the t's foot, and the owner kept it for the l alone
  ("keep the hooks for the f and the t, and the l stays without a
  hook"). The ſ follows the f. Arris Mono's and the italic's own f and l
  are as they were.
- The l has no flag. It carried the 1's at the top, a module to the left
  of the stem. Over the x-height spacing lets a part hang into its
  neighbour's room (it is meant for a j's hook under the line): the
  flag's tip stood 12 units from the body's edge at Regular, where a stem
  stands 88, and 21 outside it at Black, and whatever stood before an l
  with ink that high was crowded: F E T K and the l 0.3 of the white
  between two stems (0.55 to 0.85 in those faces), i d H and the l a
  third at Black (0.84 to 1.0), "illicit" a comb. No longer than it was
  thick, it read as a bump on the stem.
- The percent sign is three pieces. Its rings were four and a half
  modules of counter in the full stem, in a body their two widths did not
  fit: each ran into the slash at every weight (50% read as 5096), and at
  Black the sign was one mass, its counters two thirds of a stem. Drawn in
  the small figures' strokes (0.8 of the weight's, 0.68 at Black), its
  rings half the cap height and five modules across, each stands the
  least white clear of the slash (`punct.pct`), as those faces draw it
  (0.2 to 0.8 of a stem between ring and slash). ‰ and ‱ carry the same
  rings. In Arris Mono's cell the sign is as it was.
- The number sign's ends are longer than its strokes. Only the square
  between its bars was kept, at the full strokes: at Black the ends stood
  two thirds of a stroke past the bars, a cross with a hole in it. Its
  ends are a stroke and a half at least, and where its height does not
  hold that its strokes thin together (0.91 of the weight's at Bold, 0.72
  at Black; those faces 0.8 to 0.9 at Bold).
- The straight quotes are a third of the cap height (two dots from Bold,
  where that is more): they were two dots at every weight, a quarter of
  it at Regular (0.31 to 0.36 in those faces). The double quote's ticks
  stand a module and a half of white apart for two, so the pair no longer
  reads as two apostrophes.
- Figures are proportional by default. The default was the watch's
  tabular set, every figure centred on a ten-module cell: the figures
  stood a third of the white between two stems apart (0.34; 0.63 to 0.88
  in those faces), the 1 two whole ones from its neighbours (1.8 to 2.4;
  0.6 to 0.9), and nothing was kerned against them: 1,110 and 7/11 fell
  apart in a line of text. The same drawings are now spaced as the
  letters are, each by its own white (the 0 against the 0 0.84, the 1
  against the 1 0.68), and kerned with the letters and the marks (a
  period after a 7 1.6 for 2.0). `tnum` gives the tabular set, unkerned,
  on its cell (`pnum` undoes it), and every feature that takes a figure
  takes either: `zero` `ss01` `ss02` `sups` `subs` `numr` `dnom` `frac`
  `ordn` `ss20`. Between proportional figures the time colon keeps a
  colon's sides; between tabular ones it is the watch's. Arris Mono is
  unchanged: every figure on the cell. **Anyone who set a clock, a table
  or a counter in Arris and relied on the default now needs
  `font-variant-numeric: tabular-nums` (`tnum`).**
- The ring is three tenths of the cap height. It was drawn in the full
  stem up to two modules, round a counter of two: 0.38 of the cap height
  at Regular and half of it from Bold, twice any other accent, and Å
  stood 1.47 to 1.60 cap heights tall (1.34 to 1.40 in those faces), into
  the descenders of the line above. Its stroke is 0.7 of the stem up to a
  module and a quarter, its counter a module and a half (0.30 of the cap
  height, 0.33 from Bold; theirs 0.26 to 0.36).
- A comma stands where a period does. Its side was measured from the tip
  of its tail, so after any letter its head stood half a dot further off
  than a period's dot: a quarter of the white between two stems at
  Regular, 0.7 of it at Black (T and a comma 2.3 gaps apart for a
  period's 1.7). Its head now stands on the period's dot and its tail
  hangs into the white before it; the semicolon and the low quotes with
  it.
- No two inks nearer than the collision floor, in any direction. Only
  gaps on a shared row were counted, and a j's hook under an l's, a t's
  or an L's foot shares none: 0.18 to 0.20 of a gap at Regular (0.43 to
  0.97 in those faces), now 0.35.
- The w's middle peak is a peak at every weight. Its middle stroke ran
  from the peak to the sixth module, and where the peak is lower than
  that it stood over it: a post 65 units tall at Thin, a stub at Light,
  and at Regular a spearhead with a barb of 11 units each side. The
  stroke now stands in the peak, never over it.
- Arris Mono's r ends its arm on a whole face at Bold. In the cell the
  arm is short, and the shoulder's diagonal ran into its end, leaving it
  a face of 7 units; the shoulder now rises no further than leaves the
  arm's underside an edge break of flat.
- An arm keeps six tenths of a gap from a side. The capitals whose arms
  stand upright for half their height (A V W Y) take the bearing their
  open half earns, and beside a bowl or another arm that left two upright
  edges all but touching at the heavy weights: R and Y 0.38 of a gap at
  Black, P and A 0.47, two Ys 0.23 (0.63 to 0.74 and 0.62 to 0.85 in
  those faces). They open to 0.6: 7 pairs at Regular, 33 at Black. Bars'
  ends still close to the floor.
- A crotch with a step in it is broken as any crotch. Where a diagonal
  lands on a short edge square to the bar it runs into (the Z's foot),
  the corner was filled as a right angle, no further than that short
  edge: 35 units at Bold, 9 at Black. The chord now keeps its leg on the
  bar and runs square to the diagonal until it meets it
  (`geom._stepped_crotches`): 23 glyphs move at Regular, 147 at Black, by a
  few units each, none in the italic.
- Letters that interlock are kerned as hand kerning leaves them. A pair
  closed only when its narrowest gap passed a standard gap (the white
  between two H's) and a quarter, and then by four fifths of the excess,
  so every such pair was left 1.3 to 1.45 gaps apart: L and Y 240 units
  for the H's 177, L and T 230, T and A 239, and the capitals read loose
  wherever an L, a T or a Y stood. Measured in seven kerned faces of this
  kind (Chakra Petch, Oxanium, Exo 2, Tomorrow; Regular and heavy), the
  facing ends of such pairs stand one standard gap apart (LY 1.06, LT
  0.96, TA 1.02, TJ 1.03), and where the approach is on a slant the inks
  come to three quarters of one or a little more (LV 0.86, LW 0.74, To
  0.87, Ta 0.78, Tr 0.75). Two letters now close to a standard gap and
  never nearer than three quarters of one in any direction: at Regular LY
  -130 (it was -70), LT -75 (-25), LV -120 (-65), LW -45 (0), TA -105
  (-55), To -115 (-60). A pair with a mark of punctuation in it keeps the
  air it had, and a period or a comma is pulled in by no more than 0.45
  of a gap, which is what those faces do after any letter that overhangs
  it (P. 0.47, T. 0.46, Y. 0.47, r. 0.38): it had gone under the P's bowl
  by 255 units at Regular and 280 at Black. Still open: at the heavy
  weights a bowl stands nearer an arm than in those faces (R and Y, P and
  A, V and a); `kerning.py` has the measurements.
- No letter keeps a crumb. Scanned at fifteen weights from Thin to Black
  for edges shorter than half an edge break, twenty-two of the sixty-two
  letters and figures had one somewhere, of three kinds. A counter a
  little taller than its two corners' cuts kept a wall of a few units
  between them as it closed with the weight (a e s B G 3 5 6 8 9: the
  a's bowl 13 units at SemiBold, the G's pocket 20 at Black): such a wall
  under half a break now closes, the cuts running on to meet in a point
  (`geom._polish`, `FACET`). Under the stub of a bar across a stem (f t l,
  the 4) the end's break and the fill into the stem are two chords of one
  length with a flat between, 10 units at Medium and none at Bold: a flat
  under half a break closes, and the two are one plane
  (`geom._close_jogs`). And the X's step left a flat of 6 units in its
  crotches at Regular, which goes with the first. The italic and the
  watch's drawing are finished as they were. At the named weights no edge
  of a letter is now under 0.45 of a break (the v's flank at Black, 0.48).
- The points of v and w hang an edge break under the baseline and are
  cut flat there, a break and a half wide (22 units down at Regular, 44
  at Black). They had run 38 and 73 units under the line to a flat under
  a break wide, the sharpest end in the alphabet; the drop is theirs and
  stays, the needle goes. The w's middle peak ends as the corner rule
  ends any point (cut at the x-height first, it kept two crumbs at
  ExtraBold).
- Ends at Black. The f's top corner is cut down to the t's, so bar and
  corner make one plane; the Q's tail gives as the bowl grows; the 4 keeps
  a module of white beside its stem and the G's bar a least white over
  its foot; the beaks
  of c and j are measured by the lowercase's own bar (they had kept the
  capitals', and the j's beak a 19-unit step).
- The italic keeps its own letters: its a, e, f, k, r, s, t, y and z are
  drawn as they were (the r is the same outline at every weight); it takes
  the descender line, the capitals' widths, the K, the D, the x and the 1.

## 1.016

- Grade changes no width, in every glyph. The grade axis thickens or thins
  the strokes and keeps every advance, so text does not reflow with it;
  in the variable fonts 42 glyphs upright and 52 italic broke that. ⁜ was
  140 units narrower at Black with the grade at 100 (‴ ⁗ in the italic 91
  and 125), ⇿ 85 wider at SemiBold with the grade at -100, and the letters
  and signs with a bar or a slash across them (ł Ł Ø ø ŧ Ħ Đ ₱ ₦ ₩ ₹ ₺ €
  ≠ ≱ ⊈ ∄ and the rest) moved by 2 to 25. A graded glyph is spaced as its
  ungraded self, and that self was not always the plain master. Its
  strokes were the graded ones divided by the grade's factor again, which
  is the number they started as only to its last bit: nothing that asks
  whose parameters these are knew them for a weight of the font, so an
  added stroke (held at the Regular's weight from 1.014) was drawn at
  another's and the glyph was spaced round that; and a drawing that turns
  on a threshold at a named weight (⇿ at SemiBold) fell on its other
  side. And a grade that scales nothing, a positive one at Black, was not
  taken for a grade at all, though the lighter weights its added strokes
  are held from are graded. Now a grade carries the strokes it was made
  from, and its ungraded self is the plain master exactly.
  The static fonts are ungraded and do not change.
- `tools/grade_advance_check.py`: each variable font is checked as it is
  built; a glyph whose advance moves with the grade fails the release.

## 1.015

- Arris Mono's cell, both ways: nothing is cut by it any more. Mono drew
  each letter's body into the 600-unit cell and cut whatever ran past
  the cell's edge, so a mark beside or under a letter was sliced flat
  there: the horns of Ơ Ư and the Vietnamese letters made from them, the
  apostrophe of ď ľ, the ogoneks of ą ę ų Ą Ę, Ø ø's slash, the tone
  marks beside a circumflex (ấ ế ố), the tonos of Ά Έ Ή Ί Ό Ύ Ώ, ŀ's
  dot, ҏ ҽ ƙ ǅ ǆ ĳ ỵ (84 characters in all, in some weight of Mono or
  Mono Narrow). Now a letter that would run out of its cell is moved, and
  if it must be drawn narrower, until its ink stands a quarter of a
  module inside; past the narrowest that keeps its counter open, the
  mark gives way (ď's apostrophe at Bold). Signs keep the same quarter
  module (they kept a unit, and № ℘ ⌃ ⌄ touched their neighbours; at Bold
  № ₠ ℘ ∫ ∮ and the currency signs' bars kept half of it, their margin
  measured from the figures' body, which is wider at Bold).
  The cell's clip had also cut stroke tips flat where they met its edge
  before the corner rule broke them (the tonos, ¢ ¥ ₫'s arms and bars):
  a glyph that fits is no longer clipped.
- Arris Mono Italic and Mono Narrow Italic keep to their cells too. Their
  letters were fitted as they are drawn, upright, and the italic's slant
  (10°) then leaned them out: more than half the glyphs of every Mono
  Italic ran past the cell, by 31 units at the median in Bold Italic and
  103 at worst (the cell check had looked only up and down in the
  italic). Now the fit measures the ink as the font carries it, slanted,
  as far as its curves reach (not their off-curve points, which stand a
  few units outside a rounded corner), with the overshoot it will be
  given, and every italic letter is drawn as much narrower as its slant
  needs: the slant leans a capital's top 127 units past its foot, so at
  Bold Italic an O is about six sevenths of its upright, and a d, whose
  stem rises on the right, is narrower than a b. The figures could not be
  drawn narrower (they were drawn on the figures' body, whatever body
  they were given), and now are; nor could Ŧ, ŀ and ỵ, whose T, l and
  cursive y kept their own width. Signs are fitted the same way: a sign
  drawn smaller is drawn smaller whole (©'s ring stayed the cell's width
  while its C shrank, and in the italic the sign was drawn as small as it
  goes and still leaned out), and a letter's sign is narrowed in the
  italic as a letter is, condensed only where that is not enough (№ ℘ ₠).
  The horns of Ư Ơ ư ơ and their Vietnamese letters give way at Bold
  Italic as ď's apostrophe does, and the apostrophe, beside a d as narrow
  as its bowl allows, goes on shrinking past an accent's smallest, as far
  as the cell needs.
- Signs laid out by their own strokes and gaps but clipped at the body
  they were given lost what ran past it in Mono's narrower cell, and the
  sign's fit, measuring what was left, saw it fit: ₪ had no right-hand
  stem in any weight of Mono (its four stems and three gaps are wider
  than the cell), ℞'s crossing stroke was cut short (and in Mono Italic
  cut away with the leg's foot), and ∛ ∜ lost the top of the radical's
  rise. Each is now cut on its own frame, so the fit sees all of it and
  condenses it to fit.
- Up and down, Mono's cell is its line box (975 above the baseline, 250
  below), which a terminal's cell is: the stacks of accents over
  capitals (Ǻ Ỗ Ẵ Ǜ Å Ȭ Ấ and the rest) and over ĥ ĺ ǩ ḟ stood up to 200
  units above it and were cut there. The owner's choice: the line stays
  and the accents give way. A stack closes up its gaps first, to half,
  and then its marks lighten and shrink, as far as it needs to stand
  under the line (it had fitted under the Windows box, 1180). Only Ǻ's
  ring and acute stand a little over at the heaviest weights (29 units
  at Bold). The proportional fonts' stacks keep to their line (the
  Windows box) the same way, gaps first: where they meet it (Ǻ ǻ from
  Regular, the Vietnamese and pinyin stacks Ấ Ẫ Ắ Ẵ Ế Ễ Ố Ỗ Ǘ Ǚ Ǜ Ȭ from
  Bold) their marks are a little larger and their gaps closer than in
  1.014, which shrank the marks first. The inferiors (₀–₉ ₊ ₋ ₌ ₍ ₎ ₐ–ₜ) stand 22 units higher in
  Mono, together, so ₚ's descender stays inside the line.
- `tools/mono_cell_check.py`: every Mono static font is checked as it is
  built; a glyph cut by its cell or past the line box fails the release.

## 1.014

- Every stroke added to a letter or sign keeps the Regular's weight and
  is laid over it. A bar, a slash, a stroke through a letter (the bars of
  Đ đ Ħ ħ Ŧ ŧ Ғ ғ Ұ ұ Ӻ ӻ Ѣ ѣ Ҟ ҟ Ӿ ӿ ǥ ð ℏ, the slashes of Ł ł Ø ø Ǿ ǿ,
  the bars and strokes of € ¥ $ ¢ £ ₦ ₩ ₳ ₸ ₱ ₽ ₣ ₭ ₤ ₴ ₵ ₲ ₡ ₿ ₫ ⃀ ₺ ₮ ₥,
  the negations ≠ ≢ ≁ ≄ ≇ ≉ ≮ ≯ ≰ ≱ ≨ ≩ ⊄ ⊅ ⊈ ⊉ ∉ ∌ ⊬ ⊭ ∤ ∦ ∄, the struck
  arrows ↚ ↛ ↮ ⇍ ⇎ ⇏) is as thick at every heavier weight as at the
  Regular (1.007 to 1.013 held them from 600, and many not at all), and
  is finished on its own and joined to the finished letter: no corner
  rule runs over the junction, so nothing fills in round it as the
  letter grows, and the letter under it is the letter (the g in ǥ is
  the g). At Black the bars read as bars: Ѣ's clear of its bowl, Ӿ's and
  ӿ's past their diagonals, € ¥ ₦ ₩ ₴'s pairs apart, ≢ ≇'s bars beside
  the slash. Ҟ's bar sits in the V between stem and arm, which the K's
  own growth closes from below: it rises with the weight to stay in the
  open, to the top of the stem at Black. The squint rule no longer thins
  a pair of bars under the Regular's.
- In the italic, a letter's corner an added stroke covers in part is
  curved as the letter's own and cut where the stroke passes over it:
  ǥ's hook bend is the g's curve under the bar at every weight (it had
  stayed straight and snapped round at 648), and Ø's O keeps four round
  corners under the slash. The variable italic does the same.
- A letter stamped into another glyph is the letter, in Arris Mono too.
  Its finished ink is kept as it was finished wherever it stands apart;
  until now any clip sent it round the corner rule a second time, and
  every Mono glyph has a clip (its cell), as has ø (its slash's). So in
  Mono ǿ's ø was not ø, đ's d not d, ¢'s c not c (60 to 75 glyphs a
  font: Ø ø Ǿ ǿ Đ đ Ð ǥ ħ ŧ ł ľ ŉ IJ ij ẁ ẃ ẅ ŵ, the Greek letters with
  tonos, the fractions, ¢ ¥ ₫ ₥ ℃ ℅ ℏ and their kin; in the italic ĝ ğ
  ġ ģ ǧ ǵ Ŕ Ŗ Ř too), and in Arris Ø ø Ǿ ǿ's O and o were not O and o
  from Thin to ExtraBold.
  The second finish was not only wrong but unsteady: at Mono Bold ǿ's
  slash junction came out one way or the other on the last bits of a
  float, and two builds of the same code differed.
- ≨ ≩ ⊊ ⊋: a stacked sign measures a stroke laid over one of its parts
  as that part's ink, so the chevron or the set sign stands the equal
  sign's white above the slash's top. ≨ ≩ have ≤'s chevron (1.013 had
  counted the slash twice and shrunk the chevron by it); ⊊ ⊋ had left
  only 15 to 60 units between the slash and the ⊂, and keep ⊆'s white
  now. The slash reaches past the bar as at the Regular, so the signs
  are no taller than 1.013's.
- Italic R: its leg stands back so the bowl keeps its round to Black.
- The cedilla keeps its hook to Black (Ç ç Ş ş Ţ ţ and the rest): the
  notch under the letter is a white gap and two corner breaks wide.
- ð keeps its bar to Black, clear of the bowl.
- Arris Mono Narrow is recognised as its own cut by every rule that reads
  the cut. Its ligatures had spaced each heavy weight as its own Regular
  and spread to a cell a character from SemiBold (<<< 119 units wider at
  Bold, ..= 92, ::: 83); they space as Arris Mono's do now. Its added
  strokes hold, and its white rules compare with its lighter weights.
- A sign the white rule or the topology lock lightens keeps its added
  strokes' hold (⇎'s strike had jumped from 89 units to 116 at 601).
- Variable fonts: the switches between the two forms of $ and ¢
  compile under `rlig`, not `rvrn` (run before every other feature,
  and mishandled by some Adobe apps). `tools/vf_switch_check.py` shapes
  every switched glyph one unit either side of every threshold.
- Release checks: OTS on every font, a gate; fontTools'
  `varLib.interpolatable`, shaperglot and Fontspector as reports.
- Licences: the code (engine, tools, tests, documentation) is MIT; the
  fonts and the glyph drawings stay OFL. skia-pathops, never imported,
  is no longer a dependency.

## 1.013

- The rest of the math pieces, 22 new glyphs. ⎰ ⎱, two-line braces: each
  end runs on the brace's 45 degrees to its line's edge, so stacked they
  close into the point where the lines meet, and turned half round each
  serves its other use. ⎲ ⎳, the two-line summation: ∑ split where its
  lines meet. ⎸ ⎹ ⏐ ⎯ ⎷ ⎺ ⎻ ⎼ ⎽, terminal cells: the box lines at the
  cell's edges, the vertical extension where | stands, the horizontal
  extension on the operators' axis (it meets an arrow's shaft), the
  radical's foot with its upright at the right edge where ⎹ carries it
  on, the VT100's scan lines. ⏜ ⏝ ⏞ ⏟ ⏠ ⏡ ⎴ ⎵ ⎶: the parenthesis, brace,
  tortoise shell and square bracket turned on their sides, as long as the
  upright brackets are tall, in the line's margin above the cap height or
  below the baseline, where math fonts set them. Upright in the italic,
  as the other pieces are.
- The bracket and integral pieces (⎛ to ⎭, ⌠ ⎮ ⌡) run exactly to the
  line and are cut square there, as box drawing's lines are. They ran a
  break past it and were cut there, the next line's piece meant to cover
  the chamfers: drawn and smoothed one by one, the two chamfers left a
  nick at every join, wider with the weight, and with any more room
  between lines than the font's own (an editor's 1.2) the pieces stood
  apart, each end chamfered, and in the italic rounded. Now the next piece
  continues the stem with no notch, and ⎪ meets the line where │ does.
  Only their free ends (a paren's turn, a brace's point, an integral's
  hooks) are cut as Arris cuts.
- Nothing else changes. Every static font against 1.012's, glyph by
  glyph, upright and italic at all nine weights: the 22 bracket and
  integral pieces move, the 22 new pieces are added, and no other glyph
  moves by as much as a unit.

## 1.012

- Arris Mono Narrow, a new family beside Arris Mono, in the same six
  weights, each with its italic. The same 600-unit cell, so columns and
  line lengths are the same as Arris Mono's, and the same strokes; its
  letters and figures are drawn in a body of 7.8 modules instead of 9 to
  9.5, so about a fifth of every cell is white at every weight (Arris Mono
  leaves a tenth at Regular and a twentieth at Bold; Fira Code a quarter),
  and two lowercase letters side by side keep twice Arris Mono's white
  between them. No two letters or figures come near touching at any
  weight, upright or italic: two-thirds of a module apart at the closest.
  The letters wide by nature (m w M W, æ œ, Ж Ш Ю, ω and the rest drawn 11
  modules wide or more at the Regular) are drawn as wide as Arris Mono
  draws them, so their counters stay open. The arch letters n h r u are a
  little wider than the body, 8.4 modules, so the shoulder keeps Arris
  Mono's notch where it leaves the stem and the r its arm; what is made
  from them (ñ ŕ ĥ ü ǖ ɲ, the Bulgarian п и й, their italics) goes with
  them. Each weight from Regular up is drawn 50 lighter than its name
  (the Regular at 350, the Bold at 650; the Light as it is), so in a
  terminal, light on dark, its Regular puts as much ink in a cell as Fira
  Code's Regular; the weight classes are its names'. Every ligature, run
  and optional set of Arris Mono is in it (`uv run python
  tools/build_fonts.py all mono narrow`, with `italic` for the italics;
  `params.MONO_NARROW`, `draw.ARCH_MODULES`, `instances.narrow_weight`).
- Arris Mono, Arris, Arris Watch and the variable fonts are unchanged.

## 1.011

- Arris Mono sets every ligature Fira Code sets by default, 105 in all,
  each one gesture in Arris's own strokes: a character keeps its place and
  its drawing, and its strokes run on until they meet the next (`[|` `]#`
  `#_(` `#?` `~@` `^=` `</>` …). `www`, `??` and `&&` are joined, as Fira
  joins them; what Fira only sets closer (`!! :: // || << >> /* */ <*> ?.
  ..<` …) is brought together, in the same places at every weight.
- Runs of any length: hyphens, equal signs, underscores and number signs
  are set as one piece to a cell, meeting flush, with the ligatures' own
  heads, tails, pipes and slashes as caps (`---->` `<====>` `|---|` `>=>`
  `<<--` `--|--` `=!==` `####` `____` `_|_`).
- Fira Code's optional sets under its own tags, off by default: `ss07`
  (`=~` `!~` as ≈ ≉), `ss08` (gapped `==` `===` `!=` `!==`), `ss09` (`>>=`
  `<<=` `||=` `|=` as arrows), `ss10` (`Fl Tl fi fj fl ft`), `cv20` (`<=`
  as ⇐), `cv21` and `cv22` (`=<` as ⩽ and as ≤), `cv25` `cv26` `cv32`
  (`.-` `:-` `.=`), `cv27` (`[]` as a box), `cv28` (`{.` `.}`).
- Mono Italic now draws its cursive f, k and y by default (1.010's ss04
  was the f and k, off by default), the underscore running into the f, also
  from the end of a run of underscores (`__f`). `ss04`, "Plain italic f k
  y", gives back the slanted upright's letters; `ss05`, "Underscore apart",
  the underscore as it is.
- The watch's stroke balance eases off past Bold, to three quarters of
  the watch's at Black (`instances.WATCH_TAPER`); SemiBold and everything
  to 750 are unchanged. ŧ ҧ ∂ ϱ ℊ ₰ ϖ Ѫ ₼ ₴ ¢ $ hold steadier along the
  weight.

## 1.010

- Arris Mono in Fira Code's six weights, each with its italic: Light,
  Regular, Retina (450), Medium, SemiBold and Bold (`instances.MONO_WEIGHTS`).
  Every weight keeps one cell, ten modules (600 units), so a Bold word keeps
  a Regular line's grid in an editor or a terminal (the cell had followed
  the figures' width, 578 at Regular, 630 at Bold).
- Mono's outline lock: a Mono glyph whose outline would cross, fold or
  pinch in the cell lightens its strokes as little as clears it (the
  fractions at SemiBold and Bold, ↂ, ∛ ∜, ‰ ‱, ₯ Ɲ Ҋ ↭). In Mono Italic a
  sign set from letters (₷ ⅷ ₧) uses the font's own letters; the wave and
  zigzag arrows settle on a clean lead. No two printable characters touch
  side by side at any weight.
- Mono alignment, after Fira Code (`calt`, on by default): `- + *`
  touching a lowercase letter drop to the lowercase middle (`kebab-case`,
  `x*y`); `:` rises beside a capital or a chevron (`A:B`, `<:`); `x` between
  figures or in `0x` is a times sign (`1920×1080`, `0×FF`).
- Mono Italic: `ss04`, "Cursive italic", the descending f and the looped k
  drawn into the cell; with it `ss05`, "Underscore into the cursive f"
  (`is_fresh` as one line into the f). Both off by default.
- Strokes added to a letter (the bars and slashes of Đ Ħ Ŧ ŧ Ł Ø Ғ Ҟ Ұ ℏ)
  stop gaining weight at SemiBold and are re-placed in the white the
  heavier letter leaves, so they stay visible to Black (`draw.EXTRA_HOLD`).

## 1.009

- Back to 1.007's drawings for every glyph but the italic k. 1.008 held
  the counters of the italic e, æ, ø, Q, the slashed letters, the Cyrillic
  tick and ∅, and the closed-counter thinning, at their area from the
  weight their rule first acted, shrinking with the stem; where a counter
  is small when its rule first acts (the italic e's eye) it shrank to a
  sliver by Black and the letter clogged. The hold stays on the italic
  k's loop alone, with its notch fill: the italic k is 1.008's.
- 1.008's curve at a counter side closed to a point (an edge break
  against a 45-degree edge square to it) is the italic k's alone, marked
  in its chamfer record (`italic.SQUARE`): everywhere, it changed the
  curves of 511 other italic glyphs.
- The italic e's and æ's bar ends are 1.007's again (`Stroke.keep` and
  `geom._kept` removed, with the partial jog closing that was off): the
  lower-left corner turns straight from 825 on the heavy grade, as in
  1.007.
- Checked: all 2,212 glyphs drawn from 1.007's code and from 1.009's at
  19 places (six weights by three grades, and Black at watch 100). The
  upright is 1.007's throughout; the italic is 1.007's but for the k and
  the three built from it (ķ ǩ ₖ), which are 1.008's.
- The drawing cache's key is new (`cache.KEY` v3), so the release draws
  every glyph afresh: in a cache shared with other versions' runs, a row
  that was not 1.009's drawing passed its stamp and stood for the italic
  $ at 600 to 900 on grade 100, watch 25. A trial build of the golden
  glyphs and the k from an empty cache is 1.007's but for the k.
- The nesting check (`arris.steady`) and the two-hour fontbakery jobs stay.

## 1.008

- White that only shrinks. Stack a glyph's weights as slices and its
  white should only taper: a counter at a heavier weight lies inside the
  same counter at a lighter one, so it never grows, never moves outward
  (no notch, flag or slot appearing), and closes but never opens. The
  nesting check, `python -m arris.steady` (`arris.steady`), tests it on a
  built variable font: each counter followed along the weight every ten
  units at five grade-and-watch lines, moved onto the lighter one by the
  translation that leaves least of it outside, and faulted where any part
  lies more than three units outside (or where it opens); `--drawings`
  reads the engine's drawings of named glyphs instead. On 1.007: 109
  italic glyphs and 83 upright (the italic k 19.5 units at 750, Q, ø,
  ε έ, β, $, Д, ⅇ, and the circled and boxed operators and the clocks).
  The release's check job runs it on both variable fonts (an artifact
  beside the topology report). `tests/test_steady.py`.
- The rules that keep white held it to a share of the stem, which grows
  with the stem, so they made a counter larger at every heavier weight:
  the italic k's loop dropped and its counter grew from Bold to 875 on the
  heavy grade, then fell to a diamond at Black where the loop ran out. An
  opening on a counter (`Opening.hold`: the k's loop, the italic e and æ,
  ø and the slashed letters, Q, the Cyrillic tick, ∅) and the
  closed-counter thinning now hold: from the weight of the cut where the
  drawing first falls short of its share, the counter keeps its area there
  times that weight's stem over the current one's (read on the cut's own
  drawings, and in the italic on the curved outline the reader sees).
  Against 1.007's drawings: k 10% growth to 2%, e 8 to 3, æ 10 to 6,
  ъ 17 to 5, љ and њ jumps of 18 to 19% to 7 and 6, б 8 to 3.
- The italic k at the heavy end. Its arm leaves the stem as the n's
  shoulder does, the notch under it a step at the loop's top left, kept as
  it was to about Medium. As the weight grows the arm's diagonal shortens
  and the notch's floor rises to the arch, where the stroke folded and the
  notch opened into a slot in the arch (the flag at 800, the notch at
  775); at Black the arm's level start came out of the stem's back (a nub
  of three points 14 to 17 units apart). Now a 45-degree fill grows across
  the notch from 2.5 breaks under the arch and closes it by half a break,
  and from there the arm starts at the stem's centre
  (`lower.shoulder(notch=False)`): the counter keeps one shape to Black.
- A stroke's end that hides inside another is cut where the other's
  outline runs (`Stroke.keep`, `geom._kept`). The italic e's and æ's bars
  end square, parallel to the bowl's lower-left corner cut, drawn to lie
  on it; drifting with the weight they came out past it by up to eight
  units at Black, a step the cleanup closed at some weights and not at
  others, and the italic curved that corner or cut it straight with it
  (straight from 825 on the heavy grade, 725 at watch 100). The corner is
  curved at every weight now.
- The italic curves an edge break against a 45-degree edge square to it,
  as it did while the axis edge between them was there: a counter whose
  side closed to a point (the k's at 665 on the heavy grade) straightened
  its corner there and curved it again where the side reopened.
- The release's fontbakery jobs have two hours (1.007's upright variable
  font took 59 of its 60 minutes).
- Not yet: the rules capped by nesting (`draw._Nesting`, `ARRIS_NEST=1`),
  proved on a test set (the Q keeps its tail to Black) but off: the
  drawings still spill where geometry, not a rule, moves a counter out
  (ø's bowl corner turns plain at 900, Ҩ's form switches at 860); the
  italic ε έ fold between masters; the symbols' white rule holds white to
  a share of the stroke as the others did.

## 1.007

- The skeleton check, `python -m arris.skeleton` (`arris.skeleton`): a
  glyph's strokes are the letter's intent, and weight an offset of them.
  The check reads the features off the strokes (ink along each segment's
  centreline, white beside it clear of its corners and the strokes it
  meets, each bowl corner present and in the italic curved, each free end
  free, the counters and the pieces of ink counted) and tests each at every
  weight from 100 to 900 at grades −100, 0 and +100 and watch 0 and 100, in
  both styles. A feature may be lost toward Black, once; one lost and
  regained, a counter that appears or a piece of ink that merges with
  weight is a fault, and a feature lost under 500 is listed. Run on 1.005's
  italic it names every flip 1.006 fixed; `tests/test_skeleton.py` keeps a
  core sample passing. The JSON (`--json`) holds every feature's survival,
  for diffing one build against another.
- The topology check, `python -m arris.topology` (`arris.topology`): what
  an Arris outline never does, tested along the axes. Each contour is one
  simple ring that meets no other; no turn is sharper than 150 degrees (a
  fold or a spike); no edge is shorter than a unit; no two parts of a
  contour come nearer than a third of a break without meeting (a pinch, a
  cluster of points). Run on the built variable fonts, every simple glyph
  is read at its own masters, halfway between them on each axis, and along
  the weight every ten units at five grades and three watches, straight
  from the font's variations; `--drawings` reads the engine's drawings at
  the heavy corners of the design space. A crossing is sized by the piece
  it folds wrong (wound backwards, a spike of ink; not at all, a sliver of
  white), so a notch a reader sees ranks above a hairline. On 1.006's
  upright variable font: 680 of 1,787 glyphs cross themselves somewhere
  between their masters, 91 of them by ten units or more (℉ ₘ ҽ ҿ ♧ ₪ Ҏ ð
  ? æ ӡ $ ų ŧ …), 91 at the default grade and watch; the drawings do not.
  The cause is the alignment that makes the masters point-compatible: a
  point it adds sits a fraction of a unit off the outline at a master and
  opens into a wedge between two, and the build's own measure of a
  crossing (its depth, `vf.dense`) sees a long thin wedge as shallow.
  `tests/test_topology.py` holds the check to synthetic folds and a sample
  of drawings. A vertex within two breaks of an edge along its own
  contour is the corner the two make (a notch's flanks, the end chamfers
  of a thin stroke), not a pinch.
- Drawings that adapt where weight closed a feature (docs/DESIGN.md, "A
  feature weight would swallow adapts"). The ŧ's bar reads the t's slot
  and keeps a module of white above and below it, moving and thinning (to
  0.7 of the stroke) as the slot narrows; the fill under its nub left of
  the stem stays half a break clear of the hook's chamfer (landing on it,
  the fill bent the bowl's line, and the italic held the hook's corner
  straight at 600 and curved it again at 800 with the watch's strokes);
  where no white can remain it fills the slot whole, in one piece, and
  runs on past the t's right edge as a bump; and it reads its own outline
  with the topology check, stepping a few units off a coincidence with the
  t's jogs (a hairline fold at 900). 1.006's ŧ was a blob with a hairpin
  fold at 900/+100/100. The hooks of g, y and the italic y thin their
  horizontal to the stack minimum, then deepen into the font's descent (up
  to 70 units) before the slot under the body closes, which at Black it
  did. The ₽'s bar keeps the least white of a sign under the bowl and two
  and a half breaks of foot below it (the fill under the bar and the
  foot's chamfer are parallel diagonals, and a shorter step between them
  the corner rule closes into one line: the chevron of Mono at 700),
  thinning to the stack minimum and then growing the foot down past the
  baseline, 32 units at Black. The ℘'s hook, the j's by intent, was 30
  units wide at Regular and shut at 600: it now stands a stem and the
  least white left of the stem, and far enough out that its two outer
  corners keep a break of flat between them (meeting in a point they held
  the italic's curves straight to 500), the sign growing to the left by as
  much, and it deepens like the g's where its corner would reach the
  bowl's fill. A bar placed by rule can still land on a jog of the letter
  it crosses: `Glyph.settle` draws the first of a few positions, two to
  twelve units apart, that the topology check finds clean.
- The variable fonts' folds (`arris.vf`). 1.006's fonts fold by 40 to 190
  units at their own masters and between them: the build measured a
  self-crossing by its depth, which sees a long thin wedge as shallow; the
  grid nodes it predicts rather than draws were never compared with a
  drawing; the italic's curves, built on the aligned upright rings, open a
  collapsed corner into a loop; and the census its planes come from was
  taken at grade 0 and +100 alone, so a drawing's jump on the other lines
  was interpolated across a hundred units of weight. Now a fold is an
  error of its own size (`measure.fold`, the topology check's measure)
  wherever an alignment is measured: at the check's places, on the dense
  grid, just off each master (where collapsed points open), when a master
  is pruned, and, for the italic, on the curved outlines the font carries
  (`measure.folds`, `italic.prepare_outlines`); the census's planes about
  a jump are brought from ten units of weight apart to one by bisection
  (`glyph._narrowed`), so a jump is a jump and not a wedge a reader can
  land on; and every build ends by reading its own font with the topology
  check (`build/topology.json`). Measured on 1.007's upright variable font:
  of its 750 simple glyphs, 27 still fold by ten units or more somewhere
  between their masters (1.006: 91) and 162 by three or more; the worst are
  ∄ (62 units, at 200/+100/100), ₘ (24, at 400/−50), ⅓ and ⅕ (19, at
  140/+50/100) and ų (17, at 812/0/100); the drawings fold nowhere. These
  lie between masters that are each clean, and a denser measuring grid does
  not move them (a trial of the 26 worst): the alignment's correspondences
  between neighbouring masters are the next work. The italic's numbers are
  in the release's check job (its topology artifact).
- Italic: which edge a bowl's chamfer line claims (`italic._segments`). A
  45-degree line runs on, and the edge nearest where the chamfer was
  recorded can be another's: the K's leg lay behind the Қ's and Җ's
  descender corner at 300/−100 and, claimed, was curved to that corner, a
  lens cut out of the leg; an accent's corner on the line of a corner of
  the letter under it (ř ǒ õ ά ắ, в at one grade) held that corner
  straight at single weights. Further than two breaks from its record a
  chamfer's line now claims only an edge ahead of the record, with ink all
  the way from the record to it: the rest of a chamfer whose start another
  stroke swallowed (the ρ's bowl at its stem, the æ's, the 8's waist at its
  spine), which is what the first skeleton runs had been losing. Faulting
  glyph-styles in the skeleton check 58 → 44, nothing newly lost.

## 1.006 (2026-11-01)

The build, after 1.005 took nine hours of runners for one release:

- The drawing cache stamps each drawing with the modules it came from
  (`arris.cache`: the glyph's module and those it draws with, found as it
  is drawn, widened by their imports, and the engine's drawing modules),
  and reads a stamp against the code as it is now. A change to one glyph
  module redraws that module's glyphs and keeps the rest; before, any
  change under `src/`, a string in the name table included, redrew all
  2,179 glyphs at every master, ninety-five minutes a variable font.
- Fontbakery runs in five jobs side by side, one a family or a variable
  font (about fifteen minutes, from seventy-six in one job); its ital-axis
  check, which wants each italic and its Roman in one run, is made for the
  pairs in the upright jobs.
- A variable font is uploaded and its cache saved as soon as it is
  written; its interpolation check runs in a job of its own on the
  uploaded font and may fail without failing the release.
- The variable-font build is a package, `arris.vf` (`uv run python -m
  arris.vf [italic]`; `tools/build_vf.py` still runs it): the settings, the
  design space, the glyph stages, composites, kerning, encoding, assembly
  and check each a module, `tools/vfdense.py` and `tools/composites.py`
  moved in, and the census planes beside them. A characterization test
  (`tests/test_vf_golden.py`) holds a trial build of nineteen glyphs to a
  golden one, outline for outline and delta for delta; the package's
  matches 1.005's builder exactly. The census the planes come from is
  `python -m arris.vf.census`. The build's own code is outside the drawing
  cache's stamps: a change to it redraws nothing. A `check` workflow runs
  ruff, ty and pytest on pull requests.
- The web fonts are on npm as `@arristype/arris` (WOFF2 and CSS: Arris
  variable, Arris Mono, Arris Watch, and Arris as static weights), and so
  on jsDelivr and unpkg. A published release goes there by itself
  (`.github/workflows/npm.yml`, `tools/npm_package.py`); 1.005 is 1.5.0.

The italic along the weight. The italic curves the upright's bowl corners,
and holds one straight where the geometry beside it has degenerated (a leg
that ran out, two chamfers abutting, a step the slant exposed). 1.005 held
such corners at some weights and not others: the h's and l's feet ended in
a straight cut from 589 to about 740 and a curve either side, the g's and
y's descenders were sharp from 500 to 700, the Ԧ's hook ended in a point at
Bold and a curve at Black, the Ҙ's descender vanished into a belly from
800. A sweep of every italic letter and figure at 44 places each (weights
100–900 at grades −100, 0 and +100 and watch 0 and 100) counted 1,268
weight-dependent holds; the families, and what each is given:

- Exit tails (h l i m n п т …): the tail keeps a flat clear of the jog
  cleanup past its corner (`italic_forms.tail_end`, `TAIL_FLAT`).
- g y д: the bowl's foot meets the descending stem square, without the
  corner rule's fill (`lower.crotch_butt`).
- Curves keep their weight round the bend: the inner curve is drawn on
  shorter legs than its chamfer's (`italic._even_bend`). Quadratic pairs on
  equal legs swelled the Thin o, c and e by a quarter at every bend. Black
  is unchanged.
- A bowl whose inner edge only ends at a sharp point (the e's at its bar,
  the s's at its spine, the j's hook) curves on both edges; held, the e
  straightened from 400 and the s from 250 to 450 (`italic._plan`). A
  bowl's line claims a far segment only when no edge break owns it (the
  y's flag at 850).
- Hooks (Ԧ Ҧ ҧ Ӈ ӈ Ђ ђ Ŋ ŋ Ҕ ҕ Ӄ Ԓ Ӽ, ζ ς Ϛ ϛ): the tail past the corner
  is at least `italic_forms.run_floor` on both of its edges, and a hook's
  arm at least `arm_floor` (`cyrillic_ext.hook_reach`, which the Ԧ and ҧ
  take their width from); the ҧ is drawn as the Ҧ is.
- Beaks (C S J j 3 5 Э Є Ҫ Ҽ Ә and their composites): the inner flank
  under the corner's chamfer is `TAIL_FLAT` breaks longer than the
  upright's one (`figures._flank`), clear of the cleanup that merged it
  with the end's break, and an opening shortens a beak no further than
  that. A small capital's beaks (э з є) are the lowercase c's, chamfered
  at every weight: two of the longer beaks across its height met from 650.
- Cyrillic descenders (Қ Ң Ҷ Ҭ Җ Ҳ Ԥ Ҵ Ӌ Ӷ, the tails Ӊ Ӎ Ӆ Ҋ, Ц Щ): one
  stroke through a small bowl corner into the drop, the cursive ц's, in
  place of two strokes meeting in an L, which the slant showed as a notch.
  The drop still stands a module from its stem, less than a stroke from
  Regular up, so the corner into it is held from about 200: whether the
  italic keeps that step or drops straight from the stem is the next
  decision, with the skeleton check below.
- Drops (Ҙ Ҫ ҫ Ҿ ҿ): the drop meets the foot square and the foot's corners
  take the leg that leaves a flat before it (`cyrillic_ext.drop_leg`).
- The ogonek (ą ę į ų ǫ, capitals): the italic's own, flush with the
  base's right edge where it runs to the baseline, under the bowl where it
  does not, 0.6 of a stem thick (`marks.OGONEK_ITALIC`), its foot at least
  `run_floor`, square to the base. The cedilla meets the base square too.
- Butt lines may be given ends (`geom.ink`): the join is square under the
  mark alone.

All of it in the italic alone: the upright's 2,229 drawings, hashed at six
places before and after, are identical. Still weight-dependent, from 1.005
and left for now: the waists of B (to 300) and 3 8 З Ɛ Ɓ ξ β ß (at Thin),
where the point opens into a flat and the lower corner curves; the k's
loop, round to 350 and sharp into its leg from 400; the æ's e, narrower
than the e, holding its eye's corner to 550; the m's first arch under its
flag at Thin; the shoulder of ʒ Ӡ Ʒ Ǥ ķ into its diagonal, held from about
350; the ӄ's arm reaching its hook's corner from 850; the Ӽ's hook to 300;
the watch-form s at watch 100 to 200; and in the upright, the ç's outline
folds back on itself by eight units at 550 where `_close_jogs` slides a
vertex past its neighbour. Next is a skeleton-fidelity check: the drawing
is the letter's intent, a set of strokes with typed corners and ends, and
weight an offset of it; a check that every feature of the strokes (ink
along each centreline, white beside it, each corner, each free end, each
counter) survives along every axis line, lost toward Black at most once
and never regained, would have named each of these, and will drive what
remains rather than a sweep of held corners.

## 1.005 (2026-10-30)

The variable font between its masters. Sliding the weight at a heavy grade
jumped and went crooked between the masters, and in a smaller way along
the weight axis alone. The causes, and what changed:

- A positive grade fades out from SemiBold to Black (`instances.GRAD_TAPER`):
  at Black it adds nothing, so the heaviest stroke the fonts draw is Black's
  own. A fifth past Black's stroke the drawings had no room (? lost its
  hook's stub, ‡ its bars, $ its counters, some three hundred glyphs in
  all), and the font smeared each change across the weights between its
  masters. A negative grade keeps its full reach.
- The topology lock and the counter thinning are monotone in the weight: a
  weight keeps at least what the next lighter named weight of its cut
  decided. Decided weight by weight on yes-or-no tests, $ lightened to 0.8
  from Bold to 850 and not at 875, ⁜ and several arrows went 1.0, 0.8,
  0.85, 1.0, and @ & § ¥ thinned their bars back and forth.
- The symbol white rule measures a drawing against its own heaviest stroke,
  not the stem's whether it has one or not: « ‹ were lightened, and shrank
  a fifth, from WTCH 60 up at the heavy weights and not at the ends.
- The optical centre's rise comes in by degrees from Thin to about
  ExtraLight; it arrived whole between weights 100 and 110, a kink the font
  drew as a line from Thin to ExtraLight.
- The variable fonts have masters on the grade's ends at 600 and 800 too
  (36 masters, from 28): the taper bends the grade's change at 600, and
  between 400 and 900 everything at a grade was predicted from the ends.
- Ю keeps the white between its stem and bowl at half a stem (an opening):
  at the heavy weights it was a slit, filled at one weight and open at the
  next.
- The build can take a census of where each glyph's drawing jumps
  (`tools/vf_planes.py`) and give the glyph masters just either side.
- ⏭ ⏮: the triangles join the bar instead of touching it. The front
  triangle's tip sat on the bar's edge, one ring or two by the rounding of
  the weight, and a master drawn in the other state could not be aligned;
  the tip now reaches into the bar.

The build's interpolation check, 1.004 to the trial build of these changes
(before ⏭'s): upright, glyph-weights more than 3 units from the drawing
1173 to 867 and points more than 60 units off 190 to 139 (in 82 glyphs to
44); italic 4024 to 2428 and 790 to 520 (215 glyphs to 137). Most of what
remains was ⏭.

## 1.004 (2026-10-30)

- ↻ ↺ redrawn. The head was a full chevron on the ring's top, pointing
  sideways, its lower barb hanging inside a ring barely wider than it: from
  about 250 its white against the ring's top closed into slivers, and the
  ring grew with the weight to make room. The head is now a diagonal
  arrow's, one barb level and one upright, in the ring's top right corner,
  pointing on round it; the ring runs into it down a cut from the top's
  middle toward the right side's. The level barb keeps half a stem of
  white under the ring's top and the right side starts as far below the
  point; where heavy strokes leave no room for both, the cut comes up and
  the right side shortens to a stub on its corner, so nothing meets at
  any weight. In Mono the head is as small as Mono's ring.
- δ keeps the white under its bar. At 45 degrees its neck took as much
  room across as the bar, and from about 450 heavier strokes filled that
  white. The neck is now an opening the engine keeps (DESIGN.md, "Openings
  stay open"): 45 degrees through Medium, standing up toward the 7's 2:1 as
  far as the white needs (0.91 of its run at 600, 0.54 at 900).

## 1.003 (2026-10-28)

- `ss20`, Watch pixels, now lights the time colon too. Between figures,
  `calt`'s time colon (`colon.tf`) becomes `colon.tf.px`: two dots of 2×2
  pixels on rows 3–4 and 8–9 of the twelve, as the watch's big clock lights
  them, the same squares as the pixel figures, upright in the italic.
  `tests/test_heritage.py` checks it against the watch's colon.
- Design notes: section 5 described overshoot and the optical centre as
  Arris drew them before 23 October. It now describes `draw.OPTICAL` as
  the fonts have it: round sides that end in a bowl's cut corners
  overshoot by what a blur measures (S, C, 8 and o by 3 units at Regular),
  middles rise until a three-bar letter's top counter is 0.86 of its
  bottom one (B's by 20 units at Light, none at Thin, where the rise yields
  to the stroke floor), and both fade out along the watch axis.

## 1.002 (2026-10-27)

- Variable fonts: the GPU check (`tools/vf_spikes.py`, 7,667 places per
  glyph) found 1.001's sparse layout of masters carrying 675 upright glyphs
  (844 italic) more than 20 units past every master, ✵ by 350 at (825,
  100, 100): the grade's and the watch's changes, measured at three
  weights, added up across the bends of the weight axis. A glyph now keeps
  the font's 28 masters only where they match its drawings at every node
  of the full grid (each weight of the font's masters × GRAD -100, 0, 100
  × WTCH 0, 100) and at the check's places; any other glyph is
  interpolated on that grid (the masters past the font's in the glyph's
  own variations), finer where it is still off. A model over any of the
  grid's nodes is multilinear within the grid's cells, so what holds at
  its nodes holds everywhere between them: on the full grid nothing can
  go past its masters, and each glyph then drops the masters it does not
  need, one at a time, while those left reproduce every one dropped
  within 2 units (and span its box). `tools/vf_compare.py` compares a
  build with a release at the places no build chooses masters from: a
  point more than 60 units off at 86 held-out places upright (1.001: 213)
  and 175 italic (351).
- Symbols: a symbol's separate whites are counted as pieces a disk half a
  stroke across can move about in, not as the union of such disks, which
  joined two whites where disks either side of a pinch overlapped. ∭ was
  lightened from Bold to Heavy (its triangles under the hooks counted as
  one with the whites between the stems) and not at Black, so its advance
  jumped 210 units between 875 and 900; ⇎ ↚ ↛ ⌨ ⁜ « » and others are no
  longer thinned where nothing closes. ↫ ↬ and the Mono semicolon now keep
  a white they have at Regular, lightening at Bold and Black.
- `tools/vf_spikes.py` runs in `tools/rebuild.sh`'s checks.
- Variable fonts still under 9 MB (fontbakery's file size) with all that:
  7.9 MB upright and 8.9 MB italic (1.001: 6.5 and 8.3). Kerning pairs across
  scripts (a Latin letter beside a Cyrillic or Greek one, a glyph's scripts
  being all those its characters are in) are no longer written: shapers
  break text into runs of one script before kerning, so they were never
  applied, and they were 39% of the pairs. Accented letters that are their
  base and marks moved, and .case forms that are their glyph raised, are
  TrueType composites in the variable fonts (`arris.vf.composites`; nested
  ones flattened, fontbakery's nested_components): their variations are
  where their components stand. A glyph drops grid masters
  while those left reproduce each dropped one within 2 units, and its
  deltas are IUP-optimised to the coarsest tolerance (2, 1 or 0.5 units)
  that keeps every node of its grid within 2 units: certified, as a model
  over grid nodes is multilinear within the grid's cells. And a glyph's finer grid is kept
  where it buys the most accuracy per byte (the error it takes off the
  check's and the refinement's places), while the font fits: the build
  makes the font without them, then with the best that fit (`TARGET`).
- Accented letters at a grade: the base was drawn at its own graded width
  and not in the body the font gives it (the ungraded one), so Á's A was
  not the font's A (45 units apart at the heavy grades); it now is. An
  accented letter's body is its base's in every cut: in the italic the
  italic base's (й's breve centred over the italic и), and a body given to
  a composite reaches its base (Mono Ҋ's И narrows for its tail, which
  stood in its stem).
- Italic: a recorded chamfer line is one edge, the nearest where it was
  recorded. A 45-degree line runs on, and another corner's edge could lie
  on it far away (an accent's, on the line of the letter's corner under
  it; one arch of m on the other's): claimed by that corner, the sharp end
  held its curve straight, so á's a was not a's, and Ĉ Õ ê § and the Thin
  m had a corner left sharp.
- A glyph stamped into another as drawn at its parameters, and only moved
  (an accented letter's base, IJ's J, a fraction's figures), keeps its ink
  as it was finished where it stands apart from the other's strokes: the
  corner rule, polish and jog closing run again on it are not idempotent,
  and changed Ć's C by a jog where the accent stood near it, flattened ₯'s
  Δ apex.

## 1.001 (2026-10-26)

- Big yus Ѫ ѫ (`cyrillic.Yusbig`; ѫ its small capital).
- Mono: a letter drawn inside another was cut to a cell of its own in
  1.000, so at Thin ₦ lost both stems, ₣ ₭ Ҋ a stem, ₩ its W. A stamped
  letter is cut at the outer glyph's cell, where it stands in it.
- Mono: a glyph made of a letter and something beside it (a hook, a
  swash, a degree sign, a second spine or stem) squeezed the letter into
  what was left of the cell until its strokes met: Ɓ Ɗ Ƙ Ɲ Ƴ ɲ ƴ, ℛ ℳ ℰ ℱ,
  ℉ ℃, ₻, and Ы ы Ӹ (whose bowl closed even at Regular). The whole glyph
  is now condensed as far as its letter needs to keep its own white
  (`symkit.fit_inner`); ℤ's second spine stands on the side with room.
- Mono Ǿ: the slash of a stamped Ø is cut at the cell before its corners
  are cut (a twisted sliver at Black).
- Mono ₦ ₩ ¥ take one bar where the cell cannot keep a pair's white
  (decided once for the cut, at Black); € ₳ ₱ ₴ ₤ keep their pairs.
- ₹ at Bold and Black: its bars thin again, giving its leg back its
  length. The squint rule decides once per cut whether a glyph thins
  (readings within the raster's precision count as no worse), and never
  acts under the Regular's stem. Bars never thin under the stroke floor.
- Variable fonts: masters are aligned against their neighbours in the
  design space, not all against the Thin (`arris.variable`), and a point a
  master lacks is collapsed onto the neighbour the nearest master puts it
  by. Six masters at the grade-watch corners (wght 100, 400, 900 × GRAD
  ±100 × WTCH 100) carry each glyph's exact drawing where it aligns, else
  the outline the other masters predict: the spikes of ℕ ℚ ӽ, and of Δ Ç Ø
  z ₰ ₯ (up to 440 units off the outline at the corners, where the grade's
  and the watch's changes added up), are gone. The build checks every
  glyph between the masters on and off the axes and at the corners,
  counting a point carried off the outline as well as the mean
  difference; it tries the alternatives where the check fails, keeps the
  best, and runs on a pool of processes.

- Heavier than the Regular, a drawing keeps the Regular's contours and
  counters (the topology lock, `draw`): white closing into a hole, parts
  fusing, a counter filling are undone by lightening the drawing's strokes
  together, as little as it takes (at most to LOCK_MIN). About a hundred
  glyphs had done so somewhere: at the heaviest grade S J G 4 з э є ε m,
  at Black ȩ ş, Mono Q's tail, ↺ ↻, ⋰ ⋱ ⊎ ≰, ↁ ↇ ↈ, ₻.
- A squint rule never does less for a heavier weight than for a lighter
  one of the same cut: ¥'s bars run 78 72 78 81 83 units from Medium to
  Black (were 78 72 112 88 119); ¢ and $ keep their stubs from the weight
  that first takes them.
- The static fonts split a contour that crosses or touches itself into
  its simple loops (α, the superior and fraction 1s, Ȩ ş).
- The variable fonts pair their masters' points by what made each point
  (`geom.ink` names every edge: a stroke's side, a cap, a chamfer, a
  stamped glyph's own edge), and a glyph that still interpolates away
  from its drawings gets masters of its own where it does (its variations
  are kept glyph by glyph).
- `tools/sweep.py`, the regression gate: every glyph in every cut against
  the last release, before every change to the engine.

Checked for 1.001: pytest; fontbakery `check-universal` 0 FAIL, 0 ERROR
for the static, variable and Mono sets; `tools/stroke_scan.py` 92 findings
upright and 158 Mono (218 and 309 before the 1.000 work), none new;
`tools/mono_scan.py`; every glyph's ink against 1.000's (only the changes
above); `tools/sweep.py` against 1.001's first build (every change toward
the Regular's topology but Mono ℚ's pinhole); the variable fonts' check
as in TODO, and fontbakery on them again (0 FAIL, 0 ERROR) after grade
was kept from moving advances by a unit.

## 1.000 checklist (2026-10-25)

| Check | State |
|---|---|
| Licence, copyright, version, fsType | done |
| fontbakery `check-universal`, static and Mono families | 0 FAIL, 0 ERROR |
| fontbakery `check-googlefonts` (Regular) | names fixed; West African Latin missing (TODO) |
| Figures against the watch's pixels (pytest) | pass |
| Heavy counters under the squint | main fusions fixed; the rest listed in TODO |
| Mono glyphs inside their cells | yes (upright; the italic leans by its slant) |
| Variable-font interpolation | see the latest `build/vf_check*.json` and TODO |
| Name clash | no other "Arris" typeface on the major stores (a web search, not a trademark search) |
