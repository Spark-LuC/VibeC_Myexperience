import requests,concurrent.futures as cf,io
from PIL import Image
def get(pair):
 n,host=pair
 try:
  url='https://'+host+'/favicon.ico'
  a=Image.open(io.BytesIO(requests.get(url,timeout=6).content));print(n,a.size);a.convert('RGBA').save('public/'+n+'.png')
  with open('SOURCES.md','a',encoding='utf8') as f:f.write('\n- ['+n+']('+url+')')
 except:print(n,'fail')
with cf.ThreadPoolExecutor(10) as t:list(t.map(get,dict(mt='www.meituan.com',jd='www.jd.com',mi='www.mihoyo.com',qq='www.tencent.com',li='www.lixiang.com',wy='www.163.com',dj='www.dji.com',sp='shopee.sg').items()))
