"""Arris Mono's ligatures: what the feature code sets for a string (on a
font of empty glyphs carrying the real Mono feature code), runs whose
pieces meet flush however long, and a sample of the drawings clean."""
from __future__ import annotations

import io
from typing import TYPE_CHECKING

import pytest
from shapely import affinity, union_all

import arris.glyphs  # noqa: F401  (the registry)
from arris.draw import REGISTRY
from arris.font import place
from arris.geom import rings_to_shapely
from arris.glyphs.ligatures import LIGATURES, _gap, _hash, _runs
from arris.instances import mono_weight, narrow_weight, params
from arris.italic import italic
from arris.topology import faults

hb = pytest.importorskip('uharfbuzz')

if TYPE_CHECKING:
    from uharfbuzz import Font


@pytest.fixture(scope='module')
def font():
    from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.ttGlyphPen import TTGlyphPen

    from arris.glyphs.features import fea
    names = ['.notdef'] + [n for n in REGISTRY if not n.endswith(('.ital', '.ss04'))]
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(names)
    fb.setupCharacterMap({s.unicode: n for n, s in REGISTRY.items() if s.unicode and n in names})
    empty = TTGlyphPen(None).glyph()
    fb.setupGlyf({n: empty for n in names})
    fb.setupHorizontalMetrics({n: (600, 0) for n in names})
    fb.setupHorizontalHeader()
    fb.setupNameTable({'familyName': 'Test', 'styleName': 'Regular'})
    fb.setupOS2()
    fb.setupPost()
    addOpenTypeFeaturesFromString(fb.font, fea(mono=True))
    buf = io.BytesIO()
    fb.font.save(buf)
    return hb.Font(hb.Face(buf.getvalue()))


def shape(font, text, **feats):
    b = hb.Buffer()
    b.add_str(text)
    b.guess_segment_properties()
    hb.shape(font, b, feats)
    return [font.glyph_to_string(i.codepoint) for i in b.glyph_infos]


def joined(font, text, **feats):
    """Which characters a ligature or a run took: '^' taken, '.' as typed."""
    return ''.join('^' if g == 'LIG' or '.liga' in g or '.seq.' in g or g.split('.')[-1] in feats else '.'
                   for g in shape(font, text, **feats))


@pytest.mark.parametrize('text, want', [
    ('->', '^^'), ('<==>', '^^^^'), ('--', '^^'), ('[|', '^^'), ('#!', '^^'), ('www', '^^^'),
    ('/*', '^^'), ('<*>', '^^^'), ('..<', '^^^'), ('#_(', '^^^'), (']#', '^^'),
    ('---', '^^^'), ('<--->', '^^^^^'), ('|---|', '^^^^^'), ('====', '^^^^'), ('>=>', '^^^'),
    ('=!=', '^^^'), ('--|--', '^^^^^'), ('<<--', '^^^^'), ('####', '^^^^'), ('____', '^^^^'), ('_|_', '^^^'),
    ('#!/bin', '^^....'),                           # a shebang: the slash after does not stop it
    ('www.example', '^^^........'),                 # www before a dot
    ('wwww', '....'), ('[|]', '...'),                # not inside longer runs of their own
    ('<<<--', '.....'), ('-->>>', '.....'),          # a cap that starts a longer run of its own character
    ('!->', '...'),                                  # ! still guards ordinary operators
    ('x>-1', '....'), ('|-', '..'),                  # one character and one cap: not a run
    ('a-b', '...'), ('=', '.'), ('-', '.'),
])
def test_what_joins(font, text, want):
    assert joined(font, text) == want


def test_rust_attribute_prefixes(font: Font) -> None:
    assert shape(font, '#![no_std]') == ['LIG', 'LIG', 'uni00230021005B.liga', *shape(font, 'no_std]')]
    assert shape(font, '#![', calt=False) == ['numbersign', 'exclam', 'bracketleft']
    assert shape(font, '#[') == ['LIG', 'numbersign_bracketleft.liga']
    assert shape(font, '#!/') == ['LIG', 'numbersign_exclam.liga', 'slash']


