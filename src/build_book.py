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
INK = HexColor('#26231F')
RED = HexColor('#D83A3A')
GREEN = HexColor('#315848')
CREAM = HexColor('#FFF8EA')
AUTHOR = 'Familien Laursen-Hey'
BOOK_VERSION = '4.2'
RELEASE_DATE = '2. december 2026'
# The image numbers follow the illustrations in the family's original A5 PDF.
SONG_ILLUSTRATIONS = {4: 2, 5: 3, 6: 4, 8: 5, 9: 6, 10: 7, 11: 8, 12: 9, 14: 10}


def register_fonts():
    candidates = [
        (Path('/System/Library/Fonts/Supplemental'),
         'Arial.ttf', 'Arial Bold.ttf', 'Times New Roman.ttf'),
        (Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts',
         'arial.ttf', 'arialbd.ttf', 'times.ttf'),
        (Path('/usr/share/fonts/truetype/dejavu'),
         'DejaVuSans.ttf', 'DejaVuSans-Bold.ttf', 'DejaVuSerif.ttf'),
        (Path('/usr/share/fonts/truetype/liberation2'),
         'LiberationSans-Regular.ttf', 'LiberationSans-Bold.ttf', 'LiberationSerif-Regular.ttf'),
    ]
    for folder, *files in candidates:
        if all((folder / file).is_file() for file in files):
            for name, file in zip(('Heading', 'HeadingBold', 'Body'), files):
                pdfmetrics.registerFont(TTFont(name, str(folder / file)))
            return
    raise RuntimeError('Install Arial and Times New Roman, DejaVu, or Liberation TrueType fonts.')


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


def engrave(source):
    exe = os.environ.get('LILYPOND') or shutil.which('lilypond')
    if not exe and os.name == 'nt':
        exe = next((ROOT / 'build/tools').glob('lilypond-*/bin/lilypond.exe'), None)
    if not exe:
        raise RuntimeError('LilyPond 2.26 is required. Set LILYPOND or add it to PATH.')
    env = os.environ.copy()
    env.setdefault('XDG_CACHE_HOME', str(BUILD / 'cache'))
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
        label = {
            'vers': f"{block['number']}. ",
            'chorus': 'Omkvæd: ',
            'songending': 'Slutning: ',
        }[block['kind']]
        lines = list(block['lines'])
        lines[0] = label + lines[0]
        blocks.append(lines)
    return blocks


def lyric_columns(blocks, column_count, size):
    leading = size + 2.4
    gap = 8
    def height(group):
        return sum(len(lines) * leading + gap for lines in group) - gap

    candidates = (
        [blocks[a:b] for a, b in zip((0,) + cuts, cuts + (len(blocks),))]
        for cuts in combinations(range(1, len(blocks)), column_count - 1)
    )
    def balance(columns):
        heights = [height(group) for group in columns]
        return max(heights), max(heights) - min(heights)

    groups = min(candidates, key=balance)
    return groups, leading, gap, max(map(height, groups))


def heading(c, text, center, y):
    size = 20
    while pdfmetrics.stringWidth(text, 'HeadingBold', size) > WIDTH:
        size -= 0.5
    c.setFillColor(RED)
    c.setFont('HeadingBold', size)
    c.drawCentredString(center, y, text)


def score_page(source):
    path = BUILD / f'{source.stem}.cropped.pdf'
    pages = PdfReader(path).pages
    if len(pages) != 1:
        raise ValueError(f'Expected a single score page in {path}')
    return pages[0]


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


def draw_source_link(c, link, x, y, centered=False):
    label, url = link
    size = 8.5
    width = pdfmetrics.stringWidth(label, 'Heading', size)
    left = x - width / 2 if centered else x
    c.setFont('Heading', size)
    c.setFillColor(GREEN)
    c.setStrokeColor(GREEN)
    c.setLineWidth(0.35)
    c.drawString(left, y, label)
    c.line(left, y - 1.2, left + width, y - 1.2)
    c.linkURL(url, (left, y - 2, left + width, y + size), thickness=0)


def draw_song_illustration(c, number, x, lyrics_top, column_width, stride, text_width, bottoms):
    image_number = SONG_ILLUSTRATIONS.get(number)
    if image_number is None:
        return

    floor = 16 * MM
    center_in_lyrics = len(bottoms) == 1 and number != 14
    if len(bottoms) == 1:
        left = x + text_width + 7 * MM
        width = x + WIDTH - left
        top = lyrics_top + 8
        if center_in_lyrics:
            floor = max(floor, bottoms[0])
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
        if image_width < 30 * MM:
            return

        # Embed a print-resolution copy to keep the PDF small.
        copy = original.convert('RGB')
        copy.thumbnail((round(image_width * 300 / 72), round(image_height * 300 / 72)),
                       Image.Resampling.LANCZOS)
        stream = BytesIO()
        copy.save(stream, format='JPEG', quality=91, subsampling=0)
        stream.seek(0)
        image_y = (top + floor - image_height) / 2 if center_in_lyrics else top - image_height
        c.drawImage(ImageReader(stream), left + (width - image_width) / 2, image_y,
                    width=image_width, height=image_height)


