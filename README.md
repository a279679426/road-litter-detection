# 道路垃圾检测实验

**简体中文** · [English](README.en.md) · [项目详情](https://a279679426.github.io/road-litter-detection.html)

## 怎么从 YOLO11 训练日志比较四组道路垃圾检测结果？

对照 4 组 YOLO11 实验，查看 17 类道路垃圾检测在不同训练轮次下的验证指标。每组数据都可追溯到原始 CSV。

## 验证集结果

每组取最后一轮。点击实验名查看逐轮记录。

| 运行 | 轮次 | mAP50 | mAP50–95 |
|---|---:|---:|---:|
| [exp3](results/exp3/results.csv) | 20 | 47.60% | 27.33% |
| [exp4](results/exp4/results.csv) | 50 | 71.02% | 45.04% |
| [exp42](results/exp42/results.csv) | 100 | 80.96% | 53.02% |
| [exp5_e200](results/exp5_e200/results.csv) | 200 | 84.93% | 56.55% |

## 快速开始

只看结果可以直接打开下表。重新训练时，先按 `dataset.yaml` 的类别顺序准备自己的 YOLO 标注。

```sh
python train.py --check
python -m pip install -r requirements.txt
python train.py --epochs 1 --batch 2
```

把图片放进 `dataset/images/train` 和 `dataset/images/val`，标签放在对应的 `dataset/labels` 子目录，图片和标签同名。第一条命令检查目录，最后一条试跑一轮。

## 使用说明

核对 4 组 CSV 的轮次及两项指标，验证目录检查。未重新训练。

历史记录来自不同实验，不能只凭轮次推断提升原因。原始数据、权重和完整训练环境未打包。

## 相关文件

[train.py](train.py) · [dataset.yaml](dataset.yaml) · [summary.md](summary.md) · [组件与许可](NOTICE.md)
