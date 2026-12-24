"""高清像素素材公共画笔。所有坐标都是 2 倍像素；光源统一在左上。"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'public'

INK = '#2a2b46'


def rgb(c):
    if isinstance(c, str):
        c = c.lstrip('#')
        return tuple(int(c[i:i + 2], 16) for i in range(0, len(c), 2))
    return tuple(c)


def mix(a, b, t):
    a, b = rgb(a), rgb(b)
    return tuple(int(round(u + (v - u) * t)) for u, v in zip(a, b))


class Canvas:
    def __init__(self, w, h, seed=7):
        self.w, self.h = w, h
        self.im = Image.new('RGBA', (w, h))
        self.d = ImageDraw.Draw(self.im)
        self.r = random.Random(seed)

    # ---- 基本图形（均为硬边） ----
    def rect(self, x, y, w, h, f):
        if w >= 1 and h >= 1:
            self.d.rectangle((int(x), int(y), int(x + w) - 1, int(y + h) - 1), rgb(f))

    def poly(self, pts, f, o=None):
        self.d.polygon([(int(round(x)), int(round(y))) for x, y in pts], rgb(f),
                       rgb(o) if o else None)

    def line(self, pts, f, w=1):
        self.d.line([(int(round(x)), int(round(y))) for x, y in pts], rgb(f), int(w), joint='curve')

    def ell(self, cx, cy, rx, ry, f):
        self.d.ellipse((int(round(cx - rx)), int(round(cy - ry)),
                        int(round(cx + rx)), int(round(cy + ry))), rgb(f))

    def cap(self, p, q, w, f):
        """圆头粗线，用来画四肢和树干。"""
        self.line([p, q], f, w)
        for x, y in (p, q):
            self.ell(x, y, (w - 1) / 2, (w - 1) / 2, f)

    def px(self, x, y, f):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.im.putpixel((x, y), rgb(f) if len(rgb(f)) == 4 else rgb(f) + (255,))

    # ---- 合成 ----
    def paste(self, other, x, y):
        im = other.im if isinstance(other, Canvas) else other
        layer = Image.new('RGBA', (self.w, self.h))
        layer.paste(im, (int(x), int(y)))
        self.im.alpha_composite(layer)
        self.d = ImageDraw.Draw(self.im)

    def glaze(self, pts, color, alpha):
        layer = Image.new('RGBA', (self.w, self.h))
        ImageDraw.Draw(layer).polygon(pts, rgb(color) + (alpha,))
        self.im.alpha_composite(layer)
        self.d = ImageDraw.Draw(self.im)

    def halo(self, cx, cy, rad, color, strength=150):
        yy, xx = np.mgrid[:self.h, :self.w]
        a = np.clip(1 - np.hypot(xx - cx, yy - cy) / rad, 0, 1) ** 2 * strength
        layer = np.zeros((self.h, self.w, 4), np.uint8)
        layer[..., :3] = rgb(color)
        layer[..., 3] = a.astype(np.uint8)
        self.im.alpha_composite(Image.fromarray(layer, 'RGBA'))
        self.d = ImageDraw.Draw(self.im)

    def vgrad(self, y0, y1, stops):
        """stops: [(0~1, color)]，逐行渐变。"""
        for y in range(y0, y1):
            t = (y - y0) / max(1, y1 - y0 - 1)
            for (a, ca), (b, cb) in zip(stops, stops[1:]):
                if a <= t <= b:
                    self.rect(0, y, self.w, 1, mix(ca, cb, (t - a) / max(1e-6, b - a)))
                    break

    def outline(self, color=INK, soft=0.55):
        """选择性描边：外圈 1px，颜色取相邻像素压暗，比纯黑描边柔和。"""
        a = np.pad(np.array(self.im), ((1, 1), (1, 1), (0, 0)))
        solid = a[..., 3] > 128
        out = a.copy()
        ink = np.array(rgb(color), float)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            near = np.roll(solid, (dy, dx), (0, 1))
            col = np.roll(a, (dy, dx), (0, 1))[..., :3]
            m = near & ~solid & (out[..., 3] <= 128)
            out[m, :3] = (col[m] * (1 - soft) + ink * soft).astype(np.uint8)
            out[m, 3] = 255
        self.im = Image.fromarray(out[1:-1, 1:-1], 'RGBA')
        self.d = ImageDraw.Draw(self.im)

    def save(self, name):
        self.im.save(OUT / f'{name}.png', optimize=True)


# ---- 植被与云 ----
LEAF = {
    'summer': ['#1f4a4c', '#2d6a4f', '#468a4c', '#72ad4c', '#b7d35d'],
    'deep': ['#17383f', '#20544a', '#2f7350', '#4f9456', '#8fbc5a'],
    'autumn': ['#6d2f3f', '#a4452f', '#d4672b', '#f0932f', '#ffcb52'],
    'gold': ['#7a4a35', '#b16f2e', '#dc9a2f', '#f4bf3c', '#ffe37a'],
    'willow': ['#285048', '#3f7349', '#669a45', '#93bd4b', '#c8dc6a'],
    'pink': ['#8a4668', '#c2638a', '#e88aa8', '#f8b4c4', '#ffdfe2'],
}


def foliage(cv, cx, cy, rx, ry, kind='summer', leaf=None):
    """成簇树叶：先铺暗部，再按受光方向叠亮色叶片。"""
    pal = LEAF[kind]
    r = cv.r
    s = leaf or max(2, int(min(rx, ry) * 0.2))
    cv.ell(cx, cy + 1, rx * 0.86, ry * 0.86, pal[0])
    n = int(rx * ry / (s * s) * 2.6) + 8
    pts = []
    for _ in range(n):
        ang, rad = r.random() * math.tau, math.sqrt(r.random())
        pts.append((cx + math.cos(ang) * rad * rx * 0.92, cy + math.sin(ang) * rad * ry * 0.9))
    pts.sort(key=lambda p: p[1])
    for x, y in pts:
        light = -((x - cx) / rx) * 0.55 - ((y - cy) / ry) * 0.85 + r.uniform(-0.3, 0.3)
        k = 1 if light < -0.15 else 2 if light < 0.45 else 3
        cv.ell(x, y, s, s * 0.8, pal[k - 1])
        cv.ell(x - s * 0.2, y - s * 0.25, s * 0.7, s * 0.55, pal[k])
        if k == 3 and light > 0.75 and r.random() < 0.55:
            cv.rect(x - s * 0.5, y - s * 0.6, max(1, s * 0.6), max(1, s * 0.35), pal[4])


def work_frames():
    """实习工位，264x176（逻辑 132x88）。0/1/2 循环打字。"""
    for j in range(6):
        cv = Canvas(264, 176, 300)
        cv.ell(132, 164, 124, 10, (30, 40, 70, 70))
        # 椅子
        cv.rect(50, 160, 46, 6, '#2b3048')
        cv.rect(70, 134, 8, 28, '#3b4260')
        for x in (48, 94):
            cv.ell(x, 167, 4, 4, '#1e2236')
        cv.d.rounded_rectangle((38, 74, 58, 134), 8, rgb('#3f4a72'))
        cv.rect(41, 80, 5, 46, '#5c6a98')
        cv.d.rounded_rectangle((44, 126, 100, 138), 5, rgb('#4c5883'))
        # Use the original seated character sprite at integer scale.
        actor = Image.open(OUT / 'boy0_15.png')
        cv.paste(actor.resize((104,104),Image.Resampling.NEAREST), 20, 40)
        cv.rect(88, 118, 170, 10, '#f1bd74')
        cv.rect(88, 118, 170, 3, '#ffdca0')
        cv.rect(88, 128, 170, 8, '#b9754a')
        cv.rect(96, 136, 8, 32, '#8a5340')
        cv.rect(242, 136, 8, 32, '#8a5340')
        cv.rect(200, 136, 48, 24, '#a86848')
        cv.rect(204, 140, 40, 7, '#c98a58')
        cv.rect(220, 143, 10, 2, '#ffdca0')
        # 显示器
        cv.rect(176, 106, 8, 12, '#4a5170')
        cv.rect(164, 115, 34, 4, '#4a5170')
        cv.d.rounded_rectangle((140, 50, 222, 108), 5, rgb('#2a2e48'))
        cv.rect(145, 55, 72, 46, '#274b72')
        cv.halo(181, 78, 52, '#9fe6ff', 60)
        for i, (w, col) in enumerate(((34, '#8ff0c4'), (52, '#ffd27a'), (24, '#9fd4ff'), (44, '#8ff0c4'),
                                      (30, '#ff9db3'), (48, '#9fd4ff'))):
            cv.rect(150 + (i % 3) * 5, 60 + i * 7, min(w, 62 - (i % 3) * 5), 3, col)
        cv.rect(150 + (j % 3) * 9, 95, 4, 4, '#ffffff')
        # 键盘、咖啡、绿植
        cv.rect(100, 112, 44, 7, '#e9e6f0')
        for x in range(103, 141, 6):
            cv.rect(x, 113, 4, 2, '#9a98ac')
        cv.rect(226, 104, 14, 15, '#fff8ea')
        cv.rect(240, 108, 5, 7, '#fff8ea')
        cv.rect(228, 104, 10, 3, '#7a4a35')
        for k in range(3):
            cv.rect(230 + round(math.sin(k + j) * 3), 96 - k * 7, 3, 4, (255, 255, 255, 190 - k * 50))
        cv.rect(246, 104, 12, 15, '#d96a4a')
        foliage(cv, 252, 95, 11, 13, 'summer', 3)
        # 打字的双手
        for side in [-1,1]:
            x, y = 64 + side*10, 96
            u, v = x+26, 108 + 2*((j+side)%3)
            for width,color in [(12,'#273450'),(8,'#355484')]:
                cv.line([(x,y),(x+side*10,108),(u,v)],color,width)
            cv.rect(u-2,v-4,8,8,'#ffbf81')
        bag = Image.open(OUT / 'bag.png')
        cv.paste(bag.resize((30,34),Image.Resampling.NEAREST),2,136)
        cv.save(f'work{j}')


if __name__ == '__main__':
    work_frames()
