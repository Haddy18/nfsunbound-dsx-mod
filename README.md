# NFS Unbound DSX mod

![Need for Speed Unbound](docs/cover.jpg)

Adaptive triggers, haptics, rumble and lightbar for **Need for Speed Unbound**
on PC, through [DSX](https://store.steampowered.com/app/1812620/DSX/).

Unbound has no stable pointer chain for the car data (it changes on every
restart), so the plugin scans the game's memory pools at runtime to find the
player's engine block and wheel speed. No TrueControllerFix and no direct HID
access.

> **Store support:** the **EA app** and **Steam** versions are supported. Both
> ship the same `NeedForSpeedUnbound.exe` (v1.0.8.2549, same SHA-256).

## What it does

| Input | Effect |
|---|---|
| R2, accelerating | resistance grows with the throttle, and gets firmer on wheelspin |
| R2, rev limiter | a light buzz near the redline |
| L2, braking | resistance grows with the deceleration, and gets firmer when the front wheels lock |
| Gear change | a short blip on both triggers |
| Impacts, wheelspin, wheel lock, gear change, engine | haptics (rumble on a pad without haptics) |
| Lightbar | blue cruising or standing still, green to yellow to red while accelerating with RPM, red braking, red/white blink at the rev limiter |

Everything switches off in menus, on pause, while loading and when standing
still, and the triggers and lightbar return to your DSX profile.

## Requirements

- Need for Speed Unbound on PC (**EA app** or **Steam**,
  `NeedForSpeedUnbound.exe` v1.0.8.2549).
- A **64-bit** ASI loader in the game folder: `dinput8.dll` next to
  `NeedForSpeedUnbound.exe` (for example
  [Ultimate ASI Loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader)). The
  32-bit `dinput8.dll` from the NFS Heat mod does not work here.
- A DualSense for haptics. A DualShock 4 gets rumble instead.
- DSX 3.2 or newer, running.
- In DSX: **Settings → Networking → Mod System** on (or **Incoming UDP** on,
  used as fallback), and the **Xbox** or **PS4** profile for the game. Do not
  use a PS5 profile.
- Steam Input disabled for the game (Properties → Controller → Disable Steam
  Input).

## Install

1. Download `nfsunbound-dsx-0.2.0.zip` from the
   [NexusMods page](https://www.nexusmods.com/needforspeedunbound/mods/688) or
   the [releases page](https://github.com/Haddy18/nfsunbound-dsx-mod/releases).
2. Copy these files into `...\Need for Speed Unbound\scripts\` (on Steam, the
   game folder is `steamapps\common\Excalibur`):
   `NFSUnboundDualSenseTriggers.asi`, `NFSUnboundDSXHelper.exe`,
   `NFSUnboundDualSenseTriggers.ini`.
3. Start the game. There is no key to press and no menu to open.

To remove the mod, delete the three files from `scripts`.

## Verify

- `scripts\NFSUnboundDualSenseTriggers.log`: says the DSX queue is ready, the
  helper started, whether the car block and the wheel scalar were found
  (`car data found`, `wheel scalar`), and whether packets are sent.
- `%LOCALAPPDATA%\nfsunbound-dsxhelper.log`: says pipe or UDP, DSX replies and
  diagnostics.
- DSX Settings → Networking live feed shows packets from `nfsunbound-dsx`.

## If it does not work

Check these in order. After each change, restart DSX and the game.

1. **DSX Mod System.** In DSX open **Settings → Networking** and turn on **Mod
   System** (and **Incoming UDP** as fallback). Turn on adaptive triggers,
   lights and haptics/rumble. DSX must run before the game.
2. **Right controller profile.** In DSX set the profile for this game to
   **Xbox** or **PS4**. Do not use a **PS5** profile: the game does not see
   that virtual controller.
3. **Disable Steam Input.** On Steam, right-click the game → **Properties →
   Controller → Disable Steam Input**. Also turn off Steam controller support
   in **Steam → Settings → Controller** while testing, and any controller
   option inside the game.
4. **Hide the real controller with HidHide.** Without it the game may see both
   the real DualSense and the DSX virtual pad (double input, no effect, or the
   car does not respond). Install HidHide, open its Configuration Client,
   enable **Device Hiding**, select the physical controller, and add DSX and
   `NeedForSpeedUnbound.exe` to the Applications tab. Reconnect the pad. Do
   this once for USB and once for Bluetooth.
5. **Close other controller tools.** DS4Windows, reWASD, JoyShockMapper and
   x360ce must not run together with DSX.
6. **Test with a USB cable.** Use a data cable and check Windows sees the pad
   in `joy.cpl`. Haptics need USB; some effects are limited over Bluetooth.
7. **One controller.** Disconnect extra pads, wheels or joysticks, or select
   your DualSense in DSX. The mod sends to controller index `0`.
8. **Same elevation.** If the game runs as administrator, run DSX as
   administrator too.
9. **Check the logs.** If DSX receives packets but the game has no effects,
   the problem is the profile or Steam Input. If DSX receives nothing, the
   problem is the install or the detection scan. The wheel scalar is found only
   after the car moves faster than 3 m/s once; a game update that moves the
   anchors needs a code change (see
   [docs/nfs-unbound-detection.md](docs/nfs-unbound-detection.md)).
10. **A DualShock 4** has no haptics; the mod sends rumble instead.

To report a bug, open an issue with the **Bug report** template and send both
logs from the same session as text files. Steps and full details are in
[docs/reference.md](docs/reference.md).

## Settings

`NFSUnboundDualSenseTriggers.ini` next to the `.asi` holds every number:
throttle, brake, wheelspin, wheel lock, rev limiter, shift blip, collisions,
smoothing, rumble, lightbar colours, the log and the `[Telemetry]` car data
map. Close the game, edit, start again. Every key is commented in the file;
see [docs/reference.md](docs/reference.md#settings).

## Build and contributing

Build and pull request rules are in
[docs/reference.md](docs/reference.md#build). Bug reports and pull requests
are welcome; keep the code, comments and docs in English.

## Credits

- Trigger effect documentation: Nielk1.
- Effect design informed by Gran Turismo 7, the F1 games,
  [ForzaDualSense](https://github.com/patmagauran/ForzaDualSense) and
  [HorizonHaptics](https://github.com/haritha99ch/HorizonHaptics).
- DSX Mod System helper pattern: the Watch Dogs DSX mod by Haddy18.
- Cover: own screenshot of Need for Speed Unbound. Game art: Electronic Arts /
  Criterion Games. Used only to identify the game.

## License

MIT, see [LICENSE](LICENSE).
