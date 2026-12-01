"""Check the two PDF deliverables against the song list and each other."""
import logging
from zipfile import ZipFile

from PIL import Image, ImageChops
from pypdf import PdfReader

from build_book import (
    BOOK_VERSION, CONTROL, MIDI, MIDI_ZIP, PDF, RELEASE_DATE,
    danish_title_key, lyric_blocks, song_inputs, source_links,
)


def normalize(text):
    return ' '.join(text.split())


def on_white(image):
    image = image.convert('RGBA')
    return Image.alpha_composite(Image.new('RGBA', image.size, 'white'), image).convert('RGB')


def link_targets(page):
    return [str(item.get_object()['/A']['/URI'])
            for item in page.get('/Annots', []) if item.get_object().get('/A')]


def main():
    # PDF text assertions use the embedded book fonts, not score CFF glyphs.
    logging.getLogger('pypdf._cmap').addFilter(
        lambda record: not str(record.msg).startswith('fontTools is required')
    )
    inputs = song_inputs()
    links = source_links()
    book = PdfReader(PDF)
    control = PdfReader(CONTROL)
    assert len(book.pages) == len(inputs) + 2
    assert len(control.pages) == len(inputs) * 2

    assert f'Version {BOOK_VERSION} · {RELEASE_DATE}' in book.pages[0].extract_text()
    contents = book.pages[1].extract_text().splitlines()
    song_rows = [(song, str(page)) for page, (song, _, _) in enumerate(inputs, 1)]
    expected = [line for song, page in song_rows
                for line in (f"{song['number']}. {song['title']}", page)]
    register = [line for song, page in sorted(song_rows, key=lambda row: danish_title_key(row[0]['title']))
                for line in (f"{song['title']} (nr. {song['number']})", page)]
    assert contents == ['Indhold', *expected, 'Sangregister', *register], contents

    assert book.page_labels == ['Forside', 'Indhold', *(page for _, page in song_rows)]

    for index, (song, original, source) in enumerate(inputs):
        comparison, finished = control.pages[2 * index:2 * index + 2]
        book_page = book.pages[index + 2]
        title = f"{song['number']}. {song['title']}"
        comparison_text = comparison.extract_text()
        assert title in comparison_text
        assert 'Originalt nodebillede' in comparison_text
        assert 'LilyPond-transskription' in comparison_text
        assert all(link_targets(page) == [links[source.stem][1]]
                   for page in (comparison, finished, book_page)), title
        assert len(comparison.images) == 1, original
        with Image.open(original) as source:
            expected_image = on_white(source)
        actual_image = on_white(comparison.images[0].image)
        assert actual_image.size == expected_image.size, original
        assert ImageChops.difference(actual_image, expected_image).getbbox() is None, original
        assert finished.get_contents().get_data() == book_page.get_contents().get_data(), title
        finished_lines = [normalize(line) for line in finished.extract_text().splitlines()]
        assert finished_lines[-1] == str(index + 1), title
        line_index = finished_lines.index(title) + 1
        for block in lyric_blocks(song):
            expected_lines = [normalize(line) for line in block]
            line_index = finished_lines.index(expected_lines[0], line_index)
            end = line_index + len(expected_lines)
            assert finished_lines[line_index:end] == expected_lines, (title, block[0])
            line_index = end
    with ZipFile(MIDI_ZIP) as archive:
        names = [f"{song['score']}.midi" for song, _, _ in inputs]
        assert archive.namelist() == names
        for name in names:
            contents = (MIDI / name).read_bytes()
            assert contents.startswith(b'MThd') and b'MTrk' in contents, name
            assert archive.read(name) == contents, name
    print(f'Checked {len(inputs)} sets of source links, PDF pages and MIDI files.')


if __name__ == '__main__':
    main()
