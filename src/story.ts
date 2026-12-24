export const cities: Record<string, [string, number, number, number, number]> =
  {
    bj: ['北京', 385, 126, 406, 185],
    sh: ['上海', 537, 217, 452, 281],
    hz: ['杭州', 356, 248, 439, 291],
    nb: ['宁波', 558, 321, 453, 298],
    gz: ['广州', 279, 344, 381, 370],
    sz: ['深圳', 433, 377, 385, 376],
  }
const job = (
  id: string,
  name: string,
  city: string,
  group: number,
  path: string,
  logo = id,
) => ({ id, name, city, group, logo, steps: ['已投递', ...path.split(' ')] })
export const jobs = [
  job('mt', '美团', 'bj', 1, '未通过'),
  job('jd', '京东', 'bj', 1, '未通过'),
  job('sp', '虾皮 Shopee', 'sz', 1, '未通过'),
  job('mi', '米哈游', 'sh', 1, '未通过'),
  job('qq', '腾讯', 'sz', 1, '未通过'),
  job('li1', '理想汽车', 'bj', 2, '一面 未通过', 'li'),
  job('li2', '理想汽车', 'bj', 2, '一面 未通过', 'li'),
  job('think', '联想', 'bj', 2, '一面 二面 Offer'),
  job('wy', '网易', 'gz', 2, '一面 二面 HR面 未通过'),
  job('trip', '携程', 'sh', 2, '一面 二面 CTO面 未通过'),
  job('byte', '字节跳动', 'bj', 3, '一面 二面 HR面 加面 Offer'),
  job('red', '小红书', 'sh', 3, '一面 二面 Superday 加面 Offer'),
  job('bird', '阿里菜鸟', 'hz', 3, '一面 HR面 CEO面 Offer'),
  job('dj', 'DJI 大疆', 'sz', 3, '一面 一面通过 主动结束流程'),
]
export type Job = (typeof jobs)[number]

export function companyRows(records: Job[]) {
  const grouped = new Map<string, Job[]>()
  for (const record of records) {
    const key = record.city + record.name
    const group = grouped.get(key) ?? []
    group.push(record)
    grouped.set(key, group)
  }
  const rank = (group: Job[]) =>
    group.some(j => j.steps.includes('Offer')) ? 0 :
    group.some(j => j.steps.length > 2) ? 1 : 2
  return [...grouped.values()].sort((a,b) =>
    rank(a) - rank(b) || b[0].steps.length - a[0].steps.length)
}
