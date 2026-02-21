from gtts import gTTS
import os

# text="Hello all,how are you?"
pdf=open('terminal.txt')
text=pdf.read()
language='en'

obj=gTTS(text=text,lang=language,slow=False)
obj.save('sample1.mp3')

#to open the audio file automatically you have to use os module
os.system("sample1.mp3")