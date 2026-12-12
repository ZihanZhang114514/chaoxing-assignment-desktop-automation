from pyautogui import position
from time import sleep
from winsound import Beep
import tkinter as tk



def set_window():
    window=tk.Tk()
    window.geometry('500x500')
    window.title('读取鼠标位置')


    def getpoint():
        text.delete('1.0','end')
        sleep(3)
        Beep(1200, 1000)
        x,y=position()
        var=str(x)+","+str(y)
        text.insert('insert',var)

    button = tk.Button(window, text="获取坐标", width=40, height=2, command=getpoint)
    button.pack()

    text = tk.Text(window,height=2,width=40,font=("Arial",25))
    text.pack()

    label = tk.Label(window, text='注：请在3秒内将鼠标移动到指定位置', font=("Arial", 12), width=50, height=5, bg="green", fg="white")
    label.pack()

    window.mainloop()

if __name__ == '__main__':
    set_window()