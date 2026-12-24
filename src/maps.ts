import { W, H, mobile, draw, person, lamp, ease, clamp } from './render'
function ocean(
  n: string,
  x: number,
  y: number,
  s: number,
  ox: number,
  oy: number,
  t: number,
) {
  const w = n === 'world' ? 1240 : 920,
    h = n === 'world' ? 1180 : 850
  const a = draw('', 0, 0, W, 1, 1, 0, 0, 0, H)!
  a.tint = 0x247eba
  draw(n, x, y, s, 1, 1, ox / w, oy / h)
  if (n === 'world' && mobile) {
    for (let j = 0; j < 4; j++)
      draw(
        'cloud' + (j % 3),
        W * (j % 2) * 0.8,
        H * (j < 2 ? 0.06 : 0.94) + Math.sin(t * 0.3 + j) * 24,
        0.84,
        0.65,
      )
  }
  for (let i = 0; i < 8; i++) {
    const px = ((i * 291 + t * (2 + (i % 4))) % (W + 300)) - 150,
      py = (i % 2 === 0 ? 0.07 : 0.93) * H + Math.sin(i * 3.6) * H * 0.095
    draw('cloud' + (i % 3), px + 6, py + 9, 0.25 + (i % 4) * 0.08, 0.19)!.tint =
      0x143456
    draw('cloud' + (i % 3), px, py, 0.25 + (i % 4) * 0.08, 0.86)
  }
}
export function world(t: number, school: number, flight = -1) {
  const flying = flight >= 0,
    home = school < 0 && !flying
  const push = flying ? 1 - ease(flight / 1.35) : ease(school / 2.7)
  const fly = flying ? ease(flight / 1.35) : 0
  const normal = mobile ? Math.max(0.74, H / 556) : Math.max(W / 791, H / 555)
  const s =
    normal * (1 + 0.48 * push) * (1 - fly) + fly * (mobile ? W / 390 : W / 798)
  const x =
    W *
    ((mobile ? 0.43 : 0.6) +
      push * (mobile ? 0.07 : -0.1) -
      fly * (mobile ? 0.3 : 0.08))
  const y =
    H * ((mobile ? 0.38 : 0.35) + push * 0.19 + fly * (mobile ? 0.04 : 0.01))
  ocean('world', x, y, s, 707, 446, t)
  draw('glow', x, y, 1.9)
  draw('star', x, y, 0.9)
  if (flying) {
    const u = ease((flight - 1.35) / 2.85),
      dx = 282 * s,
      dy = 54 * s,
      h = mobile ? H * 0.19 : H * 0.24
    const route = (v: number) => [x + dx * v, y + dy * v - 4 * h * v * (1 - v)]
    for (let i = 0; i < u * 40; i++) {
      const [a, b] = route(i / 40)
      draw(
        '',
        a,
        b,
        4,
        1,
        1,
        0.5,
        0.5,
        Math.atan2(dy - 4 * h * (1 - i / 20), dx),
        2,
      )
    }
    const [a, b] = route(u)
    draw('glow', x + dx, y + dy, 1.03, 0.78 * fly)
    draw('glow', a, b, 1.4, 0.72)
    draw(
      'plane',
      a,
      b,
      0.68,
      ease(flight * 3),
      1,
      0.5,
      0.5,
      Math.atan2(dy - 4 * h * (1 - u * 2), dx),
    )
  }
}
