from flask import Flask
import threading
import pygame
import random as rd
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)

audioSelection = ('audio.mp3') # add your custom audio here

def play_sound():
    pygame.mixer.init()
    pygame.mixer.music.load(audioSelection[rd.randint(0,3)])
    pygame.mixer.music.play()

@app.route('/play', methods=['GET']) # you can change it from /play to whatever you want
def trigger_sound():
    threading.Thread(target=play_sound).start()
    return "beep", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) # you can also change this to your liking
