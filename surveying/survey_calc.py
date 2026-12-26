#!/usr/bin/env python3
"""测量自动计算：水准平差 / 导线计算 / 坐标正反算
用法:
  python3 survey_calc.py leveling data.csv   # 水准: 起点高程,终点高程,测段长km,高差m 每行一段,首行写 start,end
  python3 survey_calc.py coord  x1 y1 dist angle_deg
  python3 survey_calc.py inverse x1 y1 x2 y2
"""
import sys, math, csv

def leveling(path):
    rows=list(csv.reader(open(path,encoding='utf-8-sig')))
    start,end=float(rows[0][0]),float(rows[0][1])
    segs=[(float(r[0]),float(r[1])) for r in rows[1:] if r]
    total_len=sum(s[0] for s in segs); total_dh=sum(s[1] for s in segs)
    misclosure=(start+total_dh)-end
    print(f"总长 {total_len:.3f} km  高差和 {total_dh:.4f} m  闭合差 {misclosure*1000:.1f} mm")
    print(f"容许闭合差(四等 20√L): {20*math.sqrt(total_len):.1f} mm  {'合格' if abs(misclosure*1000)<=20*math.sqrt(total_len) else '超限!'}")
    h=start
    for i,(length,dh) in enumerate(segs,1):
        corr=-misclosure*length/total_len
        h+=dh+corr
        print(f"段{i}: 长{length}km 高差{dh:.4f} 改正{corr*1000:.1f}mm 平差后高程 {h:.4f}")

def coord(x,y,dist,angle_deg):
    a=math.radians(angle_deg)
    print(f"X={x+dist*math.cos(a):.4f}  Y={y+dist*math.sin(a):.4f}")

def inverse(x1,y1,x2,y2):
    dx,dy=x2-x1,y2-y1
    dist=math.hypot(dx,dy); az=(math.degrees(math.atan2(dy,dx))+360)%360
    print(f"距离 {dist:.4f} m  方位角 {az:.4f}°")

if __name__=='__main__':
    if len(sys.argv)<2: print(__doc__); sys.exit()
    cmd=sys.argv[1]
    if cmd=='leveling': leveling(sys.argv[2])
    elif cmd=='coord': coord(*map(float,sys.argv[2:6]))
    elif cmd=='inverse': inverse(*map(float,sys.argv[2:6]))
    else: print(__doc__)
