"""仅为观察外观的日景天空与水波，图案由程序噪声产生。"""
import bpy
def clouds(t,normal,ramp,sky):
    n=t.nodes;L=t.links.new
    # normal 指向取景反方向。低空拉伸云底，仅作用于相机可见的背景。
    vec=n.new('ShaderNodeVectorMath');vec.operation='MULTIPLY'
    vec.inputs[1].default_value=(1.38,1.,2.4);vec.location=(-1070,-875)
    L(normal.outputs['Normal'],vec.inputs[0])
    no=n.new('ShaderNodeTexNoise');no.location=(-860,-875)
    no.inputs['Scale'].default_value=4.19;no.inputs['Detail'].default_value=7.1
    no.inputs['Roughness'].default_value=.598;no.inputs['Distortion'].default_value=.23
    L(vec.outputs[0],no.inputs[0])
    cut=n.new('ShaderNodeValToRGB');cut.location=(-620,-885)
    cut.color_ramp.interpolation='EASE'
    a,b=cut.color_ramp.elements
    a.position=.438;a.color=(0,0,0,1)
    b.position=.712;b.color=(.795,.795,.795,1)
    p=cut.color_ramp.elements.new(.535);p.color=(.106,.106,.106,1)
    L(no.outputs['Fac'],cut.inputs[0])
    mx=n.new('ShaderNodeMixRGB');mx.location=(-175,-696)
    L(cut.outputs[0],mx.inputs[0]);L(ramp.outputs[0],mx.inputs[1])
    mx.inputs[2].default_value=(1.67,1.73,1.81,1.)
    L(mx.outputs[0],sky.inputs[0])
def ripples(n,L,no,bump):
    # 按主风向拉伸两组小尺度波，保留近岸反射
    v=n.new('ShaderNodeTexCoord');v.location=(-1350,-230)
    a=n.new('ShaderNodeVectorMath');a.operation='MULTIPLY';a.location=(-1130,-373)
    a.inputs[1].default_value=(.89,2.7,1)
    L(v.outputs['Object'],a.inputs[0])
    fine=n.new('ShaderNodeTexNoise');fine.location=(-900,-364)
    fine.inputs['Scale'].default_value=4.17;fine.inputs['Detail'].default_value=3.67
    fine.inputs['Roughness'].default_value=.61;fine.inputs['Distortion'].default_value=.17
    L(a.outputs[0],fine.inputs[0])
    plus=n.new('ShaderNodeMixRGB');plus.location=(-610,-328)
    L(no.outputs['Fac'],plus.inputs[1]);L(fine.outputs['Fac'],plus.inputs[2])
    plus.inputs[0].default_value=.41
    L(plus.outputs[0],bump.inputs['Height'])
    bump.inputs['Strength'].default_value=.337
    bump.inputs['Distance'].default_value=.063

