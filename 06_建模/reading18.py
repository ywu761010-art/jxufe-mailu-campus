"""现场 F034 至 F046。教工楼前、服务中心与图书馆之间的步道、至善广场。"""
from fieldtools15 import *
import parking18,student18,square18,stone18
REPLACE=set()
def prepare():
    update('S7.15',18,'F034 U25 M01 I01','长楼东端灰墙、横向分带、五栋门牌、临路窗笼与空调。树列分开的停车面见 R20','六层按近照可见窗和航拍长楼轮廓外推。阳台、窗距、后门和屋顶未逐个核实','Q31 Q32 Q33','五栋标牌及近端有实景',home=True)
    spot('R20','R0','宁庐南路',(-225.79,175.71),7.8,'F034 U25 OSM M01 I01','原路邻接楼前支路，车道间的树带有开口。入口黄网格及白线，两侧有汽车','对面楼号不确定。两路横向间距、停车范围、开口和车数估放，不作固定车位清单','Q31 Q32 Q33',18,'楼间停车由使用者确认','02 校内道路')
    update('S4.01',18,'F035 F036 F037 SX18 U25 M01 I01 P20_05 H01_01 M03_02','保留既有北楼和两侧廊。北面大学生服务中心竖牌、玻璃入口、浅色墙和门前阶，宽石板正路分支到横路','竖牌与一楼有据。活动中心北端为路序、光影和形体推定。照片左侧三排窗可辨，屋面和楼层分布、路径坐标未核','Q34 Q35 Q36 Q40 Q52','使用者说明、门牌与北面推定')
    update('S1.02',18,'F037 F038 F039 F040 F042 U25 L93_01 L93_02 I01 M01 P21_18 G34_07 C08_02','西翼端部退台、灰砖实面、窄梯窗、低位侧门和三层横向遮阳板。草坪分段踏石、楼脚景石与侧灯。主门金字、门下方柱','石板两段接横路的相对关系、侧门与角塔的精确开间、楼内用途及背面仍待核。馆名用本机字体替代','Q37 Q38 Q39 Q40 Q42 Q48 Q49 Q52','西侧近照、校图与门厅报道')
    spot('S1.P2','S1','至善广场',(0,14),7.8,'F039 F040 F041 F042 F043 F044 F045 F046 U07 U25 L93_01 L93_02 L93_03 I01 P21_08 P21_09 P21_18 P20_05 G34_07 C08_03','一块双面铭石，朝楼写至善、朝旗台写图文信息中心。旗台白栏，外圈粗石、方树池、黑灯及分段条椅，开阔处留空。保留校训字圃朝向','石头厚度、手写字刻槽、台栏转角与灯具估计。长椅两段布置，有无座椅按照片区分，具体地理段落与数量未定','Q41 Q42 Q43 Q44 Q45 Q46 Q47 Q50 Q51 Q53 Q54',18,'双面由使用者确认，形制参照现场和校方图文','02 至善广场')
def planting(trees):
    parking18.shift(trees)
    square18.plants(trees)
def finish(sc):
    fontcache.clear()
    parking18.apartment(units['S7.15'])
    parking18.driveway(stage.newgroups['R20'])
    student18.service(units['S4.01'])
    student18.library(units['S1.02'])
    student18.atrium(units['S1.02'])
    releasefonts();fontcache.clear()
    u=stage.newgroups['S1.P2']
    stone18.build(u)
    square18.rim(u)
    square18.rail(u)
    finishes()
def finishes():
    b=materials['foyer18'].node_tree.nodes.get('Principled BSDF')
    b.inputs['Emission Color'].default_value=rgbhex('efddbf');b.inputs['Emission Strength'].default_value=.751
    for name in ['glass18','wing18','deep18','bronzeGold18','ash18','mail18','silk18','wash18','cobble18',
                 'rock18','ore18','split18','shade18','seam18','ruby18','pink18','boulder18','rust18','lava18','stonecold18','stonepad18','stonefar18','oak18','granite18']:
        if name not in materials:continue
        m=materials[name];n=m.node_tree.nodes;L=m.node_tree.links.new;b=n.get('Principled BSDF')
        if name in ('glass18','wing18','deep18','bronzeGold18'):
            b.inputs['Metallic'].default_value=.47 if name=='bronzeGold18' else .31
            b.inputs['Roughness'].default_value=.377 if name=='bronzeGold18' else .157
            continue
        isRoad=name=='cobble18'
        isInk=name in ('ruby18','pink18')
        b.inputs['Roughness'].default_value=.483 if isInk else .841
        tc=n.new('ShaderNodeTexCoord');tc.location=(-1187,125)
        xyz=n.new('ShaderNodeVectorMath');xyz.operation='MULTIPLY';xyz.location=(-978,117)
        xyz.inputs[1].default_value=(1.05,1.17,1.94 if not isRoad else 1)
        L(tc.outputs['Object'],xyz.inputs[0])
        no=n.new('ShaderNodeTexNoise');no.location=(-782,117)
        L(xyz.outputs[0],no.inputs['Vector'])
        no.inputs['Scale'].default_value=1.14 if isRoad else 4.26
        no.inputs['Detail'].default_value=6.2;no.inputs['Roughness'].default_value=.756
        ramp=n.new('ShaderNodeValToRGB');ramp.location=(-558,255)
        color=rgbhex(palette[name]);fac=.309 if isInk else .577
        for i in range(2):
            r=ramp.color_ramp.elements[i];r.position=.249+.482*i
            r.color=tuple(c*(1+fac*(2*i-1)) for c in color[:3])+(1.,)
        L(no.outputs[0],ramp.inputs[0])
        h=no.outputs[0];rgb=ramp.outputs[0]
        if isRoad:
            br=n.new('ShaderNodeTexBrick');br.location=(-297,325)
            br.offset=.22;br.offset_frequency=2
            L(tc.outputs['Object'],br.inputs[0]);L(rgb,br.inputs[1])
            br.inputs[2].default_value=rgbhex('776c5d');br.inputs[3].default_value=rgbhex('38392b')
            for key,value in [('Scale',1.),('Mortar Size',.006),('Mortar Smooth',.16),('Brick Width',.174),('Row Height',.163)]:
                br.inputs[key].default_value=value
            h=br.outputs['Fac'];rgb=br.outputs[0]
        L(rgb,b.inputs['Base Color'])
        bump=n.new('ShaderNodeBump');bump.location=(-254,-152)
        bump.inputs['Strength'].default_value=.523
        bump.inputs['Distance'].default_value=.013 if isRoad else .033
        bump.invert=isRoad
        L(h,bump.inputs['Height']);L(bump.outputs[0],b.inputs['Normal'])
