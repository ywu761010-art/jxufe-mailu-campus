"""只对待发布的副本执行。逐帧校核字节不变，保留 Blender 原有可定位 Zstandard 索引。
可选工具，要求已有的 Python 3.14。原文件仅仅读取，输入输出不可相同。
"""
from pathlib import Path
import sys,struct,hashlib
import compression.zstd as zstd
def rows(f):
    f.seek(-9,2)
    n,flag,magic=struct.unpack('<IBI',f.read())
    assert magic==0x8f92eab1 and flag==0 and 0<n<65536
    f.seek(-17-8*n,2)
    size=f.tell()
    assert struct.unpack('<II',f.read(8))==(0x184d2a5e,8*n+9)
    data=list(struct.iter_unpack('<II',f.read(8*n)))
    assert size==sum(r[0]for r in data)
    f.seek(0)
    return data
def repack(src,dest,level=8):
    assert dest.resolve()!=src.resolve()
    with src.open('rb')as f,dest.open('xb')as out:
        frames=rows(f)
        table=[]
        for a,b in frames:
            old=f.read(a)
            plain=zstd.decompress(old)
            assert len(plain)==b
            data=zstd.compress(plain,level=level)
            if len(old)<len(data):data=old
            out.write(data)
            table.append(struct.pack('<II',len(data),b))
        n=len(table)
        out.write(struct.pack('<II',0x184d2a5e,8*n+9))
        out.writelines(table)
        out.write(struct.pack('<IBI',n,0,0x8f92eab1))
    digest=hashlib.sha256()
    with src.open('rb')as f,dest.open('rb') as out:
        frames=rows(f);copy=rows(out)
        assert len(frames)==len(copy)
        for (a,b),(c,d) in zip(frames,copy):
            plain=zstd.decompress(f.read(a))
            assert d==b and zstd.decompress(out.read(c))==plain
            digest.update(plain)
    print('ZSTD',src.stat().st_size,'->',dest.stat().st_size,len(frames),'frames',sum(b for a,b in frames),'raw',digest.hexdigest())
if __name__=='__main__':repack(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else 8)
