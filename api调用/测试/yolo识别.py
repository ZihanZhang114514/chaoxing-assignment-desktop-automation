import cv2
import pyautogui
from ultralytics import YOLO
import torch
import numpy as np
import time

# 安全加载
torch.serialization.add_safe_globals([torch.nn.modules.container.Sequential])
MODEL_PATH_YOLO = "best.pt"
CONFIDENCE_THRESHOLD = 0.25  # 调低更容易检测到
SCREENSHOT_REGION = None


def load_yolo_model_play():
    try:
        vision_model = YOLO(MODEL_PATH_YOLO)
        print(f"✅ YOLO 模型加载成功：{MODEL_PATH_YOLO}")
        return vision_model
    except Exception as e:
        print(f"❌ 模型加载失败：{str(e)}")
        raise


def seek(vision_model):
    print("🔍 开始截图检测...")

    # 1. 截图
    screenshot = pyautogui.screenshot(region=SCREENSHOT_REGION)
    frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

    # 2. YOLO 推理（关键：加 stream=True 更稳定）
    results = vision_model.predict(
        frame,
        conf=CONFIDENCE_THRESHOLD,
        iou=0.45,
        verbose=False  # 关闭冗余日志
    )

    # 3. 解析结果（修复版！！！）
    for result in results:
        boxes = result.boxes
        if len(boxes) == 0:
            print("⚠️ 未检测到任何目标")
            continue

        # 遍历所有检测框
        for box in boxes:
            # 坐标
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            # 类别 & 置信度
            cls_id = int(box.cls[0])
            cls_name = vision_model.names[cls_id]
            conf = round(float(box.conf[0]), 2)

            # ========== 这里会输出！==========
            print(f"🎯 检测到目标：{cls_name} | 置信度：{conf} | 坐标：({x1},{y1}) → ({x2},{y2})")


def main():
    vision_model = load_yolo_model_play()
    seek(vision_model)


if __name__ == "__main__":
    print("⏳ 3秒后开始检测...")
    time.sleep(3)
    main()