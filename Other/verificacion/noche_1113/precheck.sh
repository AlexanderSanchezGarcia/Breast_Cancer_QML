#!/bin/sh
# Pass (exit 0) only if the night shift is unfinished and the coordinator looks dead:
#  - some worker finished (salidas/DONE_*) more than 45 min ago and the heartbeat is older than that DONE, or
#  - no heartbeat for 3 h (fallback).
# While the live coordinator waits for workers it cannot touch the heartbeat, so idle time alone must not trigger.
N=/Users/alexander_san/TT/Other/verificacion/noche_1113
[ -f "$N/STOP" ] && exit 1
grep -q '^ESTADO: COMPLETO' "$N/ESTADO.md" && exit 1
now=$(date +%s)
hb=0; [ -f "$N/heartbeat" ] && hb=$(stat -f %m "$N/heartbeat")
[ $(( now - hb )) -gt 10800 ] && exit 0
for d in "$N"/salidas/DONE_*; do
  [ -f "$d" ] || continue
  t=$(stat -f %m "$d")
  [ "$t" -gt "$hb" ] && [ $(( now - t )) -gt 2700 ] && exit 0
done
exit 1
