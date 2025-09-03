import sys

sys.path.append(r'D:\yolov8\ultralytics-main')

from ultralytics.data.converter import convert_dota_to_yolo_obb

convert_dota_to_yolo_obb(r'D:\yolov8\ultralytics-main\data')
