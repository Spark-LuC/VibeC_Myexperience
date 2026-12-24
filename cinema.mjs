import { chromium } from 'playwright'
const b = await chromium.launch({ channel: 'msedge' })
try {
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } })
  p.on('pageerror', console.error)
  await p.goto('http://127.0.0.1:5173/')
  await p.click('header button')
  for (const [delay, name] of [
    [4400, 'ben'],
    [2600, 'eye'],
    [2400, 'campus'],
    [3700, 'wave'],
  ]) {
    await p.waitForTimeout(delay)
    await p.screenshot({ path: 'preview-images/' + name + '.png' })
  }
  await p.click('footer button')
  await p.waitForTimeout(3000)
  await p.screenshot({ path: 'preview-images/flight.png' })
  await p.waitForSelector('[data-a=intern]')
  await p.waitForTimeout(2300)
  await p.screenshot({path:'preview-images/ningbo.png'})
  await p.click('[data-a=intern]')
  await p.waitForTimeout(600)
  await p.screenshot({path:'preview-images/intern.png'})
  await p.click('[data-a=recruit]')
  await p.waitForSelector('.direction')
  await p.waitForTimeout(1500)
  await p.mouse.move(500, 100)
  await p.mouse.down()
  await p.mouse.move(1150, 855, { steps: 16 })
  await p.mouse.up()
  await p.click('.pin', { timeout: 2500 })
  await p.waitForTimeout(1800)
  await p.screenshot({ path: 'preview-images/reveal.png' })
  await p.waitForSelector('.companies', { timeout: 6000 })
} finally {
  await b.close()
}

