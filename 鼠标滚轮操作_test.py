import pyautogui
import time
import winsound
time.sleep(3)#休眠一会，等待用户打开课程页面
winsound.Beep(1200, 1000)#beep提醒用户开始跑了
print("程序开始运行！")

#while True:
    #time.sleep(15 * 60)  # 休眠15分钟，等待视频播放完成后跑

pyautogui.moveTo(1376, 465)
pyautogui.scroll(-10000)  # 滑动到页面底端
pyautogui.scroll(-10000)  # 滑动到页面底端
pyautogui.click(1000,630)#播放视频
time.sleep(2)  # 休眠一段时间后点下一节
pyautogui.moveTo(1376, 465)
pyautogui.scroll(-10000)  # 滑动到页面底端
pyautogui.scroll(-10000)  # 滑动到页面底端
pyautogui.click(1679, 1306)  # 点击下一节
time.sleep(2)
pyautogui.click(1508, 898)  # 若任务点未完成，学习通会弹出提示，这条指令用来跳过
print("测试程序运行完成！")
winsound.Beep(1200, 200)