@pytest.mark.parametrize('weight', [300, 400, 700])
def test_rust_inner_attribute_breaks_both_bars_around_the_exclamation_stem(weight):
    p = params(mono_weight(weight)).with_(mono=True)
    rings, _ = place('uni00230021005B.liga', p)
    ink = rings_to_shapely(rings)
    _, bars, _ = _hash(p)
    # The lower bar can sit beside the chamfer at the foot of the Bold stem.
    # Both cuts line up with the full stem at the upper bar.
    _, stem, _ = _runs(ink, y=bars[-1][0])
    cut = (stem[0] - _gap(p), stem[1] + _gap(p))
    for y, _ in bars:
        left_bar, _, right_bar = _runs(ink, y=y)
        assert (left_bar[1], right_bar[0]) == pytest.approx(cut, abs=1)


def test_a_run_is_pieces_start_middle_end(font):
    assert shape(font, '<---->') == ['hyphen.seq.s.head'] + ['hyphen.seq.m'] * 4 + ['hyphen.seq.e.head']
    assert shape(font, '==>>') == ['equal.seq.s', 'equal.seq.m', 'LIG', 'equal.seq.e.head2']


@pytest.mark.parametrize('feat, text, want', [
    ('ss07', '=~', ['LIG', 'equal_asciitilde.ss07']),
    ('ss08', '!=', ['LIG', 'exclam_equal.ss08']),
    ('ss09', '|=', ['equal.seq.s.bar', 'equal.seq.e']),
    ('ss09', '>>=', ['LIG', 'equal.seq.s.tail2', 'equal.seq.e']),
    ('ss10', 'fi', ['LIG', 'f_i.ss10']),
    ('cv20', '<=', ['LIG', 'less_equal.cv20']),
    ('cv21', '=<', ['LIG', 'equal_less.cv21']),
    ('cv22', '=<', ['LIG', 'equal_less.cv22']),
    ('cv27', '[]', ['LIG', 'bracketleft_bracketright.cv27']),
    ('cv28', '{.', ['LIG', 'braceleft_period.cv28']),
    ('cv32', '.=', ['LIG', 'period_equal.cv32']),
])
def test_the_optional_sets_are_off_until_asked(font, feat, text, want):
    assert shape(font, text, **{feat: True}) == want
    assert shape(font, text) != want



@pytest.mark.parametrize('pairs', [2, 3, 5])
@pytest.mark.parametrize('calt', [False, True], ids=['calt-off', 'calt-on'])
def test_cv27_joins_adjacent_box_pairs(font: Font, pairs: int, calt: bool) -> None:
    """Adjacent [] groups are separate boxes, not one guarded operator run."""
    text = '[]' * pairs
    assert shape(font, text, cv27=True, calt=calt) == ['LIG', 'bracketleft_bracketright.cv27'] * pairs
    assert shape(font, text, cv27=False, calt=calt) == ['bracketleft', 'bracketright'] * pairs


@pytest.mark.parametrize('calt', [False, True], ids=['calt-off', 'calt-on'])
def test_cv27_beside_exclamation(font: Font, calt: bool) -> None:
    box = ['LIG', 'bracketleft_bracketright.cv27']
    assert shape(font, '![]', calt=calt) == ['exclam', 'bracketleft', 'bracketright']
    assert shape(font, 'vec![];', cv27=True, calt=calt) == ['v', 'e', 'c', 'exclam', *box, 'semicolon']
    assert shape(font, '[]![]', cv27=True, calt=calt) == [*box, 'exclam', *box]
    assert shape(font, '![][]!', cv27=True, calt=calt) == ['exclam', *box, *box, 'exclam']
    for text in ('?[]!', '![]=', '[[]!', '![]]'):
        assert shape(font, text, cv27=True, calt=calt) == shape(font, text, calt=calt)


