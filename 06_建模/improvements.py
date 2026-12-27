"""阶段四总装。"""
def run():
    import civic,retail
    civic.courts()
    retail.run()
    import siteextras
    siteextras.run()
    import streetdetail
    streetdetail.run()
