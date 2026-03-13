# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Lib\antigravity.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 493 bytes
import webbrowser, hashlib
webbrowser.open("https://xkcd.com/353/")

def geohash(latitude, longitude, datedow):
    h = hashlib.md5(datedow).hexdigest()
    p, q = ["%f" % float.fromhex("0." + x) for x in (h[None[:16]], h[16[:32]])]
    print("%d%s %d%s" % (latitude, p[1[:None]], longitude, q[1[:None]]))
