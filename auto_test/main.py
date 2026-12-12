import time
import easyocr
import numpy as np
import winsound
import pyautogui
import os

def seek_locations():
    try:
      loc_A=list(pyautogui.locateAllOnScreen("A.png"))
      loc_B=list(pyautogui.locateAllOnScreen("B.png"))
      loc_C=list(pyautogui.locateAllOnScreen("C.png"))
      loc_D=list(pyautogui.locateAllOnScreen("D.png"))
      return loc_A, loc_B, loc_C, loc_D
    except:
        return False

def seek_hand_in():
  while True:
    try:
        pyautogui.locateCenterOnScreen("hand_in.png")
    except:
        location = pyautogui.locateCenterOnScreen("detail.png")
        if location:
            pyautogui.click(location)
            pyautogui.press('down',1,0.1)
        else:
            return False
    else:
        pyautogui.press('up',2,0.1)
        return True

def ask_DouBao(i):
    number=str(i+1)
    pyautogui.hotkey("alt", "t")#开麦
    time.sleep(1)
    os.system('start solve_0'+number+".mp3")
    time.sleep(5)
    os.system("taskkill /f /im PotPlayerMini64.exe")
    pyautogui.hotkey("alt", "t")#关麦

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
    for c in recognized_text:
        if c in "ABCD":
            return c

    return "F"

def click_option(locations,i):
        """box对象类似于结构体，不能直接解包，需要先从其中提取出数据然后处理，赋值，传参"""
        box = locations[i]  # 获取对应索引的Box对象
        x = box.left + box.width / 2  # 计算框的中心x坐标
        y = box.top + box.height / 2  # 计算框的中心y坐标 # 传递对应题号的选项的坐标
        pyautogui.click(x, y)
        return True

def submit():
    pyautogui.press('down',2,0.1)
    location_of_first_submit=pyautogui.locateCenterOnScreen("hand_in.png")
    if location_of_first_submit==None:
        return False
    pyautogui.click(location_of_first_submit)
    time.sleep(1)
    location_of_last_submit=pyautogui.locateCenterOnScreen("confirm_submit.png")
    if location_of_last_submit==None:
        return False
    pyautogui.click(location_of_last_submit)
    return True

#以下程序为完成一个章节的刷题后，自动转到下一节的函数

def slide_to_bottom():
    location=pyautogui.locateCenterOnScreen("detail.png")#定位到“章节详细”，点击鼠标，接着发送键盘
    x,y=location
    pyautogui.moveTo(x,y)
    pyautogui.click()
    pyautogui.press('down', 10, 0.1)#用方向键滑动到底部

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

def main():
    """以下代码用来使所有题显现出来"""
    if_seekture=seek_hand_in()
    if if_seekture is False:
        return False
    """接下来寻找坐标"""
    loc_A, loc_B, loc_C, loc_D = seek_locations()
    for i in range(0,3):
        ask_DouBao(i)
        time.sleep(8)#延时8秒让豆包解题
        option=ocr_answer_from_doubao()
        print(option)
        if option=="F":
            return False
        if option=='A':
            if_recognized = click_option(loc_A, i)  # 向点击函数传递坐标列表和循环次数
        elif option=='B':
            if_recognized = click_option(loc_B, i)
        elif option=='C':
            if_recognized = click_option(loc_C, i)
        elif option=='D':
            if_recognized = click_option(loc_D, i)
        else:
            return False
        if if_recognized is False:
            return False
    """循环完成，先提交"""
    if_submit=submit()
    if if_submit is False:
        return False
    """循环完成，干下一节"""
    if_there_is_nextpassage=nextpassage()
    if if_there_is_nextpassage is False:
        while if_there_is_nextpassage is False:
            slide_to_bottom()
            if_there_is_nextpassage = nextpassage()

    time.sleep(2.5)
    """成功滑动到底部，点击下一节"""
    if_not_fin=if_not_finish()
    if if_not_fin:
        if_click_success=click_not_finish()
        if if_click_success is False:
           return False
    else:
        return True


if __name__ == "__main__":
    print("Program will start 3 seconds...")
    time.sleep(3)
    winsound.Beep(1600, 500)
    print("Program is running...")
    tof=True
    while tof:
        tof=main()
    print("Program went something wrong!!!!")
    #长鸣三声求助
    winsound.Beep(1600, 500)
    winsound.Beep(1600, 500)
    winsound.Beep(1600, 500)
