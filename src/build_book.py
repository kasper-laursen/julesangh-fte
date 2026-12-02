"""Build the A4 songbook and the source comparison PDF."""
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from itertools import combinations
from pathlib import Path
import argparse
import json
import os
import re
import shutil
import subprocess
import zipfile

from PIL import Image
from pypdf import PdfReader, PdfWriter, Transformation
from pypdf.generic import RectangleObject
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / 'src/source-scores'
BUILD = ROOT / 'build/source-scores'
PDF = ROOT / 'output/pdf/Julesange - A4 med noder.pdf'
CONTROL = ROOT / 'output/pdf/Julesange - A4 kontrol.pdf'
MIDI = ROOT / 'output/midi-melodi'
MIDI_ZIP = MIDI / 'Julesange - 14 melodier MIDI.zip'
MM = 72 / 25.4
WIDTH = 174 * MM
SCORE_SCALE = 0.96
INK = HexColor('#26231F')
RED = HexColor('#D83A3A')
GREEN = HexColor('#315848')
CREAM = HexColor('#FFF8EA')
AUTHOR = 'Familien Laursen-Hey'
BOOK_VERSION = '4.6'
RELEASE_DATE = '2. december 2026'
# The image numbers follow the illustrations in the family's original A5 PDF.
SONG_ILLUSTRATIONS = {5: 3, 6: 4, 8: 5, 9: 6, 10: 7, 11: 8, 12: 9, 14: 10}
INDEX_CATEGORIES = {
    'star': ('Julesalmer', (3, 6, 7, 9, 11, 13)),
    'tree': ('Juleklassikere', (1, 2, 4, 8, 10, 14)),
    'nisse': ('Børnesange', (5, 12)),
}


def register_fonts():
    candidates = [
        ('Georgia', Path('/System/Library/Fonts/Supplemental'),
         'Arial.ttf', 'Georgia.ttf', 'Georgia Bold.ttf'),
        ('Georgia', Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts',
         'arial.ttf', 'georgia.ttf', 'georgiab.ttf'),
        ('DejaVu Serif', Path('/usr/share/fonts/truetype/dejavu'),
         'DejaVuSans.ttf', 'DejaVuSerif.ttf', 'DejaVuSerif-Bold.ttf'),
        ('Liberation Serif', Path('/usr/share/fonts/truetype/liberation2'),
         'LiberationSans-Regular.ttf', 'LiberationSerif-Regular.ttf', 'LiberationSerif-Bold.ttf'),
    ]
    for family, folder, *files in candidates:
        if all((folder / file).is_file() for file in files):
            for name, file in zip(('Heading', 'Body', 'Title'), files):
                pdfmetrics.registerFont(TTFont(name, str(folder / file)))
            return family, folder / files[1]
    raise RuntimeError('Install Arial and Georgia, DejaVu, or Liberation TrueType fonts.')


def crop_engraved_page(target, lilypond, env):
    # LilyPond's cropped export re-stacks systems. Crop the paginated output
    # geometrically so the engraving keeps the paper's vertical spacing.
    gs = shutil.which('gs') or shutil.which('gswin64c') or shutil.which('gswin32c')
    if not gs and os.name == 'nt':
        bundled = Path(lilypond).resolve().parent.parent / 'libexec' / 'gs.exe'
        if bundled.is_file():
            gs = str(bundled)
    if not gs:
        raise RuntimeError('Ghostscript is required to crop the engraved score pages.')

    path = target.with_suffix('.pdf')
    pages = PdfReader(path).pages
    if len(pages) != 1:
        raise ValueError(f'Expected a single engraved page in {path}')
    result = subprocess.run(
        [gs, '-q', '-dBATCH', '-dNOPAUSE', '-sDEVICE=bbox', path.name],
        capture_output=True, text=True, check=True, cwd=path.parent, env=env,
    )
    match = re.search(r'^%%HiResBoundingBox:[ \t]+(.+)$', result.stderr, re.MULTILINE)
    if not match:
        raise RuntimeError(f'Ghostscript did not report the score bounds for {path}')
    left, bottom, right, top = map(float, match[1].split())
    writer = PdfWriter()
    page = writer.add_page(pages[0])
    page.mediabox = RectangleObject((left - 2, bottom - 2, right + 2, top + 2))
    page.cropbox = page.mediabox
    writer.write(target.with_suffix('.cropped.pdf'))


