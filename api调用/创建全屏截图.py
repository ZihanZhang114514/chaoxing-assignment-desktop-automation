import pyautogui
import time
import winsound

print("Programme will start in 3 seconds")
time.sleep(3)
winsound.Beep(1200, 500)
pyautogui.keyDown('ctrl')
pyautogui.keyDown('shift')
pyautogui.keyDown('s')
pyautogui.keyUp('ctrl')
pyautogui.keyUp('shift')
pyautogui.keyUp('s')
time.sleep(0.2)
pyautogui.click(1408,225)#点击捕获整张截图
time.sleep(0.2)
pyautogui.keyDown('ctrl')
pyautogui.keyDown('s')
pyautogui.keyUp('ctrl')
pyautogui.keyUp('s')
time.sleep(0.2)
pyautogui.click(1490,159)
time.sleep(0.2)
pyautogui.click(2376,147)
"""
pyautogui.click(2099,330)#点击另存为
time.sleep(0.2)
pyautogui.click(2164,962)#点击保存
"""