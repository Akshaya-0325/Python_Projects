from plyer import notification
import time

if __name__=="__main__":
    while True:
        notification.notify(
            title="*** Take Rest ***",
            message="Rest is vital for mental health,increases your memory.",
            app_icon="/home/akshaya/Documents/Akhi/Practice/Projects/Notification/rest.png",
            timeout=5)
        time.sleep(10)

#pythonw filename.py