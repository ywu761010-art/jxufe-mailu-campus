"""沿用 B56 的照片视角，保留机位可比性。相机数与前版一致。"""
import json
from pathlib import Path
from lenses21 import aim
regs=json.loads(Path(__file__).with_name('对位24.json').read_text('utf8'))
cases={k:(v['ref'],v['dims'],v['obs'])for k,v in regs.items()}
def add(camera,known):
    for k,r in regs.items():
        ob=known[k]
        if k=='D42':ob.name=ob.name.replace('二栋背面','一栋楼后')
        aim(ob,*r['pose'])
        ob['照片依据']=r['ref']
        ob['核查范围']='对照石雕、路缘和草地。朝向以题名为准，端点与高程按照片近似。'
