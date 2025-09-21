from tkinter import *
from gtts import gTTS
import os

p='''Match identical pictures. On each mouse click the picture will be revealed. For each correct match your score will increase by 5. For each incorrect match you lose a point. Play until every card is matched. Try to beat the previous best score. Enjoy!'''

speech=gTTS(text=p, lang="en", slow = False)

speech.save("speech1.mp3")


win =Tk()
win.mainloop()