def draw_song(c, song, score, page, link):
    x = (22 if page % 2 else 14) * MM
    center = x + WIDTH / 2
    title_y = A4[1] - 19 * MM
    heading(c, f"{song['number']}. {song['title']}", center, title_y)
    draw_credits(c, song, center, title_y - 18)
    draw_source_link(c, link, center, title_y - 31, centered=True)
    top = title_y - 44
    ratio = float(score.mediabox.height) / float(score.mediabox.width)

    columns = 3 if song['number'] == 4 else song['columns']
    gutter = 6 * MM
    column_width = (WIDTH - gutter * (columns - 1)) / columns
    stride = column_width + gutter
    blocks = lyric_blocks(song)
    longest = max(pdfmetrics.stringWidth(line, 'Body', 1) for block in blocks for line in block)
    for quarter_points in range(44, 35, -1):
        size = quarter_points / 4
        if longest * size > column_width:
            continue
        groups, leading, gap, height = lyric_columns(blocks, columns, size)
        score_width = min(WIDTH, (top - 18 - 15 * MM - height) / ratio)
        if score_width >= 155 * MM:
            break
    else:
        raise ValueError(f"Music and unbroken verse lines do not fit for {song['title']}")

    c.setFillColor(INK)
    c.setFont('Body', size)
    lyrics_top = top - score_width * ratio - 18
    bottoms = []
    for i, group in enumerate(groups):
        y = lyrics_top
        for block in group:
            for line in block:
                c.drawString(x + i * stride, y, line)
                y -= leading
            y -= gap
        bottoms.append(y + gap)
    draw_song_illustration(c, song['number'], x, lyrics_top, column_width, stride,
                           longest * size, bottoms)
    return center, top, score_width


def footer(c, page):
    c.setFillColor(GREEN)
    c.setFont('Body', 9)
    c.drawCentredString(A4[0] / 2, 8 * MM, str(page))


def danish_title_key(title):
    return title.casefold().translate(str.maketrans('æøå', '{|}'))


def draw_song_index(c, title, rows, heading_y):
    x = 14 * MM
    right = x + WIDTH
    size = 11
    gap = 7
    heading(c, title, x + WIDTH / 2, heading_y)
    c.saveState()
    c.setFillColor(INK)
    c.setFont('Body', size)
    c.setStrokeColor(HexColor('#827E75'))
    c.setLineWidth(0.65)
    c.setLineCap(1)
    c.setDash(0.1, 3.1)
    for index, (label, page) in enumerate(rows):
        y = heading_y - 33 - index * 20.5
        page_label = str(page)
        c.drawString(x, y, label)
        c.drawRightString(right, y, page_label)
        start = x + pdfmetrics.stringWidth(label, 'Body', size) + gap
        end = right - pdfmetrics.stringWidth(page_label, 'Body', size) - gap
        if start < end:
            c.line(start, y + 1, end, y + 1)
    c.restoreState()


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
    c.drawImage(image, center - width / 2, A4[1] - 29 * MM - height,
                width=width, height=height, mask='auto')
    c.setFillColor(RED)
    c.setFont('HeadingBold', 38)
    c.drawCentredString(center, 325, 'Julesange')
    c.setFillColor(GREEN)
    c.setFont('Heading', 16)
    c.drawCentredString(center, 290, AUTHOR)
    c.setFont('Heading', 10)
    c.drawCentredString(center, 65, 'A4-nodehæfte | 2026')
    c.drawCentredString(center, 49, f'Version {BOOK_VERSION} · {RELEASE_DATE}')
    c.showPage()

    songs_by_page = [(song, page) for page, (song, _, _) in enumerate(inputs, 1)]
    contents = [(f"{song['number']}. {song['title']}", page) for song, page in songs_by_page]
    alphabetic = sorted(songs_by_page, key=lambda row: danish_title_key(row[0]['title']))
    register = [(f"{song['title']} (nr. {song['number']})", page) for song, page in alphabetic]
    contents_top = A4[1] - 19 * MM
    draw_song_index(c, 'Indhold', contents, contents_top)
    draw_song_index(c, 'Sangregister', register, contents_top - len(contents) * 20.5 - 52)
    c.showPage()

    placements = []
    for page, ((song, _, source), score) in enumerate(zip(inputs, scores), 1):
        placements.append(draw_song(c, song, score, page, links[source.stem]))
        footer(c, page)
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
    register_fonts()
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
        BUILD.mkdir(parents=True, exist_ok=True)
        if not args.skip_scores:
            (BUILD / 'cache').mkdir(exist_ok=True)
            with ThreadPoolExecutor(max_workers=2) as pool:
                list(pool.map(engrave, (source for _, _, source in inputs)))
        compose(inputs)
        export_midi(inputs)
    if args.package or args.package_only:
        package()
