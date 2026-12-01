#!/usr/bin/env python3
"""Extract the family lyrics while preserving every poetic line break."""
from pathlib import Path
import re
import json

LOCAL_LYRICS = Path(__file__).with_name("lyrics.json")

# title, credit, LilyPond basename, maximum score height, columns, column split,
# lyric font size, baseline skip
SONGS = [
 ("Juletræet med sin pynt","Tekst: Mogens Lorentzen | Melodi: Egil Harder, 1940 | D-dur | 4/4 | Moderato","01-juletraeet-med-sin-pynt",82,2,3,10.5,11.0),
 ("Højt fra træets grønne top","Tekst: Peter Faber | Melodi: Emil Horneman, 1848 | F-dur | 4/4 | Lystigt","02-hoejt-fra-traeets-groenne-top",78,2,4,10.5,11.0),
 ("Dejlig er den himmel blå","Tekst: N.F.S. Grundtvig | Melodi: J.G. Meidell | D-dur | 4/4 | Roligt","03-dejlig-er-den-himmel-blaa",78,2,4,10.5,11.0),
 ("Sikken voldsom trængsel og alarm","Tekst: Peter Faber | Melodi: traditionelt tilskrevet Emil Horneman | F-dur | 3/4","04-sikken-voldsom-traengsel-og-alarm",126,2,4,10.5,11.0),
 ("På loftet sidder nissen med sin julegrød","Tekst: Margrethe Munthe | Melodi: Otto Teich | D-dur | 4/4 | Muntert","05-paa-loftet-sidder-nissen",110,2,2,10.5,11.0),
 ("Glade jul, dejlige jul","Dansk tekst: B.S. Ingemann | Melodi: Franz Xaver Gruber, 1818 | C-dur | 6/8","06-glade-jul-dejlige-jul",78,1,None,10.5,11.0),
 ("En rose så jeg skyde","Dansk tekst: Thomas Laub | Melodi: Michael Prætorius, Köln 1599 | D-dur | skiftende taktarter","07-en-rose-saa-jeg-skyde",104,1,None,10.5,11.0),
 ("O, du dejlige grønne træ","Tekst: Hans Ahlmann | Melodi: Ludolf Nielsen, 1922 | G-dur | 4/4","08-o-du-dejlige-groenne-trae",112,2,3,10.5,11.0),
 ("Det kimer nu til julefest","Tekst: N.F.S. Grundtvig | Melodi: C.C.N. Balle | D-dur | 3/4","09-det-kimer-nu-til-julefest",78,2,5,10.5,11.0),
 ("Der er noget i luften","Tekst og melodi: Vilhelm Gregersen, 1911 | F-dur | 6/8 | Vuggende","10-der-er-noget-i-luften",78,1,None,10.5,11.0),
 ("Julen har bragt velsignet bud","Tekst: B.S. Ingemann | Melodi: C.E.F. Weyse | D-dur | 6/8","11-julen-har-bragt-velsignet-bud",104,2,2,10.5,11.0),
 ("Søren Banjomus","Tekst: Otto Brandenburg | Melodi: traditionel amerikansk | A-dur | 2/4 | Muntert","12-soeren-banjomus",110,2,2,9.5,10.2),
 ("Dejlig er jorden","Dansk tekst: B.S. Ingemann | Schlesisk folkemelodi | D-dur | 4/4 | Højtideligt","13-dejlig-er-jorden",78,1,None,10.5,11.0),
 ("Nu er det jul igen","Traditionel dansk sangleg | G-dur | 3/4 | Rask","14-nu-er-det-jul-igen",78,1,None,10.5,11.0),
]

FIXES = {
    "sorgernes skarer øjne":"sorgernes skarer fløjne",
    "musehulllet":"musehullet", "høre -nyt":"høre nyt",
    "’":"'", "‘":"'", "“":'"', "”":'"',
    "…":"...", "–":"-", "—":"-", "·":"|",
}

def clean(text):
    lines = [" ".join(line.split()) for line in text.splitlines()]
    text = "\n".join(line for line in lines if line).strip()
    for old, new in FIXES.items():
        text = text.replace(old, new)
    return text

def tex_line(text):
    for old, new in [("\\",r"\textbackslash{}"),("&",r"\&"),("%",r"\%"),
                     ("$",r"\$"),("#",r"\#"),("_",r"\_")]:
        text = text.replace(old,new)
    return text

def split_numbered(parts):
    combined = "\n".join(clean(x) for x in parts if clean(x))
    matches = list(re.finditer(r"(?m)^\s*([1-9])\.\s*", combined))
    verses = {}
    for i, match in enumerate(matches):
        end = matches[i+1].start() if i+1 < len(matches) else len(combined)
        verses.setdefault(int(match.group(1)), combined[match.end():end].strip())
    return [verses[n] for n in sorted(verses)]

def cell_parts(table):
    parts, seen = [], set()
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                value = clean(paragraph.text)
                if value and value not in seen:
                    parts.append(value); seen.add(value)
    return parts

def paras(document, indexes):
    return [clean(document.paragraphs[i].text) for i in indexes]

