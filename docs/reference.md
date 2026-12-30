# NFS Unbound DSX mod — reference

Settings, how it works, build and contributing. For install and troubleshooting
see the [README](../README.md).

## Settings

`NFSUnboundDualSenseTriggers.ini`, next to the `.asi`, holds every number. The
mod reads it when the game starts, so close the game, edit the file, and start
again. Delete the file, or a line, to use the built-in defaults. `0` is off,
`1` is on. Every key is commented in the file: throttle, brake, wheelspin,
wheel lock, rev limiter, shift blip, collisions, smoothing, rumble, lightbar
colours and the telemetry log (`LogTelemetry=1` writes the car data and the
chosen effects to `NFSUnboundDualSenseTriggers.log` twice a second).
`[Lightbar]` holds the lightbar on/off switch, brightness, the colours
(`IdleColor`, `AccelLowColor`, `AccelMidColor`, `AccelHighColor`, `BrakeColor`,
`LimiterColor`, `LimiterBlinkColor`) as `R,G,B` and the limiter blink
(`LimiterBlink`, `LimiterBlinkHz`).

The strengths are: trigger resistance is 1-8
(`MinResistance`/`MaxResistance` 1..4 on R2, 1..7 on L2, wheelspin +3, wheel
lock towards 8, shift blip 4, rev-limiter buzz 2 at 30 Hz) and the haptics use
the same mix and intensities. `[Telemetry]` holds the Unbound car data map:

```ini
[Telemetry]
; offsets from the engine block address E (the RPM float)
Rpm=0
Speed=-60
SpeedSign=-1
Gear=4
Throttle=20
Brake=24
Handbrake=28
IdleValue=762
RedlineValue=7200
WheelRadiusMm=441
```

The offsets are relative to the engine block address (the RPM float), so they
can be negative. Gear is one byte (`0=R`, `2=1st`, `3=2nd`...). Speed is stored
with the sign flipped (`SpeedSign=-1` gives forward speed in m/s). Unbound
stores no idle/redline constants in the car block, so `IdleValue` and
`RedlineValue` are fixed (idle 762.46; the limiter bounces around 7148, so
7200 avoids a false rev-limiter effect). The wheel speed is a single scalar
(rad/s) copied into several objects; `WheelRadiusMm=441` makes the derived slip
~0 while the wheels roll without slip.

## How the car data is found

The plugin scans every 2 MB private read/write region of the game:

- **Engine block**: object whose vtable is at module offset `0x43fb670` (with
  qwords `0x43fb858` / `0x43fb870` at `+0x38` / `+0x40` and
  `0x100000001` at `+0x48`), and whose player fields at `+0x88`, `+0xA8`,
  `+0xC8`, `+0x128` (value 1) and `+0x130`, `+0x138` (`0x330`) match best.
  RPM is at `block+0x36C`.
- **Wheel scalar**: a float followed by the fixed pair `5.0f, 2.0f`. The
  player's value is copied about 17 times, so the most repeated value above
  the car speed wins (constant fields like `1.0` are ignored). Finding it needs
  the car to move faster than 3 m/s once.

Full notes, addresses and the other fields of the car block (throttle, brake,
handbrake, gear, speed copies) are in
[docs/nfs-unbound-detection.md](nfs-unbound-detection.md).

## How it works

- A background thread scans the game's pools to find the player's engine block
  and the wheel scalar, reads the car data, and derives the trigger effects
  and rumble.
- Packets go through shared memory (`Local\NFSUnboundDsxQueue`) to
  `NFSUnboundDSXHelper.exe`, a separate process, because DSX ignores trigger
  packets sent from inside the game process. The plugin starts the helper when
  the game starts.
- While accelerating, the lightbar colour is interpolated from green at low
  RPM to yellow in the middle and red at the redline, and it blinks between
  red and white at the rev limiter. The colour changes are sent at most 30
  times a second to keep the gradient smooth.
- The helper sends `TriggerUpdate`, `Haptics` and `RGBUpdate` packets to DSX
  through the mod pipe (`\\.\pipe\DSX.Mod.v1`) and falls back to UDP with the
  port from `DSX_UDP_PortNumber.txt` (6969 by default). On a pad without haptics
  (a DualShock 4) it sends `Rumble` (type 9) instead. It sends a keep-alive
  every second, and sends `ResetToUserSettings` when the game closes or while
  paused, so the triggers and the lightbar go back to your DSX profile.

## Verify lines

- `scripts\NFSUnboundDualSenseTriggers.log`: says the DSX queue is ready, the
  helper started, whether the car block and the wheel scalar were found
  (`car data found`, `wheel scalar`), and whether packets are sent.
- `%LOCALAPPDATA%\nfsunbound-dsxhelper.log`: says pipe or UDP, DSX replies and
  diagnostics.

## Build

```bash
./build.sh              # -> build/NFSUnboundDualSenseTriggers.asi and build/NFSUnboundDSXHelper.exe
./package.sh 0.2.0      # -> dist/nfsunbound-dsx-0.2.0.zip
```

Needs MinGW-w64 (`x86_64-w64-mingw32-g++` and `x86_64-w64-mingw32-gcc`), for
example: `winget install BrechtSanders.WinLibs.POSIX.UCRT`.

There is no automated test suite: the only end-to-end check is a game session
with DSX, the logs, and the DSX **Settings → Networking** live feed.

## Contributing

Bug reports, fixes, new effects and updates for other game builds are welcome.
Open an issue before a larger change, so the approach stays in one line.

### Report a bug or a mod that does not work

Open an issue with the **Bug report** template. Send logs as text or files, not
screenshots, and send both from the **same game session**:

- `scripts\NFSUnboundDualSenseTriggers.log` (in the game folder, next to the `.asi`)
- `%LOCALAPPDATA%\nfsunbound-dsxhelper.log`

Before you start:

1. Close the game and delete both log files.
2. In `NFSUnboundDualSenseTriggers.ini` set `LogTelemetry=1`.
3. Start DSX (**Settings → Networking → Mod System** on, **Xbox** or **PS4**
   profile for the game, not PS5), then the game.
4. Drive 2-3 minutes: accelerate, shift, brake to a stop, hit something.
5. Close the game and send both logs with the issue. Say the game version and
   store, mod version, DSX version, controller model and whether Steam Input is
   off.

### Pull requests

- One change per pull request. Say what it changes and why.
- The car block and wheel scalar are found by scanning memory at runtime (the
  chains change on every restart). The offsets are in `[Telemetry]` in
  `NFSUnboundDualSenseTriggers.ini`; the scan and the anchors are described in
  [docs/nfs-unbound-detection.md](nfs-unbound-detection.md). A game update
  that moves the anchors needs a code change.
- Play the change in game with DSX and send the logs from that session.
- New tunables go in the `.ini` comments, the built-in defaults in the code and
  the Settings section above.
- Keep the code, comments and docs in English.
- Contributions are MIT-licensed, like this project.
