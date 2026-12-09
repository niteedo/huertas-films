"""Copia los días ocupados del calendario público de Google a data/disponibilidad.json.

Solo guarda fechas (AAAA-MM-DD), nunca títulos ni detalles de los eventos.
Lo ejecuta cada hora .github/workflows/disponibilidad.yml.
"""
import datetime as dt
import json
import pathlib
import urllib.request

import icalendar
import recurring_ical_events

CALENDAR_ID = '005ac35c1295ee781e7603582f9d76274eb62a4c748abfc65b8f55f706c0b38d@group.calendar.google.com'
ICS_URL = f'https://calendar.google.com/calendar/ical/{CALENDAR_ID.replace("@", "%40")}/public/basic.ics'
TZ = dt.timezone(dt.timedelta(hours=1))  # se corrige abajo con zoneinfo
OUT = pathlib.Path(__file__).resolve().parent.parent / 'data' / 'disponibilidad.json'

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo('Europe/Madrid')
except Exception:  # pragma: no cover
    pass


def local_date(value):
    """Convierte DTSTART/DTEND (fecha o fecha-hora) a fecha de Madrid."""
    if isinstance(value, dt.datetime):
        if value.tzinfo is None:
            value = value.replace(tzinfo=TZ)
        return value.astimezone(TZ).date(), True
    return value, False


def main():
    with urllib.request.urlopen(ICS_URL, timeout=30) as r:
        cal = icalendar.Calendar.from_ical(r.read())

    today = dt.datetime.now(TZ).date()
    until = today + dt.timedelta(days=400)
    busy = set()
    for ev in recurring_ical_events.of(cal).between(today, until):
        if str(ev.get('TRANSP', 'OPAQUE')).upper() == 'TRANSPARENT':
            continue  # eventos marcados como "Disponible" no bloquean
        start, timed = local_date(ev.decoded('DTSTART'))
        end_raw = ev.decoded('DTEND') if ev.get('DTEND') else None
        if end_raw is None:
            end, end_timed = start + dt.timedelta(days=1), False
        else:
            end, end_timed = local_date(end_raw)
            if end_timed:
                # un evento con hora ocupa también el día en que termina
                # (salvo que acabe justo a medianoche)
                local_end = end_raw.astimezone(TZ) if end_raw.tzinfo else end_raw
                if (local_end.hour, local_end.minute) != (0, 0) or end == start:
                    end += dt.timedelta(days=1)
        d = start
        while d < end:
            if today <= d <= until:
                busy.add(d.isoformat())
            d += dt.timedelta(days=1)

    data = {'ocupados': sorted(busy)}
    new = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    if not OUT.exists() or OUT.read_text(encoding='utf-8') != new:
        OUT.write_text(new, encoding='utf-8')
        print(f'Actualizado: {len(busy)} días ocupados')
    else:
        print('Sin cambios')


if __name__ == '__main__':
    main()
