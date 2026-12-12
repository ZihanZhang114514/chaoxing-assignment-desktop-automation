# 在屏幕上查找图像
import pyautogui
import time
import winsound
print("Program will start in 3 seconds")
time.sleep(3)
winsound.Beep(1200,500)
#try:
location = pyautogui.locateOnScreen(
    'single.png'  # 要查找的图像文件路径
)  # 返回Box对象(left, top, width, height)
#except Exception as e:
 #   return False
# 获取匹配图像的中心点坐标
point = pyautogui.center(location)  # 返回Point(x, y)
print(point)
#列表结构：A,B,C,D,提交
x_list=[]
y_list=[]
"""将A的坐标存入列表"""
x_list[0]=point[0]+49
y_list[0]=point[1]+188
"""将B,C,D的坐标存入列表"""
for i in range(1,4):
    x_list.append(x_list[i-1])
    y_list.append(y_list[i-1]+122)
"""将提交按钮的坐标存入列表"""
x_list[4]=point[0]+1378
y_list[4]=point[1]+755
"""分别点击ABCD"""
for i in range(0,4):
    pyautogui.click((x_list[i],y_list[i]))
    time.sleep(1)
    pyautogui.click((x_list[4],y_list[4]))
    time.sleep(0.5)
    pyautogui.click((x_list[4], y_list[4]))
    time.sleep(0.5)
#return True
