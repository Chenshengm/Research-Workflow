# Research Workflow

我的科研工作流。把跨项目反复使用的工具、参数和示例放在一起，方便在新实验中直接复用。

## 论文绘图 · 橘子海

**海盐青 `#7BCEC5` × 杏橙 `#F5AF82`**。双主色可以随图分配，在同一篇论文中保持组别与颜色的对应关系。

[完整配色指南](analysis/visualize/colors.md) · [35 色卡](analysis/visualize/palettes/full.svg) · [离线取色器](analysis/visualize/palettes/picker.html) · [七组图例](analysis/visualize/examples/groups.png)

![橘子海精简色卡。两种主色、五种辅助填充和三种线条与文字色。](analysis/visualize/palettes/compact.svg)

| 想做什么 | 从这里开始 |
| --- | --- |
| 在 Python 中取色 | [tangerine_sea.py](analysis/visualize/tangerine_sea.py) |
| 在 Illustrator 中导入色板 | [精简 10 色](analysis/visualize/palettes/compact.ase) · [完整 35 色](analysis/visualize/palettes/full.ase) |
| 在其他绘图软件中录入 HEX 或 RGB | [10 色 CSV](analysis/visualize/palettes/compact.csv) · [35 色 CSV](analysis/visualize/palettes/full.csv) |
| 复用论文图布局 | [双组比较](analysis/visualize/examples/paired.py) · [七组分类](analysis/visualize/examples/groups.py) |

### 快速使用

在仓库根目录运行 Python。读取颜色只需要标准库。

```python
from analysis.visualize.tangerine_sea import BY_NAME, FILLS, LINES

print(BY_NAME["海盐青"])  # #7BCEC5
print(FILLS[:3])         # 海盐青、杏橙、暮霭紫
print(LINES[:3])         # 同一顺序的深色线条
```

安装绘图依赖，运行两个示例。

```bash
python -m pip install -r analysis/visualize/requirements.txt
python -m analysis.visualize.examples.paired
python -m analysis.visualize.examples.groups
```

新生成的 PNG 和 SVG 保存在 `generated/`。示例使用固定随机种子的模拟数据。

![图表示、相似度热图、山脊图和噪声曲线](analysis/visualize/examples/paired.png)
