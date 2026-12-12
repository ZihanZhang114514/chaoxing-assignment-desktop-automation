import cv2
import numpy as np
import pyautogui
import time
import winsound
from PIL import ImageChops
from ultralytics import YOLO

from 比像素差确定是否播放完成.是否播放完成 import compare_images_simple

# 解决中文路径/截图兼容问题（可选，建议添加）
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

# ======================
# 核心配置（你需要根据自己的情况修改）
# ======================
MODEL_PATH_PLAY = 'play.pt'  # 训练好的最佳模型路径
MODEL_PATH_END = 'end.pt'
CONFIDENCE_THRESHOLD_PLAY = 0.35  # 置信度阈值（可调，# 比如0.6/0.8）
CONFIDENCE_THRESHOLD_END = 0.6  # 置信度阈值
#TARGET_CLASS_NAME = 'your_target_class'  # 你训练时标注的目标类别名（比如"button"、"login"）
SCREENSHOT_REGION = None  # 可选：只截指定区域 (x, y, width, height)，全屏则设为None
ACTION_DELAY = 0.5  # 识别到目标后执行操作的延迟（秒）

#-------------------------------------------------------------------------
#以下为识别视频播放结束标志的代码

# ======================
# 1. 加载YOLO模型
# ======================
def load_yolo_model_play():
    """加载训练好的YOLOv8模型"""
    model_play = YOLO(MODEL_PATH_PLAY)
    # 设为评估模式（推理用）
    model_play.eval()
    print(f"✅ 播放模型加载成功：{MODEL_PATH_PLAY}")
    return model_play

def load_yolo_model_end():
    model_end = YOLO(MODEL_PATH_END)
    model_end.eval()
    print(f"✅ 结束模型加载成功：{MODEL_PATH_END}")
    return model_end

# ======================
# 2. YOLO识别目标 + PyAutoGUI执行操作
# ======================
def detect_end_and_act(model_end):
    """截图 → YOLO识别 → 执行自动化操作"""
    # 1. 截取屏幕（全屏/指定区域）
    screenshot = pyautogui.screenshot(region=SCREENSHOT_REGION)
    # 转成OpenCV格式（YOLO需要）
    frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

    # 2. YOLO推理（识别目标）
    results = model_end(
        frame,
        conf=CONFIDENCE_THRESHOLD_END,  # 置信度阈值
        iou=0.45,  # IOU阈值（过滤重复框）
        verbose=False  # 关闭推理日志
    )

    # 3. 解析识别结果
    detected = False
    target_x, target_y = 0, 0
    for r in results:
        boxes = r.boxes
        if boxes is not None:
            for box in boxes:
                # 获取类别名和置信度
                cls_name = model_end.names[int(box.cls)]
                conf = float(box.conf)

                # 只处理目标类别
                if cls_name == "item":#寻找结束标志
                    detected = True
                    # 获取目标框的中心点坐标（屏幕坐标）
                    x1, y1, x2, y2 = box.xyxy[0]
                    # 计算中心点（如果是指定区域截图，需要加偏移）
                    center_x = int((x1 + x2) / 2)
                    center_y = int((y1 + y2) / 2)

                    # 如果是指定区域截图，修正坐标到全屏
                    if SCREENSHOT_REGION:
                        center_x += SCREENSHOT_REGION[0]
                        center_y += SCREENSHOT_REGION[1]

                    target_x, target_y = center_x, center_y
                    print(f"✅ 识别到目标 [{cls_name}]，置信度：{conf:.2f}")
                    break  # 找到第一个目标就停止

    # 4. 识别到目标后执行操作
    if detected:
        # 可选：移动鼠标到目标位置（加小延迟更自然）
        pyautogui.moveTo(target_x, target_y, duration=0.2)
        time.sleep(ACTION_DELAY)
        #pyautogui.press('down', 60, 0.1)#操控键盘滑动到页面底端
        # 执行你需要的操作（替换成你的实际操作）
        # 示例1：点击目标
        ##pyautogui.click(target_x, target_y)
        # 示例2：按回车键
        ## pyautogui.press('enter')
        # 示例3：输入文字
        # pyautogui.typewrite('hello world')

        return True  # 标记为已执行操作
    else:
        print("❌ 未识别到目标")
        return False

    #--------------------------------------------------------

def if_none():
    try:
        if_none=pyautogui.locateCenterOnScreen(MODEL_PATH_END)
        if if_none is not None:
            return True
    except:
        return False
def slidetobottom():  # 操控键盘滚动至页面底端
    try:
       detail=pyautogui.locateOnScreen("detail.png", confidence=0.8)
       if detail:
          point_of_detail=pyautogui.center(detail)
          pyautogui.click(point_of_detail)
          time.sleep(0.5)
          pyautogui.press('down', 60, 0.1)
       return True
    except Exception as e:
           return False

