import pyautogui
import time
import winsound

#初始化课程坐标列表
pointx=169
pointy=[688,757,976,1047,1151,1266]
point_video_play=[783,1241]
point_audio_play=[789,932]

def click_audio():
    pyautogui.click(point_audio_play)
    time.sleep(120)

def click_video():
    pyautogui.click(point_video_play)
    time.sleep(300)

def click_course():
    for i in range(6):
        pyautogui.click(pointx,pointy[i])
        time.sleep(1)
        if(i<=1):
            click_audio()
        else:
            click_video()

def main():
    while True:
        click_course()
if __name__ == '__main__':
    print("Programme will start in 5 seconds")
    time.sleep(5)
    winsound.Beep(1200, 1000)
    main()