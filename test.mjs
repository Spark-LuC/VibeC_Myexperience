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
      reducedMotion: 'reduce',
    })
    p.setDefaultTimeout(3500)
    const errors = []
    p.on('pageerror', (e) => errors.push(String(e)))
    await p.goto('http://127.0.0.1:5173')
    const snap = async (n) => {
      await p.waitForTimeout(120)
      await p.screenshot({ path: 'preview-images/' + width + n + '.png' })
    }
    await p.waitForSelector('header')
    await p.click('.back')
    await p.click('[data-story]')
    await snap('route')
    let total = 0
    for (const city of ['北京', '上海', '杭州', '广州', '深圳']) {
      await p.waitForSelector('.instruction')
      if (await p.isVisible('.direction')) await p.click('.direction')
      await p.waitForSelector('.pin')
      if (!total) await snap('pin')
      await p.click('.pin')
      await p.waitForSelector('.companies')
      assert.equal(await p.textContent('.heading strong'), city)
      await p.waitForSelector('.bottom button')
      if (width === 390) {
        await p.click('.bottom button')
        continue
      }
      if (city === '北京') {
        assert.deepEqual(await p.locator('[data-id]').evaluateAll(nodes => nodes.map(node => node.dataset.id)), ['byte','think','li1','mt','jd'])
      }
      for (const id of await p
        .locator('[data-id]')
        .evaluateAll((a) => a.map((x) => x.dataset.id))) {
        await p.click('[data-id="' + id + '"]')
        const lines = await p.locator('.journey-line').count()
        assert.equal(lines, id === 'li1' ? 2 : 1)
        total += lines
        assert(!(await p.textContent('.companies')).includes('Offer'))
        if (total === 6) await snap('city')
      }
      await p.click('.bottom button')
    }
    assert.equal(total, width === 390 ? 0 : 14)
    await p.click('[data-a=inbox]')
    assert.deepEqual(await p.locator('.letters div span').allTextContents(), [
      '小红书',
      '阿里菜鸟',
      '字节跳动',
      '联想',
    ])
    await snap('offers')
    await p.click('[data-a=overview]')
    await p.waitForSelector('.record')
    assert.deepEqual(errors, [])
    console.log(width, 'ok')
  }
} finally {
  await b.close()
}
