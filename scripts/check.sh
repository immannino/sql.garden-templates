#!/bin/sh
# Check every template. Needs sqlgarden with "template check" (or set SQLGARDEN).
cd "$(dirname "$0")/.." || exit 1
bin=${SQLGARDEN:-sqlgarden}
status=0
for dir in templates/*/; do
  dir=${dir%/}
  case ${dir#templates/} in
    *[!a-z0-9-]*) echo "ERROR   $dir: folder names use a-z, 0-9 and -"; status=1 ;;
  esac
  "$bin" template check "$dir" || status=1
done
exit $status
