# Finding the NFS Unbound car data

`NeedForSpeedUnbound.exe` (v1.0.8.2549) loads at `0x140000000` every time (no
ASLR). The car data lives in 2 MB private pools (`VirtualQuery`: `MEM_PRIVATE`,
size `0x200000`, `PAGE_READWRITE`).

NFS 2015 / Heat pointer chains do **not** work: the chains found with a pointer
scanner change on every game restart (the slots in the module point to objects
that move or change class). The plugin therefore scans the pools at runtime.

## Engine block

Object base `P`:

| Offset | Value |
|---|---|
| `P+0x00` | vtable `0x1443fb670` (module offset `0x43fb670`) |
| `P+0x38` | `0x1443fb858` |
| `P+0x40` | `0x1443fb870` |
| `P+0x48` | `0x100000001` |
| `P+0x36C` | RPM float (`E`) |

Fields relative to `E`:

| Offset | Field |
|---|---|
| `E+0x00` | RPM (idle ~762.46, limiter bounces ~7148) |
| `E-0x3C` | speed in m/s, sign flipped (forward = negative raw). Copy at `E+0x424`; km/h at `E-0x34` and `E+0x42C` |
| `E+0x04` | gear, one byte: `0=R`, `2=1st`, `3=2nd`... (`E+0x05` flag) |
| `E+0x14` | throttle (0..1) |
| `E+0x18` | brake (0..1) |
| `E+0x1C` | handbrake (0..1) |
| `E-0x0C` | 4.2408 (1st gear ratio) |
| `E+0x24` | 4.2328 (final drive) |
| `E+0x0C` | 3252.94 |

AI traffic cars use the same class, so the block is validated and scored with
the player-only fields at `P+0x88`, `P+0xA8`, `P+0xC8`, `P+0x128` (1) and
`P+0x130`, `P+0x138` (`0x330`). When the player block has those as pointers
instead (state dependent), the block with the best score is used.

## Wheel scalar

A single float (rad/s, ~2.27 x speed while rolling, 0 at rest) copied into
several objects. Each copy has the fixed pair `5.0f, 2.0f` right after it:
`[wheel, 5.0f, 2.0f, ...]`. The player's scalar has about 17 copies in the 2 MB
pools, so the plugin groups candidates by value and picks the most repeated
value above the car speed (constant fields like `1.0` are ignored). Its offset
from `E` changes between sessions; do not hardcode it.

Wheel radius for slip: `1 / 2.27 = 0.441 m` (`WheelRadiusMm=441`).

## Police pursuit state

The pursuit light reads one module byte on `NeedForSpeedUnbound.exe`
v1.0.8.2549 (the module always loads at `0x140000000`, no ASLR):

| Address | Value |
|---|---|
| `0x14553bc94` (module offset `0x553bc94`) | `0` free roam, `1` police pursuit active |

The byte turns to `1` during a pursuit and returns to `0` when the pursuit
ends (escaped or busted). If the read fails, the pursuit light stays off. The
safe zone after losing the police is not handled yet: the light returns to the
normal driving colours when this flag clears.

## Notes

- The engine block's fields at `P+0x88..P+0x138` are pointers or small flags
  depending on the game state; do not use them as a fixed chain.
- Handbrake sets `E+0x1C`, not the brake pedal (`E+0x18`). The plugin requires
  the brake pedal for the wheel-lock effect.
- The game has no idle/redline constants in the block; the plugin uses fixed
  `IdleValue=762` and `RedlineValue=7200`.