def engrave(source, lyric_font):
    exe = os.environ.get('LILYPOND') or shutil.which('lilypond')
    if not exe and os.name == 'nt':
        exe = next((ROOT / 'build/tools').glob('lilypond-*/bin/lilypond.exe'), None)
    if not exe:
        raise RuntimeError('LilyPond 2.26 is required. Set LILYPOND or add it to PATH.')
    env = os.environ.copy()
    env.setdefault('XDG_CACHE_HOME', str(BUILD / 'cache'))
    family, font_path = lyric_font
    env['SONGBOOK_LYRIC_FAMILY'] = family
    env['SONGBOOK_LYRIC_FONT_FILE'] = font_path.as_posix()
    result = subprocess.run(
        [str(exe), '-dno-point-and-click', '-o', str(BUILD / source.stem), str(source)],
        cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, check=False
    )
    log = result.stdout.decode('utf-8', errors='replace')
    (BUILD / source.with_suffix('.log').name).write_text(log, 'utf-8')
    if result.returncode or any(error in log.lower() for error in (
        'bar check failed', 'unterminated', 'cannot fit music', 'over-full', 'programming error'
    )):
        raise RuntimeError(f'{source.name}\n{log}')
    crop_engraved_page(BUILD / source.stem, exe, env)
    print('Engraved', source.stem, flush=True)


def song_inputs():
    songs = json.loads((ROOT / 'src/lyrics.json').read_text('utf-8'))
    originals = sorted((ROOT / 'assets/scores').glob('[0-9][0-9]-*.png'))
    sources = sorted(SOURCES.glob('[0-9][0-9]-*.ly'))
    if [path.stem for path in originals] != [path.stem for path in sources]:
        raise ValueError('Original and LilyPond filenames must match.')
    if [f"{song['number']:02d}" for song in songs] != [path.name[:2] for path in sources]:
        raise ValueError('Score numbers and song numbers must match in songbook order.')
    return list(zip(songs, originals, sources))


def source_links():
    return json.loads((SOURCES / 'links.json').read_text('utf-8'))


def lyric_blocks(song):
    blocks = []
    for block in song['blocks']:
        lines = list(block['lines'])
        if block['kind'] == 'vers':
            label = f"{block['number']}."
        else:
            label = ''
            prefix = {'chorus': 'Omkvæd', 'songending': 'Slutning'}[block['kind']]
            lines[0] = f'{prefix}: {lines[0]}'
        blocks.append((label, lines))
    return blocks


def lyric_columns(blocks, column_count, size):
    leading = size * 1.25
    gap = 10
    def height(group):
        return sum(len(lines) * leading + gap for _, lines in group) - gap

    candidates = (
        [blocks[a:b] for a, b in zip((0,) + cuts, cuts + (len(blocks),))]
        for cuts in combinations(range(1, len(blocks)), column_count - 1)
    )
    def balance(columns):
        heights = [height(group) for group in columns]
        return max(heights), max(heights) - min(heights)

    groups = min(candidates, key=balance)
    return groups, leading, gap, max(map(height, groups))


def heading(c, text, center, y, width=WIDTH):
    size = 20
    while pdfmetrics.stringWidth(text, 'Title', size) > width:
        size -= 0.5
    c.setFillColor(RED)
    c.setFont('Title', size)
    c.drawCentredString(center, y, text)


def score_page(source):
    path = BUILD / f'{source.stem}.cropped.pdf'
    pages = PdfReader(path).pages
    if len(pages) != 1:
        raise ValueError(f'Expected a single score page in {path}')
    page = pages[0]
    lyric_font = pdfmetrics.getFont('Body').face.name.decode('ascii')
    embedded_fonts = {
        str(font.get_object()['/BaseFont']).lstrip('/').split('+')[-1]
        for font in page['/Resources']['/Font'].values()
    }
    if lyric_font not in embedded_fonts:
        raise ValueError(f'{path.name} lacks {lyric_font}. Rebuild the node PDFs without --skip-scores.')
    return page


def overlay_score(page, score, center, top, width):
    scale = width / float(score.mediabox.width)
    height = float(score.mediabox.height) * scale
    left, bottom = map(float, score.mediabox.lower_left)
    transform = (Transformation().translate(-left, -bottom).scale(scale)
                 .translate(center - width / 2, top - height))
    page.merge_transformed_page(score, transform, over=False)


