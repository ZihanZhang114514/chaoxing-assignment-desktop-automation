import pyautogui
import time
import winsound
CONFIDENCE=0.8

time.sleep(3)
winsound.Beep(1200,600)
locationsA=pyautogui.locateAllOnScreen('A.png',confidence=CONFIDENCE)
locationsB=pyautogui.locateAllOnScreen('B.png',confidence=CONFIDENCE)
locationsC=pyautogui.locateAllOnScreen('C.png',confidence=CONFIDENCE)
locationsD=pyautogui.locateAllOnScreen('D.png',confidence=CONFIDENCE)
for location in locationsA:
    print(location)
print("------------------------------")
for location in locationsB:
    print(location)
print("------------------------------")
for location in locationsC:
    print(location)
print("------------------------------")   
for location in locationsD:
    print(location)
