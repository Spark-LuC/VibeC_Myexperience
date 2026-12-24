import numpy as np
src=open('art/third.py').read().split("save('coast')")[0]
src=src.replace('1800','900').replace('1500','900').replace('1799','899').replace('1499','899').replace('range(9000)','range(3100)').replace('range(15000)','range(3100)')
src=src.replace('round((x-88)*30)','round(np.interp((x-88)*30,[0,475,750,786,852,961,1015,1260,1800],[-500,0,235,355,435,545,665,900,1400]))').replace('round((56-y)*35)','round(np.interp((56-y)*35,[0,405,565,862,904,930,1148,1176,1300,1900],[-400,0,180,380,464,560,685,783,900,1500]))')
exec(src)
save('atlas')