def credit(song):
    # The arrangement's keys, tempi and time signatures no longer apply.
    heading_text = ' | '.join(song['credit'].split(' | ')[:2])
    if song['number'] == 1:
        return 'Tekst: Mogens Lorentzen | Melodi: Egil Harder'
    if song['number'] == 4:
        return 'Tekst: Peter Faber | Melodi: Emil Horneman (ifølge nodeforlægget)'
    if song['number'] == 7:
        return 'Dansk tekst: Thomas Laub | Melodi: Michael Prætorius (Köln 1599)'
    if song['number'] == 14:
        return 'Melodi: Svensk/dansk folkemelodi'
    return heading_text


def draw_credit_icon(c, icon, x, y):
    if icon == 'pencil':
        path = c.beginPath()
        path.moveTo(x, y)
        path.lineTo(x + 0.9, y + 3)
        path.lineTo(x + 5.9, y + 8)
        path.lineTo(x + 8, y + 5.9)
        path.lineTo(x + 3, y + 0.9)
        path.close()
        c.drawPath(path, fill=1, stroke=0)
    else:
        c.ellipse(x, y, x + 4.8, y + 3, fill=1, stroke=0)
        c.setLineWidth(0.9)
        c.line(x + 4.35, y + 1.45, x + 4.35, y + 8)
        path = c.beginPath()
        path.moveTo(x + 4.35, y + 8)
        path.curveTo(x + 4.8, y + 6.1, x + 7.9, y + 6.7, x + 7.2, y + 3.9)
        c.drawPath(path)


def draw_credits(c, song, center, y):
    roles = {
        'Tekst': ('pencil',),
        'Dansk tekst': ('pencil',),
        'Melodi': ('note',),
        'Tekst og melodi': ('pencil', 'note'),
    }
    size, spacing, icon_width = 9, 15, 10
    items = []
    for segment in credit(song).split(' | '):
        role, separator, name = segment.partition(': ')
        icons = roles.get(role, ())
        if not separator or role == 'Dansk tekst':
            name = segment
        width = len(icons) * icon_width + pdfmetrics.stringWidth(name, 'Heading', size)
        items.append((icons, name, width))

    x = center - (sum(item[2] for item in items) + spacing * (len(items) - 1)) / 2
    c.saveState()
    c.setFillColor(GREEN)
    c.setStrokeColor(GREEN)
    c.setFont('Heading', size)
    for icons, name, width in items:
        for i, icon in enumerate(icons):
            draw_credit_icon(c, icon, x + i * icon_width, y - 0.5)
        c.drawString(x + len(icons) * icon_width, y, name)
        x += width + spacing
    c.restoreState()


def draw_source_link(c, link, x, y):
    label, url = link
    size = 8.5
    width = pdfmetrics.stringWidth(label, 'Heading', size)
    c.setFont('Heading', size)
    c.setFillColor(GREEN)
    c.setStrokeColor(GREEN)
    c.setLineWidth(0.35)
    c.drawString(x, y, label)
    c.line(x, y - 1.2, x + width, y - 1.2)
    c.linkURL(url, (x, y - 2, x + width, y + size), thickness=0)


def draw_song_illustration(c, number, x, lyrics_top, size, column_width, stride,
                           text_width, bottoms):
    image_number = SONG_ILLUSTRATIONS.get(number)
    if image_number is None:
        return

    floor = 16 * MM
    if len(bottoms) == 1:
        left = x + max(text_width + 7 * MM, WIDTH * 0.53)
        width = x + WIDTH - left
        top = lyrics_top + size * 0.72
    else:
        column = max(range(len(bottoms)), key=bottoms.__getitem__)
        left = x + column * stride
        width = column_width
        top = bottoms[column] - 5 * MM

    path = ROOT / 'assets/illustrations' / f'image{image_number}.png'
    with Image.open(path) as original:
        max_width = (75 if number == 14 else 62) * MM
        scale = min(width / original.width, max_width / original.width,
                    (top - floor) / original.height, 76 * MM / original.height)
        image_width = original.width * scale
        image_height = original.height * scale
        if image_width < 22 * MM:
            return

        # Embed a print-resolution copy to keep the PDF small.
        copy = original.convert('RGB')
        copy.thumbnail((round(image_width * 300 / 72), round(image_height * 300 / 72)),
                       Image.Resampling.LANCZOS)
        stream = BytesIO()
        copy.save(stream, format='JPEG', quality=91, subsampling=0)
        stream.seek(0)
        c.drawImage(ImageReader(stream), left + (width - image_width) / 2, top - image_height,
                    width=image_width, height=image_height)


