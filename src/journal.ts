import { jobs, cities, type Job } from './story'
import './journal.css'
export const places: Record<string, number[]> = {
  bj: [434, 182],
  sh: [653, 375],
  hz: [529, 466],
  nb: [655, 535],
  gz: [244, 679],
  sz: [350, 771],
}
const music = new Audio('./journey.wav')
music.loop = true
music.volume = 0.24
music.preload = 'auto'
music.autoplay = true
const activation = new AbortController()
function startBgm() {
  if (music.paused) void music.play().catch(() => {})
}
music.addEventListener('playing', () => activation.abort(), { once: true })
for (const event of ['pointerdown', 'touchend', 'keydown', 'click']) {
  document.addEventListener(event, startBgm, { capture: true, signal: activation.signal })
}
startBgm()

export function journal(root: HTMLElement, story: () => void) {
  let filter = '全部',
    city = '',
    selected = '',
    zoom = 1,
    dx = 0,
    dy = 0
  const last = (j: Job) => j.steps[j.steps.length - 1]
  const interviewed = (j: Job) => j.steps.length > 2
  const filters: Record<string, (j: Job) => boolean> = {
    全部: () => true,
    获面试: interviewed,
    Offer: (j) => last(j) === 'Offer',
    未通过: (j) => last(j) === '未通过',
    主动结束: (j) => last(j) === '主动结束流程',
  }
  const ordered = [...jobs].sort(
    (a, b) =>
      Number(last(b) === 'Offer') - Number(last(a) === 'Offer') ||
      b.steps.length - a.steps.length,
  )
  function paint() {
    const list = ordered.filter(
      (j) => filters[filter](j) && (!city || city === j.city),
    )
    root.innerHTML = `<div class="journal">
<div class="bar"><img src="./title.png"><span>Spark　 /　2026 秋招</span><button data-story>回看旅程 ▷</button></div>
<div class="ledger"><h1>我的秋招记录</h1><p>13 家公司 · 14 次投递 · 9 次进入面试</p>
<div class="tabs">${Object.keys(filters)
      .map(
        (k) =>
          `<button data-tab="${k}" class="${filter === k ? 'chosen' : ''}">${k} <b>${ordered.filter(filters[k]).length}</b></button>`,
      )
      .join('')}</div>
<div class="hint">${city ? `<button data-clear>${cities[city][0]} ×　显示全部城市</button>` : '点击公司，查看完整面试过程'}</div>
<div class="records">${list.map((j) => `<button class="record ${selected === j.id ? 'expanded' : ''}" data-job="${j.id}"><img src="./${j.logo}.png"><span>${j.name}<small>${cities[j.city][0]} · ${interviewed(j) ? '进入面试' : '未进入面试'}</small></span><b class="${last(j)}">${last(j) === '主动结束流程' ? '主动结束' : last(j)}</b><u>${selected === j.id ? '−' : '＋'}</u>${selected === j.id ? `<div class="path">${j.steps.join('　→　')}</div>` : ''}</button>`).join('') || '<p>此城市没有符合筛选的记录。</p>'}</div></div>
<div class="viewport"><div class="atlas">${Object.entries(places)
      .map(([k, [x, y]]) => {
        const offers = jobs.filter((j) => j.city === k && last(j) === 'Offer')
        return `<button class="site ${k === city ? 'picked' : ''}" data-city="${k}" style="left:${x / 9}%;top:${y / 9}%" ${k === 'nb' ? 'disabled' : ''}><img src="./${k}.png"><span>${cities[k][0]}${k === 'nb' ? ' · 家' : ''}</span>${offers.map((j, i) => `<img class="light l${i}" title="${j.name}" src="./lamp.png">`).join('')}</button>`
      })
      .join('')}</div>
<div class="maptip">拖动地图 · 点击地标筛选公司</div><div class="tools"><button data-z="1.25">＋</button><button data-z=".8">−</button><button data-z="0">复位</button></div><div class="key"><img src="./lamp.png"> 每盏灯代表一份 Offer</div></div></div>`
    const view = root.querySelector<HTMLElement>('.viewport')!,
      atlas = root.querySelector<HTMLElement>('.atlas')!
    place()
    function place() {
      const base = Math.max(view.clientWidth, view.clientHeight) * 1.08
      const size = base * zoom
      dx = Math.max(
        (view.clientWidth - size) / 2,
        Math.min((size - view.clientWidth) / 2, dx),
      )
      dy = Math.max(
        (view.clientHeight - size) / 2,
        Math.min((size - view.clientHeight) / 2, dy),
      )
      atlas.style.cssText =
        'width:' +
        size +
        'px;height:' +
        size +
        'px;transform:translate(calc(-50% + ' +
        dx +
        'px),calc(-50% + ' +
        (dy - (innerWidth < 600 && zoom === 1 ? 12 : 0)) +
        'px))'
    }
    let start: number[] | undefined,
      drag = false
    view.onpointerdown = (e) => {
      drag = false
      start = [e.clientX, e.clientY, dx, dy]
    }
    view.onpointermove = (e) => {
      if (!start || !e.buttons) return
      const [x, y, a, b] = start
      if (Math.hypot(e.clientX - x, e.clientY - y) > 5) {
        drag = true
        view.setPointerCapture(e.pointerId)
        dx = a + e.clientX - x
        dy = b + e.clientY - y
        place()
      }
    }
    view.onpointerup = view.onpointercancel = () => (start = undefined)
    view.onwheel = (e) => {
      e.preventDefault()
      zoom = Math.max(1, Math.min(3, zoom * (e.deltaY > 0 ? 0.9 : 1.1)))
      place()
    }
    window.onresize = place
    root.onclick = (e) => {
      const el = (e.target as HTMLElement).closest('button')
      if (!el || (drag && view.contains(el))) return
      const d = el.dataset
      if (d.story !== undefined) {
        window.onresize = null
        story()
        return
      }
      if (d.z) {
        if (d.z === '0') {
          zoom = 1
          dx = dy = 0
        } else zoom = Math.min(3, Math.max(1, zoom * Number(d.z)))
        place()
        return
      }
      const offset = root.querySelector('.records')!.scrollTop
      if (d.job) selected = selected === d.job ? '' : d.job
      else {
        selected = ''
        if (d.tab) {
          filter = d.tab
          city = ''
        } else {
          city = d.city === city ? '' : d.city || ''
          filter = '全部'
        }
      }
      paint()
      if (d.job) {
        root.querySelector('.records')!.scrollTop = offset
        root.querySelector('.expanded')?.scrollIntoView({ block: 'nearest' })
      }
    }
  }
  paint()
}
