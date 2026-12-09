"""Actualiza en index.html las visualizaciones de YouTube de cada trabajo y el total.

Busca las cifras marcadas con data-views="ID_DE_YOUTUBE" y data-views-total, lee
el número de visualizaciones de cada vídeo en su página de YouTube y escribe la
cifra redondeada hacia abajo a miles ("+63.000"). Si YouTube no responde o da
un número raro, deja la cifra que había. Lo ejecuta a diario
.github/workflows/visualizaciones.yml.
"""
import pathlib
import re
import sys
import urllib.request

INDEX = pathlib.Path(__file__).resolve().parent.parent / 'index.html'
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36',
    'Accept-Language': 'es-ES,es;q=0.9',
    'Cookie': 'CONSENT=YES+1; SOCS=CAI',
}


def parse_shown(text):
    """'+63.000' -> 63000"""
    return int(re.sub(r'\D', '', text) or 0)


def shown(n):
    """63412 -> '+63.000'; por debajo de mil, el número tal cual."""
    if n >= 1000:
        n = n // 1000 * 1000
    return '+' + f'{n:,}'.replace(',', '.')


def fetch_views(video_id):
    req = urllib.request.Request(f'https://www.youtube.com/watch?v={video_id}', headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode('utf-8', 'ignore')
    m = re.search(r'"videoDetails":\{"videoId":"' + re.escape(video_id) + r'".*?"viewCount":"(\d+)"', html, re.S)
    return int(m.group(1)) if m else None


def main():
    s = INDEX.read_text(encoding='utf-8')
    cells = re.findall(r'<dd data-views="([^"]+)">([^<]*)</dd>', s)
    if not cells:
        sys.exit('No hay cifras marcadas con data-views en index.html')

    total = 0
    for vid, old_text in cells:
        old = parse_shown(old_text)
        try:
            views = fetch_views(vid)
        except Exception as e:  # red caída, YouTube bloquea, etc.
            print(f'{vid}: no se pudo leer ({e}); se mantiene {old_text}')
            views = None
        # Las visualizaciones no bajan: si sale menos de lo publicado, algo va mal
        if views is None or views < old:
            if views is not None:
                print(f'{vid}: YouTube da {views}, menos que {old_text}; se mantiene')
            total += old
            continue
        total += views
        new_text = shown(views)
        print(f'{vid}: {views} -> {new_text}')
        s = s.replace(f'<dd data-views="{vid}">{old_text}</dd>', f'<dd data-views="{vid}">{new_text}</dd>')

    s, n = re.subn(r'(<strong data-views-total>)[^<]*(</strong>)', lambda m: m.group(1) + shown(total) + m.group(2), s)
    print(f'Total: {total} -> {shown(total)}' + ('' if n else ' (no hay data-views-total)'))

    if s != INDEX.read_text(encoding='utf-8'):
        INDEX.write_text(s, encoding='utf-8', newline='\n')
        print('index.html actualizado')
    else:
        print('Sin cambios')


if __name__ == '__main__':
    main()
