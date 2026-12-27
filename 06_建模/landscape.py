"""校园室外空间总装。"""
from modules import *
from sitebase import surface,whitefields
def run():
    import axis,trees
    if SAMPLE:whitefields()
    axis.run()
    if FINAL and 'archonly' not in sys.argv:
        import recreation,grounds
        recreation.run()
        grounds.run()
        if STAGE>=4:
            import improvements
            improvements.run()
    trees.export_plants()
    releasefonts()
