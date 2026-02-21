f'''rom moviepy import VideoFileClip
from tkinter.filedialog import *

vid=askopenfilename()
video=VideoFileClip(vid)

aud=video.audio
aud.write_audiofile("trip.mp3")

print("End")'''

import moviepy.editor
from tkinter.filedialog import *

vid=askopenfilename()
video=moviepy.editor.VideoFileClip(vid)

aud=video.audio
aud.write_audiofile("ee_raathale.mp3")

print("End")