import { Application, Sprite, Texture, Assets, TextureSource } from 'pixi.js'
export const app = new Application()
export let W = 640,
  H = 360,
  mobile = false
// 高清场景和道具：按 2 倍分辨率载入，逻辑尺寸与旧素材一致
const HD = /^(atlas|world|campus|bund|view[0124]|bj|sh|hz|nb|gz|sz|work\d|tree\d|cloud\d|bus|ship|plane|case|lamp|mark|star|leaf|shade|eye)$/
const pool: Sprite[] = [],
  textures: Record<string, Texture> = {}
let used = 0
export async function setup(extra: string[]) {
  TextureSource.defaultOptions.scaleMode = 'nearest'
  await app.init({
    preference: 'canvas',
    width: 640,
    height: 360,
    backgroundAlpha: 0,
    autoStart: false,
    roundPixels: true,
  })
  document.body.prepend(app.canvas)
  const names = ['shade', 'tree0', 'bag', 'lamp', 'glow', ...extra]
  for (let i = 0; i < 3; i++) names.push('cloud' + i)
  for (let i = 0; i < 32; i++) names.push('boy' + (i >> 4) + '_' + (i % 16))
  await Promise.all(
    names.map(
      async (n) =>
        (textures[n] = await Assets.load({
          src: './' + n + '.png',
          data: { resolution: HD.test(n) ? 2 : 1 },
        })),
    ),
  )
  resize()
  window.addEventListener('resize', resize)
}
function resize() {
  mobile = innerHeight > innerWidth * 1.15
  const s = mobile
    ? innerWidth / 350
    : Math.min(innerWidth / 596, innerHeight / 362)
  W = Math.round(innerWidth / s)
  H = Math.round(innerHeight / s)
  // 画布按屏幕实际像素渲染，避免二次放大让细节发虚
  app.renderer.resize(W, H, Math.min(3, Math.max(1, s * devicePixelRatio)))
}
export function draw(
  n: string,
  x: number,
  y: number,
  s = 1,
  alpha = 1,
  dir = 1,
  ax = 0.5,
  ay = 0.5,
  angle = 0,
  sy = s,
) {
  if (alpha <= 0) return
  let a = pool[used++]
  if (!a) {
    a = new Sprite()
    pool.push(a)
    app.stage.addChild(a)
  }
  a.tint = 0xffffff
  a.texture = n ? textures[n] : Texture.WHITE
  a.visible = true
  a.anchor.set(ax, ay)
  a.scale.set(dir * s, sy)
  a.position.set(Math.round(x), Math.round(y))
  a.alpha = Math.min(1, alpha)
  a.rotation = angle
  return a
}
export function finish() {
  for (let i = used; i < pool.length; i++) pool[i].visible = false
  used = 0
  app.render()
}
export const clamp = (n: number) => Math.max(0, Math.min(n, 1)),
  ease = (n: number) => clamp(n) ** 2 * (3 - 2 * clamp(n))
export function person(
  x: number,
  y: number,
  t: number,
  frame = -1,
  dir = 1,
  back = 1,
  s = 1,
) {
  draw('shade', x, y, 0.46 * s)
  draw(
    'boy' + back + '_' + (frame < 0 ? 0 : frame),
    x,
    y + (frame < 0 ? Math.floor(Math.sin(t * 2) * 0.6) : 0),
    s,
    1,
    dir,
    23 / 52,
    45 / 52,
  )
}
export function lamp(x: number, y: number, t: number, a = 1, s = 1) {
  draw('glow', x, y - 11 * s, 1.6 * s, a * (0.88 + 0.12 * Math.sin(t * 3)))
  draw('lamp', x, y, s, a, 1, 0.5, 1)
  draw('glow', x, y - 12 * s, 0.78 * s, a * 0.45)
}