def draw_song(c, song, score, page):
    three_columns = song['number'] == 4
    extra_width = 8 * MM if song['number'] in (4, 12) else 0
    width = WIDTH + extra_width
    x = (22 if page % 2 else 14) * MM - extra_width / 2
    center = x + width / 2
    title_y = A4[1] - 19 * MM
    heading(c, f"{song['number']}. {song['title']}", center, title_y)
    draw_credits(c, song, center, title_y - 18)
    top = title_y - 37
    score_width = float(score.mediabox.width) * SCORE_SCALE
    score_height = float(score.mediabox.height) * SCORE_SCALE
    if score_width > width:
        raise ValueError(f"Music is too wide for {song['title']}")

    columns = 3 if three_columns else song['columns']
    gutter = (3.75 if three_columns else 7) * MM
    column_width = (width - gutter * (columns - 1)) / columns
    stride = column_width + gutter
    blocks = lyric_blocks(song)
    label_width = 12 if three_columns else 14
    longest = max(pdfmetrics.stringWidth(line, 'Body', 1)
                  for _, lines in blocks for line in lines)
    for quarter_points in range(48, 33, -1):
        size = quarter_points / 4
        if label_width + longest * size > column_width:
            continue
        groups, leading, gap, height = lyric_columns(blocks, columns, size)
        if score_height + height <= top - 18 - 15 * MM:
            break
    else:
        raise ValueError(f"Music and unbroken verse lines do not fit for {song['title']}")

    c.setFillColor(INK)
    c.setFont('Body', size)
    lyrics_top = top - score_height - 18
    bottoms = []
    for i, group in enumerate(groups):
        column_left = x + i * stride
        y = lyrics_top
        for label, lines in group:
            if label:
                c.drawString(column_left, y, label)
            for line in lines:
                c.drawString(column_left + label_width, y, line)
                y -= leading
            y -= gap
        bottoms.append(y + gap + leading)
    draw_song_illustration(c, song['number'], x, lyrics_top, size, column_width, stride,
                           label_width + longest * size, bottoms)
    return x + score_width / 2, top, score_width


def footer(c, page, link):
    x = (22 if page % 2 else 14) * MM
    draw_source_link(c, link, x, 8 * MM)
    c.setFillColor(GREEN)
    c.setFont('Body', 9)
    c.drawCentredString(A4[0] / 2, 8 * MM, str(page))


def danish_title_key(title):
    return title.casefold().translate(str.maketrans('æøå', '{|}'))


def draw_index_icon(c, icon, x, y):
    c.saveState()
    c.translate(x, y)
    c.setFillColor(GREEN)
    c.setStrokeColor(GREEN)
    c.setLineWidth(0.85)
    c.setDash()
    if icon == 'star':
        points = [(6, 12), (7.5, 8), (12, 8), (8.5, 5.2), (9.8, 0.8),
                  (6, 3.4), (2.2, 0.8), (3.5, 5.2), (0, 8), (4.5, 8)]
    elif icon == 'tree':
        points = [(6, 12), (9.5, 8), (8.3, 8), (11, 5.2), (9.6, 5.2),
                  (12, 2.4), (7, 2.4), (7, 0.5), (5, 0.5), (5, 2.4),
                  (0, 2.4), (2.4, 5.2), (1, 5.2), (3.7, 8), (2.5, 8)]
    else:
        # A tall, tilted cap and a small beard distinguish the nisse at print size.
        points = [(1.6, 5.5), (9.9, 6.1), (7, 9.5), (10.4, 11.6), (5.8, 11.1)]
        face = c.beginPath()
        face.moveTo(2.7, 5.2)
        face.curveTo(2.1, 2.4, 4.1, 1.7, 6.2, 0.4)
        face.curveTo(8.7, 1.7, 10.1, 3.3, 9, 5.7)
        c.drawPath(face)
        c.circle(6, 3.6, 0.75, fill=1, stroke=0)

    shape = c.beginPath()
    shape.moveTo(*points[0])
    for point in points[1:]:
        shape.lineTo(*point)
    shape.close()
    c.drawPath(shape, fill=1, stroke=0)
    c.restoreState()


