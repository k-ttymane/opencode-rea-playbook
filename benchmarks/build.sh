#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
mkdir -p build
cc=${CC:-cc}
"$cc" -O0 -g -fno-inline -o build/constant src/constant.c
"$cc" -O0 -g -fno-inline -o build/record src/record.c
"$cc" -O0 -g -fPIC -shared -o build/libscheduler.so src/scheduler.c
"$cc" -O0 -g -fno-inline -o build/overlay src/driver.c -Lbuild -lscheduler -Wl,-rpath,'$ORIGIN'
if command -v strip >/dev/null; then
  cp build/record build/record-stripped
  cp build/constant build/constant-stripped
  cp build/overlay build/overlay-stripped
  cp build/libscheduler.so build/libscheduler-stripped.so
  strip --strip-unneeded build/record-stripped build/constant-stripped build/overlay-stripped build/libscheduler-stripped.so
fi
(cd build && find . -maxdepth 1 -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
printf 'Synthetic ELF fixtures built in %s/build\n' "$PWD"
