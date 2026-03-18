import pyautogui
import time
import winsound

def slidetobottom():#操控键盘滚动至页面底端
    pyautogui.click(1376,465)
    time.sleep(0.5)
    pyautogui.press('down',50,0.2)

def playvideo():
    location_of_play=pyautogui.locateOnScreen('play.png',confidence=0.8)#获取播放按钮的坐标
    try:
        if location_of_play:
            print("识别到播放按钮，准备点击")
            point_of_play=pyautogui.center(location_of_play)#传递坐标用于后续操作
            pyautogui.click(point_of_play[0],point_of_play[1])#点击开始播放按钮
    except:
        point_of_play=None
        return False

def ifvideoend():
    location_of_sign_of_end=pyautogui.locateOnScreen('sign_of_end.png',confidence=0.8)
    try:
        if location_of_sign_of_end:
            return True
    except:
        return False

def nextpassage():
    location_of_next=pyautogui.locateOnScreen('next.png',confidence=0.8)
    try:
        if location_of_next:
            point_of_next=pyautogui.center(location_of_next)
            pyautogui.click(point_of_next[0],point_of_next[1])
            return True
    except:
        return False





def main():
    time.sleep(3)
    winsound.Beep(1200,1000)#启动提示音
    print("程序开始运行")
    slidetobottom()
    time.sleep(3)

    playvideo()
    if playvideo():
        print("开始播放视频！")
    if not playvideo:
        winsound.Beep(1200,1000)
        print("未识别到播放按钮，程序终止！")
        return
    """
    ifvideoend()
    if not(ifvideoend):
        winsound.Beep(1200,1000)
        print("未识别到视频播放完成标志，程序终止！")
        return
    if ifvideoend:
        print("识别到结束标志，准备执行下一节操作")
    """
    time.sleep(3)
    nextpassage()
    if ifvideoend:
        print("成功识别并点击下一节按钮！")
    else:
        winsound.Beep(1200,1000)
        print("未识别到下一节按钮，程序结束")
        return




if __name__ == "__main__":
    main()