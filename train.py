from argparse import ArgumentParser
from pathlib import Path
import tempfile

def main():
    parser = ArgumentParser(description='Train YOLO11 on a local labelled dataset')
    parser.add_argument('--data', type=Path, default=Path('dataset'))
    parser.add_argument('--epochs', type=int, default=200)
    parser.add_argument('--batch', type=int, default=20)
    parser.add_argument('--model', default='yolo11n.yaml')
    parser.add_argument('--check', action='store_true', help='Check local layout without loading Ultralytics')
    args = parser.parse_args()
    base = args.data.resolve()
    for folder in ['images/train', 'images/val', 'labels/train', 'labels/val']:
        if not (base / folder).is_dir():
            parser.error(f'Missing {base / folder}')
    if args.check:
        print('Found training and validation folders.')
        return
    from ultralytics import YOLO
    import json
    config = Path(__file__).with_name('dataset.yaml').read_text(encoding='utf-8')
    with tempfile.TemporaryDirectory() as tmp:
        spec = Path(tmp) / 'dataset.yaml'
        spec.write_text('path: ' + json.dumps(base.as_posix()) + '\n' + config, encoding='utf-8')
        YOLO(args.model).train(data=str(spec), epochs=args.epochs, batch=args.batch,
                               imgsz=640, workers=4, optimizer='SGD', close_mosaic=10,
                               project='runs/train', name='experiment', cache=False)

if __name__ == '__main__':
    main()