#slidetobottom的函数已集成到detect_end_and_act中

def playvideo(model_play):
    """截图 → YOLO识别 → 执行自动化操作"""
    # 1. 截取屏幕（全屏/指定区域）
    screenshot = pyautogui.screenshot(region=SCREENSHOT_REGION)
    # 转成OpenCV格式（YOLO需要）
    frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

    # 2. YOLO推理（识别目标）
    results = model_play(
        frame,
        conf=CONFIDENCE_THRESHOLD_PLAY,  # 置信度阈值
        iou=0.45,  # IOU阈值（过滤重复框）
        verbose=False  # 关闭推理日志
    )

    # 3. 解析识别结果
    detected = False
    target_x, target_y = 0, 0
    for r in results:
        boxes = r.boxes#???????
        if boxes is not None:
            for box in boxes:
                # 获取类别名和置信度
                cls_name = model_play.names[int(box.cls)]
                conf = float(box.conf)

                # 只处理目标类别
                if cls_name == "play":#寻找播放按钮
                    detected = True
                    # 获取目标框的中心点坐标（屏幕坐标）
                    x1, y1, x2, y2 = box.xyxy[0]
                    # 计算中心点（如果是指定区域截图，需要加偏移）
                    center_x = int((x1 + x2) / 2)
                    center_y = int((y1 + y2) / 2)

                    # 如果是指定区域截图，修正坐标到全屏
                    if SCREENSHOT_REGION:
                        center_x += SCREENSHOT_REGION[0]
                        center_y += SCREENSHOT_REGION[1]

                    target_x, target_y = center_x, center_y
                    print(f"✅ 识别到目标 [{cls_name}]，置信度：{conf:.2f}")
                    break  # 找到第一个目标就停止

    # 4. 识别到目标后执行操作
    if detected:
        # 可选：移动鼠标到目标位置（加小延迟更自然）
        pyautogui.moveTo(target_x, target_y, duration=0.2)
        time.sleep(ACTION_DELAY)

        # 执行你需要的操作（替换成你的实际操作）
        # 示例1：点击目标
        pyautogui.click(target_x, target_y)
        # 示例2：按回车键
        pyautogui.press('enter')
        # 示例3：输入文字
        # pyautogui.typewrite('hello world')

        return True  # 标记为已执行操作
    else:
        print("❌ 未识别到目标")
        return False


def detect_Insertion_Question():
    try:
        location = pyautogui.locateOnScreen(
            'single.png'  # 要查找的图像文件路径
        )  # 返回Box对象(left, top, width, height)

        # 获取匹配图像的中心点坐标
        point = pyautogui.center(location)  # 返回Point(x, y)
        print("找到题目位置：", point)

        # 列表结构：A,B,C,D,提交
        x_list = []
        y_list = []

        """将A的坐标存入列表"""
        x_list.append(point[0] + 49)
        y_list.append(point[1] + 188)

        """将B,C,D的坐标存入列表"""
        for i in range(1, 4):
            x_list.append(x_list[i - 1])
            y_list.append(y_list[i - 1] + 122)

        """将提交按钮的坐标存入列表"""
        x_list.append(point[0] + 1378)
        y_list.append(point[1] + 755)

        """分别点击ABCD + 提交"""
        for i in range(0, 4):
            pyautogui.click((x_list[i], y_list[i]))
            time.sleep(1)
            pyautogui.click((x_list[4], y_list[4]))
            time.sleep(0.5)
            pyautogui.click((x_list[4], y_list[4]))
            time.sleep(0.5)
            if pyautogui.locateCenterOnScreen("single.png", confidence=0.8) is None:
                break
        # 缩进修复
        return True

    except Exception as e:
        # 可以打印错误信息方便调试
        print("错误原因：", e)
        return False
def nextpassage():
    """点击下一节，返回是否成功"""
    try:
        location_of_next = pyautogui.locateOnScreen('next.png', confidence=0.8)
        if location_of_next:
            point_of_next = pyautogui.center(location_of_next)
            pyautogui.click(point_of_next[0], point_of_next[1])
            print("已点击下一节按钮")
            return True
        else:
            print("未找到下一节按钮图片")
            return False
    except Exception as e:
        print(f"下一节按钮识别失败：{e}")
        return False

def if_not_finish():
    '''检测是否有“本章节有任务点未完成”弹窗'''
    try:
        pyautogui.locateOnScreen('if_not_finish.png', confidence=0.8)
        return True#检测到未完成弹窗
    except Exception as e:
        return False

