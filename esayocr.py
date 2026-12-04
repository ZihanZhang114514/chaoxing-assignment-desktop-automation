import pyautogui
import easyocr
import numpy as np
import time
# 初始化 OCR（只英文）
time.sleep(3)
reader = easyocr.Reader(['en','ch_sim'])

# 1. 定义要截的区域：(左上角x, 左上角y, 宽度, 高度)
region = (2095, 330, 391, 198)  # 你自己改坐标

# 2. 区域截图 → 得到 PIL Image（在内存里）
screenshot_img = pyautogui.screenshot(region=region)
screenshot_np = np.array(screenshot_img)
# 3. 直接把 Image 传给 EasyOCR！
result = reader.readtext(screenshot_np)

# 4. 提取文字
text_list = [item[1] for item in result]
recognized_text = ' '.join(text_list)
for c in recognized_text:
    if c in "ABCD":
        print(c)

print("识别结果：", recognized_text)