def draw_index_legend(c, x, y):
    size = 9
    c.setFont('Heading', size)
    c.setFillColor(GREEN)
    for icon, (label, _) in INDEX_CATEGORIES.items():
        draw_index_icon(c, icon, x, y - 2)
        c.drawString(x + 17, y, label)
        x += 17 + pdfmetrics.stringWidth(label, 'Heading', size) + 10


def draw_song_index(c, title, rows, x, width, heading_y, size, icons=None):
    right = x + width
    gap = 5
    first_row_y = heading_y - 40
    row_step = 31
    heading(c, title, x + width / 2, heading_y, width)
    c.saveState()
    c.setFillColor(INK)
    c.setFont('Body', size)
    c.setStrokeColor(HexColor('#827E75'))
    c.setLineWidth(0.65)
    c.setLineCap(1)
    c.setDash(0.1, 3.1)
    for index, (label, page) in enumerate(rows):
        y = first_row_y - index * row_step
        if icons is not None:
            draw_index_icon(c, icons[page], x - 18, y - 2)
        page_label = str(page)
        c.drawString(x, y, label)
        c.drawRightString(right, y, page_label)
        start = x + pdfmetrics.stringWidth(label, 'Body', size) + gap
        end = right - pdfmetrics.stringWidth(page_label, 'Body', size) - gap
        if start < end:
            c.line(start, y + 1, end, y + 1)
    c.restoreState()
    return first_row_y - (len(rows) - 1) * row_step


def make_book(inputs, scores, links):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    center = A4[0] / 2
    c.setFillColor(CREAM)
    c.rect(0, 0, *A4, fill=1, stroke=0)
    image = ImageReader(str(ROOT / 'assets/illustrations/image1.png'))
    iw, ih = image.getSize()
    width = 122 * MM
    height = width * ih / iw
    image_bottom = A4[1] - 29 * MM - height
    c.drawImage(image, center - width / 2, image_bottom,
                width=width, height=height, mask='auto')
    c.setFillColor(RED)
    c.setFont('Title', 48)
    title_y = image_bottom - 60
    c.drawCentredString(center, title_y, 'Julesange')
    c.setFillColor(GREEN)
    c.setFont('Heading', 16)
    c.drawCentredString(center, title_y - 32, AUTHOR)
    c.showPage()

    songs_by_page = [(song, page) for page, (song, _, _) in enumerate(inputs, 1)]
    contents = [(song['title'], page) for song, page in songs_by_page]
    alphabetic = sorted(songs_by_page, key=lambda row: danish_title_key(row[0]['title']))
    register = [(song['title'], page) for song, page in alphabetic]
    index_gutter = 10 * MM
    index_width = (WIDTH - index_gutter) / 2
    longest_row = max(pdfmetrics.stringWidth(f'{label}{page}', 'Body', 1)
                      for label, page in contents)
    index_size = min(13, (index_width - 12) / longest_row)
    index_left = center - WIDTH / 2
    contents_top = A4[1] - 26 * MM
    category_by_song = {number: icon for icon, (_, numbers) in INDEX_CATEGORIES.items()
                        for number in numbers}
    contents_icons = {page: category_by_song[song['number']] for song, page in songs_by_page}
    contents_bottom = draw_song_index(c, 'Indhold', contents, index_left, index_width,
                                      contents_top, index_size, icons=contents_icons)
    draw_index_legend(c, index_left - 18, contents_bottom - 30)
    draw_song_index(c, 'Sangregister', register, index_left + index_width + index_gutter,
                    index_width, contents_top, index_size)
    c.setFillColor(GREEN)
    c.setFont('Heading', 10)
    c.drawCentredString(center, 18 * MM, f'A4-nodehæfte · Version {BOOK_VERSION} · {RELEASE_DATE}')
    c.showPage()

    placements = []
    for page, ((song, _, source), score) in enumerate(zip(inputs, scores), 1):
        placements.append(draw_song(c, song, score, page))
        footer(c, page, links[source.stem])
        c.showPage()
    c.save()

    book = PdfWriter()
    book.append_pages_from_reader(PdfReader(buffer))
    book.set_page_label(0, 0, prefix='Forside')
    book.set_page_label(1, 1, prefix='Indhold')
    book.set_page_label(2, len(book.pages) - 1, style='/D')
    for index, ((song, _, _), score, placement) in enumerate(zip(inputs, scores, placements), 2):
        overlay_score(book.pages[index], score, *placement)
        book.add_outline_item(song['title'], index)
    return book


