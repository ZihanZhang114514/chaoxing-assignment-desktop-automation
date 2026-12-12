import os
import time
from tkinter import messagebox

import easyocr
import numpy as np
# import sounddevice as sd
import pyautogui

SUBMIT=[1579,156]#提交作业按键坐标
NEXT_QUESTION=[1327,1482]#下一题按钮坐标
DECIDE_SUBMIT=[1255,89]#确定提交
START_TEST=[1258,346]#开始测试
SECOND_START_TEST=[1414,986]#确定开始测试
RETURN_TO_MAIN=[1167,166]
COF=0.9

#进入页面开始答题
def start_test():
    pyautogui.click(START_TEST[0],START_TEST[1])
    time.sleep(0.5)
    pyautogui.click(SECOND_START_TEST[0],SECOND_START_TEST[1])
    time.sleep(2)

#询问声音播放函数
def play_ask_audio():
  pyautogui.hotkey("alt", "t")#开麦
  time.sleep(1)
  os.system('start Solve_question.wav')
  time.sleep(6)
  os.system('taskkill /f /im PotPlayerMini64.exe')
  pyautogui.hotkey("alt", "t")  # 关麦
  time.sleep(8)

#指令声音播放函数
def command():
    pyautogui.hotkey("alt", "t")  # 开麦
    time.sleep(1)
    os.system('指令.mp3')
    time.sleep(8.3)
    os.system('taskkill /f /im PotPlayerMini64.exe')
    pyautogui.hotkey("alt", "t")  # 关麦
    time.sleep(8)

def ocr_answer_from_doubao():
    reader = easyocr.Reader(['en', 'ch_sim'])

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
    print("识别结果：", recognized_text)
    options=[]
    for c in recognized_text:
        if c in "ABCD":
            options.append(c)#遍历，找出选项并存入列表
    return options

def click_option(options):
    for option in options:
        print(option)
        if option=='A':
            location=pyautogui.locateCenterOnScreen('A.png',confidence=COF)
            print(location)
            pyautogui.click(location)  # 点击选项
        elif option=='B':
            location=pyautogui.locateCenterOnScreen('B.png',confidence=COF)
            print(location)
            pyautogui.click(location)  # 点击选项
        elif option=='C':
            location=pyautogui.locateCenterOnScreen('C.png',confidence=COF)
            print(location)
            pyautogui.click(location)  # 点击选项
        elif option=='D':
            location=pyautogui.locateCenterOnScreen('D.png',confidence=COF)
            print(location)
            pyautogui.click(location)  # 点击选项
        else:
            messagebox.showerror("错误","未获取到选项")
            return False
    return True

def handin():
    try:
        pyautogui.locateCenterOnScreen('finial.png',confidence=0.85)
        pyautogui.click(SUBMIT[0],SUBMIT[1])
        #messagebox.showwarning("注意","提交函数错误调用")
        time.sleep(0.5)
        pyautogui.click(DECIDE_SUBMIT[0],DECIDE_SUBMIT[1])
        #返回主菜单并放下一章
        time.sleep(0.5)
        return_to_main()
        start_test()
        #messagebox.showinfo("提示","答题完成")
        return True
    except:
        return False#还没到最后一节

def next_question():
    time.sleep(1)
    pyautogui.moveTo(NEXT_QUESTION[0],NEXT_QUESTION[1])
    pyautogui.click()

def return_to_main():
    pyautogui.click(RETURN_TO_MAIN[0],RETURN_TO_MAIN[1])
    time.sleep(1.2)

def main():
    global if_click
    play_ask_audio()
    options=ocr_answer_from_doubao()
    if options:
        if_click=click_option(options)

    if if_click:
        next_question()
        if_handin=True
        if if_handin:
            return True
        else:
            return True
    else:
        return False

if __name__ == "__main__":
    print("Programme will start in 3 seconds...")
    time.sleep(3)
    command()#发送命令
    #start_test()
    i=0
    tof=True
    while(tof):
        tof=main()
        i+=1
        if i>=20:
            command()