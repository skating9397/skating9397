# 测量自动计算脚本

道桥检测实习内业常用计算，Python 3，无第三方依赖。

## 功能
- 水准测量平差：闭合差计算、四等容许闭合差 20√L 判定、按测段长比例改正、平差后高程
- 坐标正算：已知点 + 距离 + 方位角 → 新点坐标
- 坐标反算：两点坐标 → 距离 + 方位角

## 用法
```bash
python3 survey_calc.py leveling sample_leveling.csv
python3 survey_calc.py coord 1000 2000 100 45
python3 survey_calc.py inverse 1000 2000 1070.7107 2070.7107
```

水准数据格式：首行 `起点高程,终点高程`，之后每行 `测段长km,高差m`。
- 闭合导线计算：方位角推算、各点坐标、闭合差与相对闭合差
- 混凝土试块强度评定：非统计法（<10组）与统计法（≥10组，λ1按组数取）

```bash
python3 survey_calc.py traverse sample_traverse.csv
python3 survey_calc.py concrete 30 35.2 36.1 34.8 37.0 35.5
```
导线数据格式：首行 `起点X,起点Y,起始方位角`，之后每行 `左角deg,边长m`。
