#!/bin/sh
# Pass only if the night shift is unfinished and the coordinator looks dead:
#  - a new clip/report from a worker is >45 min older... i.e. exists, is newer than the heartbeat, and is >45 min old; or
#  - no heartbeat for 3 h.
N=/Users/alexander_san/TT/Other/defensa/noche_1115
M=/Users/alexander_san/TT/Other/defensa/manim
[ -f "$N/STOP" ] && exit 1
grep -q '^ESTADO: COMPLETO' "$N/ESTADO.md" && exit 1
now=$(date +%s); hb=0; [ -f "$N/heartbeat" ] && hb=$(stat -f %m "$N/heartbeat")
[ $(( now - hb )) -gt 10800 ] && exit 0
for f in "$M"/revision/entrelazar_reporte.md "$M"/revision/lectura_z_reporte.md "$M"/revision/lectura_proyectada_reporte.md; do
  [ -f "$f" ] || continue
  t=$(stat -f %m "$f")
  [ "$t" -gt "$hb" ] && [ $(( now - t )) -gt 2700 ] && exit 0
done
exit 1
