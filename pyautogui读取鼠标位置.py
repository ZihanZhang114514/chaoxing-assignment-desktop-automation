import pyautogui
import time
import winsound
time.sleep(3)
winsound.Beep(1200, 1000)
x,y=pyautogui.position()
print(x,y)