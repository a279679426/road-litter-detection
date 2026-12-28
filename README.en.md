# Road Litter Detection

[简体中文](README.md) · **English** · [Project details](https://a279679426.github.io/en/road-litter-detection.html)

## How do I compare four YOLO11 road litter runs using results.csv?

Compare four YOLO11 experiments on 17 road litter classes. Trace each validation score back to the final row of its CSV log.

## Validation results

Each row shows the final epoch. Select a run to inspect its full history.

| Run | Epochs | mAP50 | mAP50–95 |
|---|---:|---:|---:|
| [exp3](results/exp3/results.csv) | 20 | 47.60% | 27.33% |
| [exp4](results/exp4/results.csv) | 50 | 71.02% | 45.04% |
| [exp42](results/exp42/results.csv) | 100 | 80.96% | 53.02% |
| [exp5_e200](results/exp5_e200/results.csv) | 200 | 84.93% | 56.55% |

## Quick start

Explore the table immediately. To train, supply YOLO annotations in the class order defined by `dataset.yaml`.

```sh
python train.py --check
python -m pip install -r requirements.txt
python train.py --epochs 1 --batch 2
```

Place images in `dataset/images/train` and `dataset/images/val`. Mirror those splits under `dataset/labels` with matching filename stems. The first command checks directories and the last runs one epoch.

## Usage notes

Checked epoch counts and two metrics in four CSV files. No retraining.

These are separate runs. Epoch count alone cannot explain differences. The original dataset, weights and complete training environment are unavailable.

## Files and resources

[train.py](train.py) · [dataset.yaml](dataset.yaml) · [summary.md](summary.md) · [Notices](NOTICE.md)
