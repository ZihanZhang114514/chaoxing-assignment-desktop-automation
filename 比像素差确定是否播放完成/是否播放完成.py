import pyautogui
import winsound
from PIL import Image, ImageChops
import time

def compare_images_simple():

    img1 = pyautogui.screenshot()
    winsound.Beep(1200, 500)
    time.sleep(2)
    img2 = pyautogui.screenshot()
    winsound.Beep(1200, 500)
    if img1.size != img2.size:
        return "尺寸不同，无法直接对比"

    diff = ImageChops.difference(img1, img2)
    diff_pixel = diff.getbbox()
    if diff_pixel is None:
        return 1.0  # 完全相同
    else:
        # 计算差异像素占比
        diff_count = sum(diff.convert("L").point(lambda p: p > 0 and 1).getdata())
        total = img1.size[0] * img1.size[1]
        return 1 - diff_count / total


# 使用
if __name__ == "__main__":
    print("Programme will start in 3 seconds...")
    time.sleep(3)
    for i in range(3):
        compare_images_simple()
        score = compare_images_simple()
        print(f"相似度: {score:.2%}")
    print('程序运行完成')
    winsound.Beep(1200, 1000)
