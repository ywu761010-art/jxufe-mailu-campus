"""在全新 Blender 后台会话运行，调用方法见项目说明。"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import scene
scene.build()
