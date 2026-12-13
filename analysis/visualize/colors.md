# 橘子海 · Tangerine Sea

[返回仓库首页](../../README.md) · [离线取色器](palettes/picker.html) · [Python 模块](tangerine_sea.py)

海盐青和杏橙构成整套配色。两组并列时可以等量使用。需要强调局部时，用浅青区分大面积区域，把杏橙留给关键节点或曲线。

## 日常 10 色

![橘子海 10 色](palettes/compact.svg)

| 分组 | 名称 | HEX | RGB | 常用位置 |
| --- | --- | --- | --- | --- |
| A | 海盐青 | `#7BCEC5` | 123, 206, 197 | 主色 |
| B | 杏橙 | `#F5AF82` | 245, 175, 130 | 主色 |
| C | 暮霭紫 | `#C8C3DE` | 200, 195, 222 | 辅助填充 |
| D | 细沙金 | `#EAD39E` | 234, 211, 158 | 辅助填充 |
| E | 浅湾蓝 | `#ABCFE1` | 171, 207, 225 | 辅助填充 |
| F | 贝壳棕 | `#E2C1B5` | 226, 193, 181 | 辅助填充 |
| G | 海沫绿 | `#B9D8CB` | 185, 216, 203 | 辅助填充 |
| — | 深海青 | `#1C6869` | 28, 104, 105 | 青色曲线 |
| — | 赤陶橙 | `#994822` | 153, 72, 34 | 橙色曲线 |
| — | 墨青 | `#20383C` | 32, 56, 60 | 文字、坐标轴、通用描边 |

分类图按 A–G 顺序取色。海盐青与海沫绿等浅色在小尺寸或灰度打印时容易接近，建议配合点形、线型和直接标签。

## 完整 35 色

![橘子海完整色卡，含浅底、深线、中性色和两类色阶](palettes/full.svg)

第三行的辅助填充与第四行的深色逐列配对。Python 的 `FILLS` 和 `LINES` 已按精简版 A–G 的顺序配好。计数和强度用单向色阶，正负差值与相关系数用双向色阶，白色对应零点。

| 版本 | 色值 | Illustrator | 矢量色卡 |
| --- | --- | --- | --- |
| 精简 10 色 | [CSV](palettes/compact.csv) | [ASE](palettes/compact.ase) | [SVG](palettes/compact.svg) |
| 完整 35 色 | [CSV](palettes/full.csv) | [ASE](palettes/full.ase) | [SVG](palettes/full.svg) |

在 GitHub 的文件页下载 [picker.html](palettes/picker.html)，用浏览器打开即可离线切换两个版本，复制单个颜色或整组 HEX、RGB。两个 CSV 是 Python 取色模块的数据源。

## Matplotlib

在仓库根目录执行。海盐青配实线圆点，杏橙配虚线方块。

```python
import matplotlib.pyplot as plt
from analysis.visualize.tangerine_sea import FILLS, LINES, MARKERS, INK

fig, ax = plt.subplots(figsize=(3.5, 2.4), layout="constrained")
for i, values in enumerate(([42, 55, 68, 73], [48, 65, 76, 84])):
    ax.plot([1, 2, 3, 4], values, color=LINES[i], marker=MARKERS[i],
            markerfacecolor=FILLS[i], linestyle=("-", "--")[i], label="AB"[i])
ax.set(xlabel="Epoch", ylabel="Score (%)", xticks=[1, 2, 3, 4])
ax.legend(frameon=False, labelcolor=INK)
fig.savefig("comparison.svg")
```

对称范围的热图可以显式设置 `vmin=-1, vmax=1`。非对称差值可以用 `TwoSlopeNorm(vcenter=0)`。

```python
from analysis.visualize.tangerine_sea import colormap

# ax 是 Matplotlib 坐标轴，matrix 是二维数组
ax.imshow(matrix, cmap=colormap("diverging"), vmin=-1, vmax=1)
```

## 模拟数据示例

[双组图源代码](examples/paired.py) · [七组图源代码](examples/groups.py) · [仅用 10 色的对照图](examples/groups_compact.png)

![双组比较与连续色阶](examples/paired.png)

下图每组有 80 个模拟样本。弦带宽度表示两类之间双向错分的总次数。分布图的白点表示中位数，粗线表示四分位距。混淆矩阵空白格为零。

![七组分类示例](examples/groups.png)

在仓库根目录运行 `python -m unittest discover -s tests`，可检查色值、顺序、RGB 转换及色卡的一致性。
