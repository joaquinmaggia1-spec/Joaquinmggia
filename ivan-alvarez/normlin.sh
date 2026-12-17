#!/bin/bash
# normlin.sh in out target_lufs [extra ffmpeg output args...] -> ganancia lineal (sin compresión), limitador sólo en picos
in=$1; out=$2; T=$3; shift 3
I=$(ffmpeg -hide_banner -nostats -i "$in" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep -o "I: *-\?[0-9.]*" | grep -o "\-\?[0-9.]*" | tail -1)
G=$(python3 -c "print(round($T-($I),2))")
ffmpeg -v error -y -i "$in" -af "volume=${G}dB,alimiter=limit=0.89:attack=5:release=60:level=disabled" "$@" "$out"
echo "I=$I gain=${G}dB"
