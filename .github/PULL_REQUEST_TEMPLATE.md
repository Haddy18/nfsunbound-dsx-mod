## What changes

<!-- What the pull request changes. One change per pull request. -->

## Why

<!-- The bug it fixes, or what it adds. Link the issue if there is one. -->

## Testing

- [ ] `./build.sh` builds without errors.
- [ ] I played it in game with DSX and the effects work (say what you tried: accelerate, shift, brake, crash).
- [ ] For a scan or offset change: `[Telemetry]` in `NFSUnboundDualSenseTriggers.ini` or the anchors in `main.cpp` are updated and I attached the logs from the test session.
- [ ] I updated `docs/nfs-unbound-detection.md` and the README when the change needs it.

Logs from the test session (mod log with `LogTelemetry=1` + helper log):

```
scripts\NFSUnboundDualSenseTriggers.log
%LOCALAPPDATA%\nfsunbound-dsxhelper.log
```
