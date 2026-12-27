"""为图册导出 v09 正式方案的定位轮廓。模型本体以 .blend 为准。"""
from pathlib import Path
import sys,json,bpy
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder))
assert ' · 09 ' in bpy.context.scene.name
sys.argv=[sys.argv[0],'--','9']
from plan import units
import revisions,plaza7,east8,detail9
revisions.apply();revisions.finish5();plaza7.describe(units);east8.describe8(units);detail9.prepare(units)
scene=bpy.context.scene
objects={o['编号']:o for o in scene.objects if o.type=='EMPTY' and o.get('编号')}
assert len(objects)==len(units)==56 and set(objects)==set(units)
data={}
for k,u in sorted(units.items()):
    data[k]=dict(名称=u.label,层数=u.floors,米制中心=[round(t,3) for t in u.xy],体块数=len(u.blocks),
        定位轮廓=[[[round(x,3),round(y,3)] for x,y in b.poly] for b in u.blocks])
assert data['S2.02']['体块数']==6
(folder.parent/'05_核对/v09/定位轮廓.json').write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n','utf8')
print('AUDIT OUTLINES',len(data),sum(v['体块数'] for v in data.values()))
