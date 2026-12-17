#!/usr/bin/env bash
# Build the release zip in dist/ with the plugin, helper, ini and docs.
set -e
cd "$(dirname "$0")"

VERSION="${1:-0.1.0}"
DIST="dist"
NAME="nfsunbound-dsx-$VERSION"
OUT="$DIST/$NAME.zip"
STAGE="$DIST/$NAME"

if [ ! -f build/NFSUnboundDualSenseTriggers.asi ] || [ ! -f build/NFSUnboundDSXHelper.exe ]; then
  echo "run ./build.sh first" >&2
  exit 1
fi

rm -rf "$STAGE" "$OUT"
mkdir -p "$STAGE"
cp build/NFSUnboundDualSenseTriggers.asi "$STAGE/NFSUnboundDualSenseTriggers.asi"
cp build/NFSUnboundDSXHelper.exe "$STAGE/NFSUnboundDSXHelper.exe"
cp NFSUnboundDualSenseTriggers.ini "$STAGE/NFSUnboundDualSenseTriggers.ini"
cp README.md LICENSE "$STAGE/"

python - "$STAGE" "$OUT" <<'PY'
import os, sys, zipfile
stage, out = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(stage):
        for f in sorted(files):
            full = os.path.join(root, f)
            z.write(full, os.path.relpath(full, stage))
print("built", out)
PY
