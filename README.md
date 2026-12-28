# 道路垃圾检测实验 / road-litter-detection

简体中文 · [English](README.en.md)

**用 YOLO11 研究 17 类道路垃圾检测，附训练入口与四组结果。**

YOLO11 experiments for road litter recognition.

面向实验复盘，能对照训练配置和指标变化。

## 项目入口

[train.py](train.py)

## 当前范围

交接包有训练记录，完整数据集需独立取得。

---

<!-- catalog-intro-end -->
## Road Litter Detection · 道路垃圾检测

道路垃圾 17 类 YOLO11 实验，保留四组训练日志和 200 轮验证记录。

Explore four YOLO11 training runs on a 17-class road litter dataset.

200 轮实验最后一行的验证集 mAP50 为 **84.93%**，mAP50–95 为 **56.55%**。
[各组实验结果和原始 CSV](summary.md) · [类别顺序](dataset.yaml)

## 准备自己的数据

按 dataset.yaml 类别顺序提供 YOLO 格式标注。数据放在 dataset/images/train、dataset/images/val 两个目录，标签对应 dataset/labels/train 和 dataset/labels/val。每张图片和标签使用相同的文件名主干。训练入口不附原始图片、预训练权重或上游整套源码。

```sh
python train.py --check
python -m pip install -r requirements.txt
python train.py --epochs 1 --batch 2
```

第一步只检查目录存在性，最后一步执行一次短训练。通过 `--data` 指定其他数据根目录。可移植的入口使用 yolo11n.yaml，历史模型与本机硬件配置不完整，无法保证重现实验数值。见 [来源与授权](NOTICE.md)。
