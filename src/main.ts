import { journal, places } from './journal'
import { setup, draw, W, H, mobile, person, ease, finish } from './render'
import { world } from './maps'
import { cities, jobs, companyRows } from './story'
import './trail.css'
const root = document.querySelector('main')!,
  low = matchMedia('(prefers-reduced-motion: reduce)').matches
const key = 'trail3',
  route = ['bj', 'sh', 'hz', 'gz', 'sz']
const read = new Set<string>(JSON.parse(localStorage.getItem(key) || '[]'))
const name = (id: string) => cities[id][0]
const local = (id: string) => jobs.filter((j) => j.city === id)
const complete = (id: string) => local(id).every((j) => read.has(j.id))
const routeKey = key + '-city'
const savedCity = localStorage.getItem(routeKey)
let stop = savedCity === null
  ? route.findIndex(id => !complete(id))
  : route.indexOf(savedCity)
if (stop < 0) stop = route.length
const target = () => route[stop]
const pos = (id: string) => [places[id][0], places[id][1] + 13]
let page = 'title',
  begin = 0,
  hero = pos('sh'),
  camera = [...hero],
  goal = '',
  opened = '',
  browsing = false
let startCam = [...camera],
  walkTime = 0
const back = document.createElement('button')
back.className = 'back';back.hidden=true
back.textContent = '秋招总览'
document.body.append(back)
function overview() {
  browsing = true
  back.hidden = true
  root.className = ''
  document.querySelector('canvas')!.style.visibility = 'hidden'
  journal(root, () => {
    browsing = false
    back.hidden = false
    root.onclick = click
    document.querySelector('canvas')!.style.visibility = 'visible'
    resume()
  })
}
back.onclick = overview
function resume() {
  const i = stop
  hero = pos(route[i - 1] || 'sh')
  camera = [...hero]
  go(stop >= route.length ? 'mail' : 'map')
}
function beginIntro() {
  // Dissolve the last title frame over the moving map.
  const canvas = document.querySelector('canvas')!
  const still = canvas.cloneNode(false) as HTMLCanvasElement
  still.getContext('2d')!.drawImage(canvas, 0, 0)
  const header = root.querySelector('header')!
  header.inert = true
  go('intro')
  root.append(still, header)
  const duration = low ? 180 : 850
  header.animate([{ opacity: 1 }, { opacity: 0 }], {
    duration: duration * 0.38, easing: 'ease-out', fill: 'forwards',
  }).onfinish = () => header.remove()
  still.animate([{ opacity: 1 }, { opacity: 1, offset: 0.16 }, { opacity: 0 }], {
    duration, easing: 'ease-in-out', fill: 'forwards',
  }).onfinish = () => still.remove()
}
function go(s: string) {
  page = s
  begin = performance.now()
  root.className = 'trail ' + s
  root.innerHTML = ''
  if (s === 'title')
    root.innerHTML =
      '<header><img src="./title.png" alt="来时路"><strong>The Way Here</strong><small>2022 — 2026</small><button data-a="start">开始旅程 ▶</button>' +
      (read.size || stop > 0
        ? '<button class="resume" data-a="resume">继续上次旅程</button>'
        : '') +
      '</header>'
  if (s === 'bye')
    root.innerHTML =
      '<b class="bubble">再见伦敦</b><footer>四年，装进了一个书包。<button data-a="fly">回家 ▶</button></footer>'
  if (s === 'ningbo')
    root.innerHTML = '<footer>落地上海后，我先回了趟宁波。<button data-a="intern">去上海 ▶</button></footer>'
  if (s === 'intern')
    root.innerHTML = '<footer>后来，我去了上海，在字节跳动实习。<button data-a="recruit">进入秋招 ▶</button></footer>'
  if (s === 'map') {
    goal = target()
    root.innerHTML =
      '<button class="pin" data-a="walk"><img src="./mark.png"><span>' +
      name(goal) +
      '</span></button><button class="direction" data-a="show"><b>➜</b>' +
      name(goal) +
      '</button><div class="instruction"></div>'
  }
  if (s === 'city') panel()
  if (s === 'mail')
    root.innerHTML =
      '<div class="night"><button data-a="inbox"><img src="./inbox.png"><span>打开电子邮箱 ▶</span></button></div>'
  if (s === 'inbox')
    root.innerHTML =
      '<div class="night"><div class="letters"><h2>收件箱　<small>4 封新邮件</small></h2>' +
      ['red', 'bird', 'byte', 'think']
        .map((id, i) => {
          const j = jobs.find((j) => j.id === id)!
          return (
            '<div style="animation-delay:' +
            i * 0.19 +
            's"><img src="./' +
            j.logo +
            '.png"><span>' +
            j.name +
            '</span><b>获得 Offer</b></div>'
          )
        })
        .join('') +
      '<p>后来，地图上多了四盏灯。</p><button data-a="overview">下一步</button></div></div>'
}
function panel() {
  const rows = companyRows(local(goal))
  const nextCity = route[stop + 1]
  const label = nextCity ? '下一站 · ' + name(nextCity) : '查看结局'
  const buttons = rows.map(group => {
    const job = group[0]
    const show = opened === job.id
    const viewed = group.every(record => read.has(record.id))
    const paths = show ? group.map(record => {
      const steps = record.steps.map(step => step === 'Offer' ? '等待结果' : step)
      return '<div class="journey-line">' + steps.join(' → ') + '</div>'
    }).join('') : ''
    return `<button data-id="${job.id}" class="${show ? 'viewing' : ''}">
      <img src="./${job.logo}.png"><span>${job.name}</span>
      <small>${show ? '收起 −' : viewed ? '已看 ✓' : '查看 ›'}</small>${paths}
    </button>`
  }).join('')
  root.innerHTML = `<div class="citybook">
    <div class="heading"><strong>${name(goal)}</strong><span>点击公司查看历程</span></div>
    <div class="companies">${buttons}</div>
    <div class="bottom"><button data-a="next">${label} ▶</button></div>
  </div>`
}
function click(e: MouseEvent) {
  const btn = (e.target as HTMLElement).closest('button')
  if (!btn) return
  const { id, a } = btn.dataset
  if (id) {
    const top = root.querySelector('.companies')!.scrollTop
    opened = opened === id ? '' : id
    const group = companyRows(local(goal)).find(records => records[0].id === id)
    for (const record of group ?? []) read.add(record.id)
    localStorage.setItem(key, JSON.stringify([...read]))
    panel()
    root.querySelector('.companies')!.scrollTop = top
    root.querySelector('.viewing')?.scrollIntoView({ block: 'nearest' })
  } else if (a === 'start') {
    stop = 0
    localStorage.removeItem(routeKey)
    read.clear()
    localStorage.removeItem(key)
    hero = pos('sh')
    camera = [...hero]
    beginIntro()
  } else if (a === 'resume') resume()
  else if (a === 'fly') go('flight')
  else if (a === 'intern') go('intern')
  else if (a === 'recruit') {
    hero = pos('sh')
    camera = [...hero]
    go('map')
  }
  else if (a === 'show') {
    startCam = [...camera]
    go('locate')
  } else if (a === 'walk') {
    startCam = [...camera]
    const [x, y] = pos(goal)
    walkTime = Math.max(
      1.5,
      Math.min(4, Math.hypot(hero[0] - x, hero[1] - y) / 92),
    )
    go('walking')
  } else if (a === 'next') {
    stop++
    localStorage.setItem(routeKey, target() ?? 'mail')
    camera = [...hero]
    go(stop >= route.length ? 'mail' : 'map')
  } else if (a === 'inbox') go('inbox')
  else if (a === 'overview') overview()
}
root.onclick = click
let drag: number[] | undefined
const scale = () => Math.max(1.43, W / 720, H / 720)
root.onpointerdown = (e) => {
  if (page !== 'map' || browsing || (e.target as HTMLElement).closest('button'))
    return
  root.setPointerCapture(e.pointerId)
  drag = [e.clientX, e.clientY, ...camera]
}
root.onpointermove = (e) => {
  if (!drag || page !== 'map') return
  camera = [
    drag[2] - ((e.clientX - drag[0]) * W) / innerWidth / scale(),
    drag[3] - ((e.clientY - drag[1]) * H) / innerHeight / scale(),
  ].map((v) => Math.min(900, Math.max(0, v)))
}
root.onpointerup = root.onpointercancel = () => (drag = undefined)
function region(t: number, dt: number) {
  const [gx, gy] = pos(goal || 'sz'),
    walking = page === 'walking',
    locate = page === 'locate'
  const span = low ? 0.12 : walkTime
  const u = walking ? ease((dt - (low ? 0 : 0.65)) / span) : 0
  const hx = hero[0] + (gx - hero[0]) * u,
    hy = hero[1] + (gy - hero[1]) * u
  const zoom =
    page === 'city'
      ? 1
      : walking
        ? ease((dt - span - (low ? 0 : 0.65)) / (low ? 0.1 : 0.85))
        : 0
  const s = scale() * (1 + 0.9 * zoom)
  if (walking || locate) {
    const q = ease(dt / (low ? 0.1 : 0.65))
    camera = [
      startCam[0] + ((locate ? gx : hx) - startCam[0]) * q,
      startCam[1] + ((locate ? gy - 40 : hy) - startCam[1]) * q,
    ]
  }
  const x = Math.min(
    0,
    Math.max(
      W - 900 * s,
      W * (0.5 - (mobile ? 0 : 0.235) * zoom) - camera[0] * s,
    ),
  )
  const y = Math.min(
    0,
    Math.max(
      H - 900 * s,
      H * (0.57 - (mobile ? 0.22 : 0) * zoom) - camera[1] * s,
    ),
  )
  draw('atlas', x, y, s, 1, 1, 0, 0)
  for (const [id, [a, b]] of Object.entries(places)) {
    draw(id, x + a * s, y + b * s, 0.91 * s, 1, 1, 0.5, 0.87)
  }
  const d = Math.hypot(gx - hero[0], gy - hero[1])
  if (page === 'map' || walking)
    for (let i = 1; i < d / 10; i++) {
      const v = (i * 10) / d
      draw(
        '',
        x + (hero[0] + (gx - hero[0]) * v) * s,
        y + (hero[1] + (gy - hero[1]) * v) * s,
        4,
        v < u ? 0.9 : 0.64,
      )
    }
  person(
    x + hx * s,
    y + hy * s,
    t,
    u > 0 && u < 1 ? Math.floor(dt * 11) % 8 : -1,
    gx < hero[0] ? -1 : 1,
    u > 0 && gy > hero[1] ? 0 : 1,
    1.1 + zoom * 0.38,
  )
  if (page === 'map') {
    const a = ((x + gx * s) / W) * innerWidth,
      b = ((y + (gy - 88) * s) / H) * innerHeight
    const pin = root.querySelector<HTMLElement>('.pin')!,
      arrow = root.querySelector<HTMLElement>('.direction')!
    const off =
      a < 49 || a > innerWidth - 49 || b < 108 || b > innerHeight - 110
    pin.hidden = off
    arrow.hidden = !off
    pin.style.left = a + 'px'
    pin.style.top = b + 'px'
    const dx = a - innerWidth / 2,
      dy = b - innerHeight / 2
    const k = Math.min(
      (innerWidth / 2 - 64) / Math.abs(dx),
      (innerHeight / 2 - 110) / Math.abs(dy),
    )
    arrow.style.left = innerWidth / 2 + dx * k + 'px'
    arrow.style.top = innerHeight / 2 + dy * k + 'px'
    arrow.querySelector('b')!.style.transform =
      'rotate(' + Math.atan2(dy, dx) + 'rad)'
    const hint = root.querySelector('.instruction')!,
      msg = off
        ? '拖动地图寻找' + name(goal) + '，或点箭头定位'
        : '点击' + name(goal) + '上方的感叹号，走过去'
    if (hint.textContent !== msg) hint.textContent = msg
  }
  if (locate && dt > (low ? 0.12 : 0.68)) go('map')
  if (walking && zoom === 1) {
    hero = [gx, gy]
    opened = ''
    go('city')
  }
}
function homecoming(t: number, dt: number, internship: boolean) {
  const arrived = low ? 1 : ease(dt / 1.6)
  const x = W / 2
  const ground = H * 0.68
  const size = Math.min(W / 320, H / 270)
  if (!internship) {
    const z = Math.max(W / 480, H / 640)
    const north = places.sh[1]
    const south = places.nb[1]
    const y = H * 0.49 - (north + (south - north) * arrived) * z
    draw('atlas', x - places.nb[0] * z, y, z, 1, 1, 0, 0)
    const towerAlpha = ease((y + north * z - 42 * size) / (54 * size))
    draw('sh', x, y + north * z, size, towerAlpha, 1, 0.5, 0.86)
    draw('nb', x, y + south * z, 1.35 * size, 1, 1, 0.5, 0.86)
    const walk = low ? 1 : ease(dt / 2.2)
    person(x - 45 * size, y + (north + (south - north) * walk) * z + 21 * size,
      t, walk < 1 ? Math.floor(t * 10) % 8 : -1, 1, 0, size)
    draw('case', x - 69 * size, y + south * z + 7 * size, size, walk)
  } else {
    const sky = Math.max(W / 800, H / 420)
    draw('bund', x, H / 2, sky)
    draw('cloud1', (t * 6) % (W + 300) - 150, H * 0.16, 0.72, 0.72)
    draw('sh', x - 80 * size, ground, 1.55 * size, 1, 1, 0.5, 0.88)
    draw('work' + Math.floor(t * 5) % 3, x + 50 * size, ground - 24 * size, size * 1.35)
    draw('', x + 27 * size, ground - 124 * size, 46 * size, 0.94, 1, 0, 0)
    draw('byte', x + 50 * size, ground - 101 * size, size * 0.125)
  }
  if (!low && dt < 0.5) draw('', 0, 0, W, 1 - ease(dt * 2), 1, 0, 0, 0, H)
}
function frame(now: number) {
  if (browsing) {
    finish()
    requestAnimationFrame(frame)
    return
  }
  let dt = (now - begin) / 1000,
    t = low ? 0 : now / 1000
  if (page === 'intro' && low) dt *= 1.875
  if (page === 'intro' && dt > 15) go('bye')
  if (page === 'flight' && dt > (low ? 1 : 5)) {
    go('ningbo')
    dt = 0
  }
  if (['map', 'locate', 'walking', 'city', 'mail', 'inbox'].includes(page)) {
    region(t, dt)
  } else if (page === 'ningbo' || page === 'intern') {
    homecoming(t, dt, page === 'intern')
  } else if (page === 'flight' || (page === 'intro' && dt < 2.8)) {
    world(t, dt, page === 'flight' ? dt : -1)
    if (page === 'flight' && dt > 4.15)
      draw(
        'cloud1',
        W * (1.55 - ease((dt - 4.15) / 0.85)),
        H * 0.44,
        W / 213,
        ease((dt - 4.15) / 0.85),
      )
  } else {
    const scene =
      page === 'title'
        ? 0
        : page === 'bye'
          ? 4
          : Math.min(4, 1 + Math.floor((dt - 2.8) / 2.45))
    const z = Math.max(W / 800, H / 420),
      x = W / 2,
      y = H / 2
    draw(scene === 3 ? 'campus' : 'view' + scene, x, y, z)
    for (let i = 0; i < (scene === 3 ? 0 : 5); i++)
      draw(
        'cloud' + (i % 3),
        ((i * 213 + t * 5) % (W + 320)) - 160,
        H * (i % 3) * 0.06 + 0.025 * H,
        0.43 + i * 0.11,
        scene === 0 ? 0.85 : 0.34,
      )
    if (scene === 0) {
      for (const j of [-1, 1])
        draw(
          'star',
          W / 2 + j * (mobile ? 145 : H * 0.31),
          H * (mobile ? 0.285 : 0.233),
          0.85,
        )
      person(x, H * 0.89, t, -1, 1, 1, mobile ? 1.55 : 1.22)
      for (let i of [-1, 1]) draw('tree0', x + i * W * (mobile ? 0.56 : 0.49), H * 0.85, z * (mobile ? 0.6 : 0.98))
    }
    if (scene === 1) draw('bus', x + (dt - 4) * 122, H * 0.815, 1.3)
    if (scene === 2) {
      for (const j of [-1, 1])
        draw(
          '',
          x,
          y - 53 * z,
          128 * z,
          1,
          1,
          0,
          0.5,
          Math.atan2(118, j * 53),
          5 * z,
        )!.tint = 0x37446b
      draw('eye', x, y - 53 * z, z, 1, 1, 0.5, 0.5, t * 0.085)
      draw('ship', x + (dt - 6) * 87, H * 0.74)
    }
    if (scene === 3) {
      const px = x + (dt - 8.93) * Math.min(88, W * 0.19)
      person(px, H * 0.82, t, Math.floor(t * 9) % 8, 1, 0, 2.2)
      for (let i = 0; i < 6; i++)
        draw('leaf', (i * 138 + t * 13) % W, (i * 83 + t * 35) % H)
    }
    if (scene > 0 && scene < 4) {
      const text = ['', '大本钟', '伦敦眼', 'LSE'][scene]
      if (
        !root.querySelector('.memory') ||
        root.querySelector('.memory')!.textContent !== text
      )
        root.innerHTML = '<div class="memory">' + text + '</div>'
    }
    if (scene === 4) {
      if (root.querySelector('.memory')) root.innerHTML = ''
      const a = page === 'bye' ? 6 : dt - 10.15,
        s = mobile ? 2 : 1.85
      const foot = H * (mobile ? 0.73 : 0.78)
      draw('case', x - 28 * s, foot - 16 * s, s)
      if (a > 1.9 && a < 4.4) {
        draw('shade', x, foot, 0.46 * s)
        const j = Math.min(
          5,
          Math.floor((a - 1.9) * 19),
          Math.floor((4.4 - a) * 19),
          Math.round(4 + Math.sin(a * 8)),
        )
        draw('wave' + j, x, foot, s, 1, 1, 23 / 52, 45 / 52)
      } else person(x, foot, t, -1, 1, a > 0.8 ? 1 : 0, s)
      if (
        page === 'intro' &&
        a > 1 &&
        root.querySelector('.bubble')?.textContent !==
          '再见伦敦'.slice(0, Math.floor((a - 1) * 5))
      )
        root.innerHTML =
          '<b class="bubble">' +
          '再见伦敦'.slice(0, Math.floor((a - 1) * 5)) +
          '</b>'
    }
    if (page === 'intro' && dt < 10.6)
      draw('', 0, 0, W, 1 - ease(((dt - 2.8) % 2.45) / 0.45), 1, 0, 0, 0, H)
  }
  finish()
  requestAnimationFrame(frame)
}
setup([
  'world',
  'coast',
  'atlas',
  'campus',
  'bund',
  ...Object.keys(cities),
  ...Array.from({ length: 6 }, (_, i) => 'wave' + i),
  ...Array.from({ length: 6 }, (_, i) => 'work' + i),
  'school',
  'books',
  'lse',
  'plane',
  'ship',
  'bus',
  'case',
  'desk',
  'byte',
  'eye',
  'leaf',
  'mark',
  'star',
  'view0',
  'view1',
  'view2',
  'view3',
  'view4',
]).then(() => {
  back.hidden=false;go('title')
  requestAnimationFrame(frame)
})

