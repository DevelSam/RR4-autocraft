import time
import keyboard
import pyautogui
import threading

loop = True
print("Наведитесь на кнопку изготовление и нажмите Enter чтобы запустить скрипт, \n для остановки скрипта нажмите ctrl")
def stop_clicker():
    global loop
    while loop:
        if  keyboard.is_pressed("ctrl"):
            loop = False
            break
        time.sleep(0.1)
            
    
   
def clicker():
    global loop
    while loop: 
        if keyboard.is_pressed("enter") :
            while loop:
                    pyautogui.click()
                    time.sleep(4)
                    if not loop:
                         break
                    keyboard.press_and_release("space")
                    time.sleep(0.1)
                    if not loop:
                         break
    time.sleep(0.1)

clicker_thread = threading.Thread(target=clicker)
clicker_thread.start()

stop_clicker()

clicker_thread.join()

print("Скрипт крафта завершён")