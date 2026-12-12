import pyautogui
import time
import winsound
def seek_question():
    try:
        if pyautogui.locateOnScreen("close.png") is not None:
            print("识别到关闭键")
            point_close = pyautogui.locateCenterOnScreen("close.png")
            winsound.Beep(1200, 500)
            winsound.Beep(1200, 500)
            point_A=[]
            point_A.append(point_close[0]-2141)
            point_A.append(point_close[1]+282)
            pyautogui.click(point_A)
            pyautogui.click(point_close)
            return True
    except:
        print("暂时未弹出题目")
        return False

def main():
    winsound.Beep(1200, 500)
    while True:
        seek_question()
        time.sleep(5)

if __name__ == '__main__':
    print("Programme will start in 5 seconds...")
    time.sleep(5)
    main()