def click_not_finish():
    try:
        location_of_next=pyautogui.locateOnScreen('next_of_if_not_finish.png', confidence=0.8)
        if location_of_next:
            point_of_not_finished_next = pyautogui.center(location_of_next)
            pyautogui.click(point_of_not_finished_next[0], point_of_not_finished_next[1])
            print("已点击“是否有任务点未完成”里的下一节按钮")
            return True
    except Exception as e:
        print("“是否有任务点未完成”里的下一节按钮识别失败：{e}")
        return False

    def compare_images_simple():

        img1 = pyautogui.screenshot()
        winsound.Beep(1200, 500)
        time.sleep(2)
        img2 = pyautogui.screenshot()
        winsound.Beep(1200, 500)
        if img1.size != img2.size:
            print("尺寸不同，无法直接对比")
            return False

        diff = ImageChops.difference(img1, img2)
        diff_pixel = diff.getbbox()
        if diff_pixel is None:
            return 1.0  # 完全相同
        else:
            # 计算差异像素占比
            diff_count = sum(diff.convert("L").point(lambda p: p > 0 and 1).getdata())
            total = img1.size[0] * img1.size[1]
            return 1 - diff_count / total

def slide_a_bit():
    point=pyautogui.locateCenterOnScreen('detail.png', confidence=0.8)
    pyautogui.click(point[0], point[1])
    time.sleep(1)
    pyautogui.press('down',5)

def seek_video(model_play):
    play_success = playvideo(model_play)
    while True:
        ifnp=nextpassage()
        if play_success:
            print("识别成功！开始播放视频！")
            break
        else:
            print("暂时未识别到播放按钮，向下滑动一点")
            slide_a_bit()
            play_success = playvideo(model_play)
        if play_success:
            print("终于识别成功了，开始播放视频")
            break
        else:
            print("暂时未识别到播放按钮，向下滑动一点")
            slide_a_bit()
            play_success = playvideo(model_play)
        if ifnp is True:
            ifnf = if_not_finish()
            if ifnf is False:  # 无“这一节未完成”
                return True
            else:
                ifcnp = click_not_finish()
                if ifcnp:
                    return True
                else:
                    return False
    return True

def main():
    time.sleep(3)
    winsound.Beep(1200, 1000)  # 启动提示音
    print("程序开始运行")
    #检测是否“暂无内容”
    if_None=if_none()
    if if_None:
        if_click_success=nextpassage()
        if if_click_success:
            return True
        else:
            return False


    model_play= load_yolo_model_play()#加载ai模型，识别各种按钮
    model_end = load_yolo_model_end()
    # 滚动到底部
    ##slidetobottom()#考虑到有些课视频在上题在下，所以不无脑滑到底部
    ##time.sleep(3)

    # 播放视频（修复：调用函数并接收返回值）
    #没看到视频就自动下一节
    ifseek_video=seek_video(model_play)
    if ifseek_video is False:#若没有找到视频
        winsound.Beep(1200, 1000)
        slidetobottom()
        if nextpassage():
            ifnf = if_not_finish()
            if ifnf is False:  # 无“这一节未完成”
                return True
            else:
                ifcnp = click_not_finish()
                if ifcnp:
                    return True
                else:
                    return False


    # 等待视频播放（关键：添加循环等待，直到识别到结束标志）
    print("等待视频播放完成...")
    time.sleep(2)#防止yolo误识别暂停键
    while True:
        #time.sleep(10*60)
        is_end = compare_images_simple()  # 接收结束标志识别结果
        if is_end is False:
            return False
        else:
            if (is_end>=0.9):
                is_end = True
            else:
                is_end = False
        if is_end:  # 识别到结束标志才退出循环，原逻辑写反了！
            slidetobottom()
            if nextpassage():
                ifnf=if_not_finish()
                if ifnf is False:#无“这一节未完成”
                    return True
                else:
                    ifcnp=click_not_finish()
                    if ifcnp:
                        return True
                    else:
                        return False
        time.sleep(0.3)
        ifdiq=detect_Insertion_Question()
        if ifdiq:
            print("识别到插入题并点击")
        else:
            pass

        time.sleep(5)
    print("检测到结束播放标志！准备下一节")
    #slidetobottom()#滑动到底部，确保点得到
    #slidetobottom的函数已集成到detect_end_and_act中
    if_recogonize=nextpassage()
    if if_recogonize:
        time.sleep(5)
        if_recognized_window=if_not_finish()#识别是否有“未完成”弹窗
    else:
        print("未识别到下一节，程序终止！")
        winsound.Beep(1200, 1000)
        return False
    if if_recognized_window:#若返回true,则说明有弹窗,执行点击
        if_click_success = click_not_finish()
        if if_click_success:
            return True
        else:
            print("未识别到，程序终止")
            winsound.Beep(1200, 1000)
            return False
    else:
        return True

if __name__ == "__main__":
    tof=True
    while tof:
        tof=main()