def test_cv27_respects_calt_ligatures(font: Font) -> None:
    box = ['LIG', 'bracketleft_bracketright.cv27']
    assert shape(font, '#![]', cv27=True) == ['LIG', 'LIG', 'uni00230021005B.liga', 'bracketright']
    assert shape(font, '#![]', cv27=True, calt=False) == ['numbersign', 'exclam', *box]
    assert shape(font, '!![]!=', cv27=True) == ['LIG', 'exclam_exclam.liga', *box, 'LIG', 'exclam_equal.liga']


@pytest.mark.parametrize('narrow', [False, True], ids=['mono', 'narrow'])
@pytest.mark.parametrize('ital', [False, True], ids=['upright', 'italic'])
def test_cv27_exclamation_cells(font: Font, narrow: bool, ital: bool) -> None:
    p = params(narrow_weight(400) if narrow else mono_weight(400)).with_(mono=True, narrow=narrow)
    if ital:
        p = italic(p).with_(cursive=True)
    glyphs = shape(font, '![]', cv27=True)
    assert glyphs == ['exclam', 'LIG', 'bracketleft_bracketright.cv27']
    assert [place(g, p)[1] for g in glyphs] == [600, 600, 600]


@pytest.mark.parametrize('text', ['[[]]', '[[]', '[]]'])
def test_cv27_still_guards_nested_or_unmatched_brackets(font: Font, text: str) -> None:
    assert shape(font, text, cv27=True) == [
        'bracketleft' if c == '[' else 'bracketright' for c in text
    ]


@pytest.mark.parametrize('pairs', [2, 3, 5])
def test_cv27_keeps_one_monospace_advance_per_bracket(font: Font, pairs: int) -> None:
    text = '[]' * pairs
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {'cv27': True})
    assert [pos.x_advance for pos in buf.glyph_positions] == [600] * len(text)


def _line(names, p):
    """The ink of pieces set side by side, a cell apart, as the font sets them."""
    inks, x = [], 0.0
    for n in names:
        if n != 'LIG':
            rings, _ = place(n, p)
            inks.append(affinity.translate(rings_to_shapely(rings), x, 0.0))
        x += p.fig_adv
    return union_all(inks)


@pytest.mark.parametrize('w', [300, 700])
@pytest.mark.parametrize('kind, lines', [('hyphen', 1), ('equal', 2), ('underscore', 1)])
def test_a_run_is_one_line_however_long(kind, lines, w):
    p = params(mono_weight(w)).with_(mono=True)
    ink = _line([f'{kind}.seq.s'] + [f'{kind}.seq.m'] * 3 + [f'{kind}.seq.e'], p)
    assert len(getattr(ink, 'geoms', [ink])) == lines


@pytest.mark.parametrize('name, pieces', [('w_w_w.liga', 1), ('ampersand_ampersand.liga', 1),
                                          ('question_question.liga', 3), ('numbersign_question.liga', 2)])
@pytest.mark.parametrize('w, it', [(300, False), (700, False), (400, True)])
def test_the_joins_are_one_shape(name, pieces, w, it):
    """Fira Code's joins (one contour in its font) are joined here too: the
    w's of `www`, the &'s of `&&`, the ?'s of `??` and `#?` (their dots apart)."""
    p = params(mono_weight(w)).with_(mono=True)
    if it:
        p = italic(p).with_(cursive=True)
    ink = rings_to_shapely(place(name, p)[0])
    assert len(getattr(ink, 'geoms', [ink])) == pieces


@pytest.mark.parametrize('w, it', [(300, False), (700, False), (400, True)])
def test_the_ligatures_and_run_pieces_are_clean(w, it):
    p = params(mono_weight(w)).with_(mono=True)
    if it:
        p = italic(p).with_(cursive=True)
    names = [n for n, _ in LIGATURES] + [n for n in REGISTRY if '.seq.' in n][::3]
    bad = []
    for n in names[::2 if it else 1]:
        rings, _ = place(n, p)
        if faults(rings, p.c, italic=it):
            bad.append(n)
    assert bad == []
