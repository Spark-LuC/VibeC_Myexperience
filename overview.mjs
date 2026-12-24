import { chromium } from 'playwright'
import assert from 'node:assert/strict'
const b = await chromium.launch({ channel: 'msedge' })
try {
  for (const width of [1440, 390, 1920]) {
    const p = await b.newPage({
      viewport: {
        width,
        height: width === 390 ? 844 : width === 1440 ? 900 : 1080,
      },
    })
    p.setDefaultTimeout(3500)
    p.on('pageerror', console.error)
    await p.addInitScript(() => {
      const OriginalAudio = window.Audio
      window.Audio = class extends OriginalAudio {
        constructor(...args) {
          super(...args)
          window.bgm = this
        }
      }
    })
    await p.goto('http://127.0.0.1:5173')
    await p.click('.back')
    await p.waitForSelector('.record')
    await p.waitForTimeout(400)
    await p.screenshot({ path: 'preview-images/o' + width + '.png' })
    assert.equal(await p.locator('.music').count(), 0)
    await p.waitForFunction(() => window.bgm.loop && window.bgm.currentTime > 0)
    for (let [tab, n] of [
      ['获面试', 8],
      ['Offer', 4],
      ['未通过', 8],
      ['主动结束', 1],
      ['全部', 13],
    ]) {
      await p.click('[data-tab="' + tab + '"]')
      assert.equal(await p.locator('.record').count(), n)
    }
    await p.click('[data-job=li1]')
    assert.equal(await p.locator('.expanded .path').count(), 2)
    await p.click('.record')
    await p.waitForSelector('.path')
    await p.click('[data-city=sh]')
    assert.equal(await p.locator('.record').count(), 3)
    await p.click('[data-z="1.25"]')
    const a = await p.locator('.atlas').boundingBox()
    await p.mouse.move(width * 0.8, 240)
    await p.mouse.down()
    await p.mouse.move(width * 0.73, 200, { steps: 6 })
    await p.mouse.up()
    assert.notEqual((await p.locator('.atlas').boundingBox()).x, a.x)
    await p.click('[data-story]')
    await p.waitForSelector('.instruction')
    await p.click('.back')
    await p.waitForSelector('.record')
    console.log(width, 'OK')
  }
} finally {
  await b.close()
}