def without_heading(text, heading):
    value = clean(text)
    return re.sub(r"^" + re.escape(heading) + r"\s*", "", value, flags=re.I).strip()

def extract(document):
    out = [
      split_numbered(cell_parts(document.tables[0])),
      split_numbered(cell_parts(document.tables[1])),
      split_numbered(cell_parts(document.tables[2])),
      split_numbered(cell_parts(document.tables[3])+cell_parts(document.tables[4])),
      split_numbered(paras(document,[15,16,17])),
    ]
    duo = cell_parts(document.tables[5])
    rose_title = duo.index("En rose så jeg skyde")
    out.append(split_numbered(duo[:rose_title]))
    out.append(split_numbered(duo[rose_title+1:]))
    out.append(split_numbered(cell_parts(document.tables[6])))
    out.append(split_numbered(cell_parts(document.tables[7])))
    out.append(split_numbered(paras(document,[25,26,27,28])))
    out.append(split_numbered(paras(document,[30,31,32])))
    out.append({
      "refrain": without_heading(document.paragraphs[34].text,"Omkvæd"),
      "verses": [without_heading(document.paragraphs[35].text,"1."),
                  without_heading(document.paragraphs[38].text,"2.")],
      "ending": without_heading(document.paragraphs[39].text,"Omkvæd"),
    })
    last = cell_parts(document.tables[8])
    nu_title = last.index("Nu er det jul igen")
    out.append(split_numbered(last[:nu_title]))
    out.append(last[nu_title+1:])
    return out

def lyric_lines(text):
    return "\n".join(r"\lyricline{%s}" % tex_line(line) for line in clean(text).splitlines())

def verse(number, text):
    return r"\vers{%d}{%s}" % (number, lyric_lines(text))

def standard_blocks(verses):
    return [verse(i+1,v) for i,v in enumerate(verses)]

def lyrics_layout(blocks, columns, split, size, leading):
    if columns == 1:
        return "\n".join([r"\begin{songlyrics}{%.1f}{%.1f}" % (size,leading), "\n".join(blocks), r"\end{songlyrics}"])
    return "\n".join([
        r"\begin{twocollyrics}{%.1f}{%.1f}" % (size,leading),
        "\n".join(blocks[:split]),
        r"\nextlyriccolumn",
        "\n".join(blocks[split:]),
        r"\end{twocollyrics}",
    ])

def page(song,content,number,last=False):
    title,credit,score,height,columns,split,size,leading = song
    if isinstance(content,dict):
        blocks = ([r"\chorus{%s}" % lyric_lines(content["refrain"])] +
                  standard_blocks(content["verses"]) +
                  [r"\songending{%s}" % lyric_lines(content["ending"])])
    else:
        blocks = standard_blocks(content)
    # The exceptionally long "Sikken voldsom..." gets an intentional
    # continuation page. This preserves 10.5 pt lyrics and a readable grand
    # staff without returning to a cramped three-column layout.
    if score == "04-sikken-voldsom-traengsel-og-alarm":
        first = lyrics_layout(blocks[:4],2,2,size,leading)
        continued = lyrics_layout(blocks[4:],1,None,size,leading)
        return "\n".join([
          "% "+title,
          r"\songtitle{%d. %s}{%s}" % (number,tex_line(title),tex_line(credit)),
          r"\score{../build/scores/%s.cropped.pdf}{%dmm}" % (score,height),
          first,
          r"\clearpage",
          r"\songtitle{%d. %s (fortsat)}{Vers 5--7}" % (number,tex_line(title)),
          continued,
          r"\vfill",
        ]) + "\n" + r"\clearpage" + "\n"
    value = "\n".join([
      "% "+title,
      r"\songtitle{%d. %s}{%s}" % (number,tex_line(title),tex_line(credit)),
      r"\score{../build/scores/%s.cropped.pdf}{%dmm}" % (score,height),
      lyrics_layout(blocks,columns,split,size,leading),
    ]) + "\n"
    return value if last else value + "\\clearpage\n"

def main():
    local = json.loads(LOCAL_LYRICS.read_text(encoding="utf-8"))
    content, songs = [], []
    for item, original in zip(local, SONGS):
        songs.append((item['title'], item['credit'], item['score'], original[3],
                      item['columns'], original[5], item['font_size'], item['leading']))
        blocks = item['blocks']
        if item['number'] == 12:
            content.append({'refrain':'\n'.join(blocks[0]['lines']),
                            'verses':['\n'.join(b['lines']) for b in blocks if b['kind']=='vers'],
                            'ending':'\n'.join(blocks[-1]['lines'])})
        else:
            content.append(['\n'.join(b['lines']) for b in blocks])
    if len(content) != 14:
        raise RuntimeError("Expected 14 songs, got %d" % len(content))
    output = Path(__file__).with_name("song-pages.tex")
    output.write_text("\n".join(page(s,c,i+1,i==13) for i,(s,c) in enumerate(zip(songs,content))),encoding="utf-8")
    print("Wrote",output,"with",len(content),"songs and preserved line breaks")

if __name__ == "__main__":
    main()