def make_control(inputs, scores, book, links):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    center = A4[0] / 2
    placements = []
    for (song, original, source), score in zip(inputs, scores):
        title_y = A4[1] - 19 * MM
        heading(c, f"{song['number']}. {song['title']}", center, title_y)
        image = ImageReader(str(original))
        iw, ih = image.getSize()
        source_ratio = ih / iw
        score_ratio = float(score.mediabox.height) / float(score.mediabox.width)
        source_top = title_y - 42
        width = min(WIDTH, (source_top - 34 - 16 * MM) / (source_ratio + score_ratio))
        source_bottom = source_top - width * source_ratio
        c.setFillColor(GREEN)
        c.setFont('Heading', 9)
        c.drawString(center - width / 2, source_top + 8, 'Originalt nodebillede')
        link = links[source.stem]
        link_width = pdfmetrics.stringWidth(link[0], 'Heading', 8.5)
        draw_source_link(c, link, center + width / 2 - link_width, source_top + 8)
        c.drawImage(image, center - width / 2, source_bottom,
                    width=width, height=width * source_ratio, mask='auto')
        c.setFont('Heading', 9)
        c.drawString(center - width / 2, source_bottom - 20, 'LilyPond-transskription')
        placements.append((center, source_bottom - 34, width))
        c.showPage()
    c.save()

    comparisons = PdfReader(buffer)
    control = PdfWriter()
    for i, ((song, _, _), score, placement) in enumerate(zip(inputs, scores, placements)):
        page = control.add_page(comparisons.pages[i])
        overlay_score(page, score, *placement)
        control.add_page(book.pages[i + 2])
        control.add_outline_item(song['title'], 2 * i)
    return control


def compose(inputs):
    scores = [score_page(source) for _, _, source in inputs]
    links = source_links()
    book = make_book(inputs, scores, links)
    control = make_control(inputs, scores, book, links)
    PDF.parent.mkdir(parents=True, exist_ok=True)
    for writer, path, title in (
        (book, PDF, 'Julesange 2026'),
        (control, CONTROL, 'Julesange 2026 - kontroludgave'),
    ):
        writer.add_metadata({'/Title': title, '/Author': AUTHOR})
        writer.write(path)
        print(f'{path.name}: {len(writer.pages)} A4 pages', flush=True)


def export_midi(inputs):
    files = []
    for song, _, source in inputs:
        midi = BUILD / f'{source.stem}.midi'
        if not midi.exists():
            midi = midi.with_suffix('.mid')
        files.append((midi, MIDI / f"{song['score']}.midi"))
    MIDI.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(MIDI_ZIP, 'w', zipfile.ZIP_DEFLATED) as archive:
        for midi, target in files:
            shutil.copyfile(midi, target)
            archive.write(target, target.name)
    print(f'Exported {len(files)} melody MIDI files', flush=True)


def package():
    out = ROOT / 'output/source/Julesange - A4 kilder.zip'
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as archive:
        for folder in ['src', 'assets']:
            for path in (ROOT / folder).rglob('*'):
                if (path.is_file() and '__pycache__' not in path.parts
                        and path.name != '.DS_Store'):
                    archive.write(path, path.relative_to(ROOT).as_posix())
        for name in ['README.md', 'Makefile', 'requirements.txt']:
            archive.write(ROOT / name, name)
    print('Updated source ZIP', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--skip-scores', action='store_true')
    parser.add_argument('--package', action='store_true')
    parser.add_argument('--package-only', action='store_true')
    args = parser.parse_args()
    if not args.package_only:
        inputs = song_inputs()
        lyric_font = register_fonts()
        BUILD.mkdir(parents=True, exist_ok=True)
        if not args.skip_scores:
            (BUILD / 'cache').mkdir(exist_ok=True)
            with ThreadPoolExecutor(max_workers=2) as pool:
                list(pool.map(lambda source: engrave(source, lyric_font),
                              (source for _, _, source in inputs)))
        compose(inputs)
        export_midi(inputs)
    if args.package or args.package_only:
        package()
