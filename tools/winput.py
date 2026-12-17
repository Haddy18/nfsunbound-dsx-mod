#!/usr/bin/env python3
"""Tiny Windows helpers: screenshot, focus a window, send keys (for RE sessions)."""
import ctypes, sys, time
from ctypes import wintypes as wt
from PIL import ImageGrab

u32 = ctypes.WinDLL("user32", use_last_error=True)
u32.SetProcessDPIAware()

def windows():
    out = []
    @ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)
    def cb(h, l):
        if u32.IsWindowVisible(h):
            n = u32.GetWindowTextLengthW(h)
            if n:
                buf = ctypes.create_unicode_buffer(n + 1)
                u32.GetWindowTextW(h, buf, n + 1)
                pid = wt.DWORD()
                u32.GetWindowThreadProcessId(h, ctypes.byref(pid))
                out.append((h, pid.value, buf.value))
        return True
    u32.EnumWindows(cb, 0)
    return out

def find(title_sub):
    for h, pid, t in windows():
        if title_sub.lower() in t.lower():
            return h, pid, t
    return None

def focus(h):
    u32.ShowWindow(h, 5)
    u32.keybd_event(0x12, 0, 0, 0); u32.keybd_event(0x12, 0, 2, 0)  # alt tap to allow focus
    u32.SetForegroundWindow(h)

def vk(code, up=False):
    u32.keybd_event(code, 0, 2 if up else 0, 0)

def tap(code, ms=60):
    vk(code); time.sleep(ms/1000); vk(code, True); time.sleep(0.05)

def hold(code, secs):
    vk(code); time.sleep(secs); vk(code, True)

def shot(path):
    ImageGrab.grab().save(path)
    return path

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "list":
        for h, pid, t in windows(): print(hex(h), pid, t)
    elif cmd == "shot":
        shot(sys.argv[2] if len(sys.argv) > 2 else "shot.png")
        print("ok")
    elif cmd == "focus":
        r = find(sys.argv[2]); print(r); 
        if r: focus(r[0])
    elif cmd == "tap":
        r = find(sys.argv[2]); 
        if r: focus(r[0]); time.sleep(0.2)
        for k in sys.argv[3:]:
            tap(int(k, 16))
    elif cmd == "hold":
        r = find(sys.argv[2]); 
        if r: focus(r[0]); time.sleep(0.2)
        hold(int(sys.argv[3], 16), float(sys.argv[4]))

def crop_game(h, out, maxw=1200):
    from ctypes import wintypes as wt
    r = wt.RECT(); u32.GetClientRect(h, ctypes.byref(r))
    pt = wt.POINT(0, 0); u32.ClientToScreen(h, ctypes.byref(pt))
    im = ImageGrab.grab().crop((pt.x, pt.y, pt.x + r.right, pt.y + r.bottom))
    w, hh = im.size
    if w > maxw:
        im = im.resize((maxw, int(hh * maxw / w)))
    im.save(out)
    return im.size
