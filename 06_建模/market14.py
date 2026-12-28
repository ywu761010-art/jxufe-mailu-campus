"""商街与两座食堂。承接 v13 钟楼与生肖，v14 的店招视现场顺序而定。"""
from modules import *
from study10 import items,declare,newgroups
import signs14,halls14,plaza14,grade14
def prepare():
    import plan
    plan.grade=grade14.level
    signs14.init()
    halls14.prepare()
    for k in ('S7.01','S7.P'):
        u=newgroups.get(k) or units[k]
        items[k]['src']=items[k]['src'].replace('U15','U19')
        u.sources=u.sources.replace('U15','U19')
    u=units['S7.01']
    v=items[u.key]
    west=' '.join('F%03d'%n for n in range(10,34))+' U05 U13 U20'
    v.update(ver=14,src=v['src']+' '+west,grade='钟楼及商街实拍，店牌单独注明',
      obs=v['obs']+'。两端楼梯、中间一组双扶梯，街心环座和上层拼砖，按拍摄顺序复核两层可读牌面',
      est=v['est']+'。牌面分界和沿街尺寸估计，钟楼端入塔后楼梯路径暂拟，临时广告与营业时间不核',cams=v['cams']+' '+' '.join(f'S{i}'for i in range(21,41))+' S56 S57 S58 S59')
    u.note=v['obs']+'。估计或待核包括'+v['est']+'。'
    u.sources=' '.join(dict.fromkeys((u.sources+' '+west).split()))
    declare('S7.02','F001 F002 F003 F004 F005 F006 F102 F104 F106 F107 F108 F109 F110 F111 F112 F113 F114 U04 U14',
          '灰金门框、二楼高窗和两头短筒拱。东口分台石阶，红砖中带和灰石边道、木条椅、树池及双灯，无二楼外廊和跨街桥',
          '窗数、树池间距、楼背、级数和广告墙分格，遮挡字留空',' '.join(f'S{i}' for i in range(44,53))+' S60 S61',14,'现场两端和反向立面')
def planting(trees):
    # 旧版示意树位落到新台阶、入口或玻璃大厅内。其余行道树不挪到画面外。
    for r in list(trees.plantlog):
        zone,kind,x,y,h,name=r
        if -201.<x<-196. and 308<y<326 or -156<x<-153 and 286<y<312 or -171<x<-169 and 289<y<306:
            trees.plantlog.remove(r)
            bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
def finish(sc):
    plaza14.run()
    from shopdata14 import CUES
    import signs9
    keys={r['牌号'] for r in signs9.records}
    assert keys==set(CUES),(keys-set(CUES),set(CUES)-keys)
    sc['14商街复核']=f'{len(keys)} 块带号牌板，含未读、重复角牌和广告。店铺数量不能由此推算。'
    sc['14现场注记']='12 月 28 日拍摄。F 为独立照片序号，U19 继承第十三阶段钟楼、生肖更正，U15 保留一教原意。'
    for k in ('dblue14','dshadow14','dsky14','ddoor14','dsmoke14'):
        if k in materials:
            sh=materials[k].node_tree.nodes.get('Principled BSDF')
            sh.inputs['Roughness'].default_value=.246
            sh.inputs['Metallic'].default_value=.361
            sh.inputs['Emission Color'].default_value=sh.inputs['Base Color'].default_value
            sh.inputs['Emission Strength'].default_value=.28
