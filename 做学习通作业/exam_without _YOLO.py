import os
import time
import numpy as np
#import cv2
import whisper
#import sounddevice as sd
import winsound
#from ultralytics import YOLO
import pyautogui
import easyocr
#from modelscope.models.nlp.qwen.qwen_generation_utils import switch

#加载模型与核心配置
auto_model=whisper.load_model("base")#加载语音识别模型
ACTION_DELAY = 0.5
CONFIDENCE_THRESHOLD = 0.9
'''
MODEL_PATH_YOLO="best.pt"
CONFIDENCE_THRESHOLD=0.7
SCREENSHOT_REGION = None  # 可选：只截指定区域 (x, y, width, height)，全屏则设为None
  # 识别到目标后执行操作的延迟（秒）
'''
'''
def load_yolo_model_play():
    """加载训练好的YOLOv8模型"""
    vision_model= YOLO(MODEL_PATH_YOLO)
    # 设为评估模式（推理用）
    vision_model.eval()
    print(f"✅ 选项模型(YOLO)加载成功：{MODEL_PATH_YOLO}")
    return vision_model
'''
#询问声音播放函数
def play_ask_audio():
  pyautogui.hotkey("alt", "t")#开麦
  time.sleep(1)
  os.system('start Solve_question.wav')
  time.sleep(6)
  os.system('taskkill /f /im PotPlayerMini64.exe')
  pyautogui.hotkey("alt", "t")  # 关麦
  time.sleep(8)

def ocr_answer_from_doubao():
    reader = easyocr.Reader(['en', 'ch_sim'])

    # 1. 定义要截的区域：(左上角x, 左上角y, 宽度, 高度)
    region = (477,1187, 250,35)  # 你自己改坐标

    # 2. 区域截图 → 得到 PIL Image（在内存里）
    screenshot_img = pyautogui.screenshot(region=region)
    screenshot_np = np.array(screenshot_img)
    # 3. 直接把 Image 传给 EasyOCR！
    result = reader.readtext(screenshot_np)

    # 4. 提取文字
    text_list = [item[1] for item in result]
    recognized_text = ' '.join(text_list)
    print("识别结果：", recognized_text)
    options = [] # 答案列表
    for c in recognized_text:
        if c in "ABCD80":
            if c=='8':
                c="B"
            if c=='0':
                c='D'
            options.append(c)
    return options

    if not options:
        return options

    return None


#语音识别不准，先注释掉
"""
#录豆包声音并识别，返回存储答案的形参
def listen_and_recognize_memory(duration=10.0, fs=16000):

    录音并直接在内存识别，不写盘
    :param duration: 录音时长（秒）
    :param fs: 采样率，Whisper 推荐 16000
    :return: A/B/C/D 或 None

    print(f"正在听 {duration} 秒...")

    # 👉 直接在内存录音，得到 numpy 数组
    audio_data = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype="float32"
    )
    sd.wait()  # 等待录音结束

    # 👉 直接把内存数据喂给 Whisper，不写盘！
    audio = audio_data.flatten()
    result = auto_model.transcribe(audio, language="en", fp16=False)

    text = result["text"].strip().upper()
    print("识别结果:", text)

    # 只提取第一个出现的 ABCD
    for c in text:
        if c in "ABCD":
            return c#返回存储答案的字符
    return None
 """
#ai认不出来，改用传统图像识别
'''
def click_option(option,vision_model):
    # 1. 截取屏幕（全屏/指定区域）
    screenshot = pyautogui.screenshot()
    # 转成OpenCV格式（YOLO需要）
    frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

    # 2. YOLO推理（识别目标）
    results = vision_model(
        frame,
        conf=CONFIDENCE_THRESHOLD,  # 置信度阈值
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
                cls_name = vision_model.names[int(box.cls)]
                conf = float(box.conf)

                # 只处理目标类别
                if cls_name == option:#寻找选项按钮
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
       # pyautogui.press('enter')
        # 示例3：输入文字
        # pyautogui.typewrite('hello world')

        return True  # 标记为已执行操作
    else:
        print("❌ 未识别到目标")
        return False
'''

def click_option_without_AI(options):
    for option in options:
        if(option=='A'):
            position=pyautogui.locateCenterOnScreen("A.png", confidence=CONFIDENCE_THRESHOLD)
            pyautogui.click(position)

        elif(option=='B'):
            position=pyautogui.locateCenterOnScreen("B.png", confidence=CONFIDENCE_THRESHOLD)
            pyautogui.click(position)

        elif(option=='C'):
            position=pyautogui.locateCenterOnScreen("C.png", confidence=CONFIDENCE_THRESHOLD)
            pyautogui.click(position)

        elif(option=='D'):
            position=pyautogui.locateCenterOnScreen("D.png", confidence=CONFIDENCE_THRESHOLD)
            pyautogui.click(position)

        else:
            return False

    return True

def click_next_question():
    screenshot = pyautogui.screenshot()
    location=pyautogui.locateCenterOnScreen("nqe.png",confidence=0.75)
    if location:
        pyautogui.moveTo(location[0], location[1])
        time.sleep(ACTION_DELAY)
        pyautogui.click(location[0], location[1])
        return True
    else:
        print("❌ 未识别到目标")
        return False

#指令声音播放函数
def command():
    pyautogui.hotkey("alt", "t")  # 开麦
    time.sleep(1)
    os.system('指令.mp3')
    time.sleep(8.3)
    os.system('taskkill /f /im PotPlayerMini64.exe')
    pyautogui.hotkey("alt", "t")  # 关麦
    time.sleep(8)

def main():
    #vision_model=load_yolo_model_play()

    play_ask_audio()
    options=ocr_answer_from_doubao()
    print(options)
    if not options:
        print("未识别到目标，程序停止")
        return False
    if_click_true=click_option_without_AI(options)#向点击函数传入选项和模型指针
    if if_click_true is False: #未识别到则退出程序并返回False
        return False
    if_next_question=click_next_question()
    if if_next_question is False:
        return False
    return True

if __name__ == "__main__":
    print("Program will start running 5 seconds later... ")
    time.sleep(5)
    winsound.Beep(1200, 1000)  # 播放提示音
    command()
    tof=True
    while tof:
        tof=main()
    #高声呼救三声
    print("Program is interrupted!!! ")
    time.sleep(5)
    winsound.Beep(1200, 1000)
    winsound.Beep(1200, 1000)
    winsound.Beep(1200, 1000)


