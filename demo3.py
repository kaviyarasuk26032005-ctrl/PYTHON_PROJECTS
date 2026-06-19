from gtts import gTTS
import os
from tkinter import *
root =Tk()
Canvas=Canvas(root,width=400,height=300)
Canvas.pack()
def textToSpeech():
    text=entry.get()
    output=gTTS(text=text,lang='en')
    output.save('output.mp3')
    os.system('start output.mp3')
entry=Entry(root)
Canvas.create_window(200, 100, window=entry)
button=Button(text="Start",command=textToSpeech)
button.pack()
root.mainloop()