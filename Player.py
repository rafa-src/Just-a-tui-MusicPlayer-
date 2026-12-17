from pathlib import Path
from random import randint, shuffle

from just_playback import Playback

def conversiontimes (x):
    minutos = x/60
    segundos =  minutos - abs(int(minutos))
    segundos = segundos *60

    if(int(segundos)<10):
        resultado = (str(int(minutos))+ ":"+"0"+str(int(segundos)) )
    else:
        resultado = (str(int(minutos))+ ":" +str(int(segundos)) )
    return  resultado

def toggles(x):
    if (x == True):
        return "Activado"
    else:
        return "Desactivado"


class Player:

    def __init__(self,path):
        self.path = Path(path)
        self.listaSource = []
        self.listaReproduccion = []
        self.songPath = None
        self.sourceCounter = 0
        self.reproduccionCounter = 0
        self.playback = Playback()
        self.volume = 1
        self.shuffle = False
        self.paused = False

    def loadPlaylist(self):
        p = self.path

        lista = list(p.glob("*.flac"))
        lista2 = list(p.glob("*.mp3"))
        lista3 = list(p.glob("*.opus"))
        self.listaSource = lista+lista2+lista3
        self.listaReproduccion.append(self.listaSource[self.sourceCounter])

    def nextSongSource (self):
        if (self.sourceCounter < len(self.listaSource)-1):
            self.sourceCounter +=1
        else:
            self.sourceCounter = 0
            self.songPath = self.listaSource[self.sourceCounter]
            return str(self.songPath).replace('\\', '/')

    def prevSongSource (self):
        if (self.sourceCounter != 0):
             self.sourceCounter -=1
        self.songPath = self.listaSource[self.sourceCounter]
        return str(self.songPath).replace('\\', '/')

    def nextSongReproduccion (self):

        if (self.shuffle == 1):
            if (self.reproduccionCounter < len(self.listaReproduccion)-1):
                self.reproduccionCounter +=1
            elif (self.reproduccionCounter >= len(self.listaReproduccion)-1):
                self.sourceCounter = randint(0,len(self.listaSource)-1)
                self.listaReproduccion.append(self.listaSource[self.sourceCounter])
                self.reproduccionCounter +=1
        else:
            if (self.reproduccionCounter < len(self.listaReproduccion)-1):
                self.reproduccionCounter +=1
            elif (self.reproduccionCounter >= len(self.listaReproduccion)-1):
                self.nextSongSource()
                self.listaReproduccion.append(self.listaSource[self.sourceCounter])
                self.reproduccionCounter +=1
        self.songPath = self.listaReproduccion[self.reproduccionCounter]

    def prevSongReproduccion (self):
        if (self.reproduccionCounter != 0):
            self.reproduccionCounter -=1
        else:
            self.reproduccionCounter = 0
        self.songPath = self.listaReproduccion[self.reproduccionCounter]

    def songDuration (self):
        return conversiontimes(self.playback.duration)

    def timeConcurred (self):
        return conversiontimes(self.playback.curr_pos)

    def songName (self):
        return self.listaReproduccion[self.reproduccionCounter].name

    def playSong(self):
        self.playback.play()

    def pauseSong(self):
        self.paused = True
        self.playback.pause()

    def viewPauseToggle(self):
        return toggles(self.paused)

    def resumeSong(self):
        self.paused = False
        self.playback.resume()

    def closePlayer(self):
        self.playback.stop()
        self.playback.close()

    def loadSong(self):
        direccion = self.listaReproduccion[self.reproduccionCounter]
        self.playback.load_file(str(direccion).replace('\\', '/'))

    def nextSongControl(self):
        self.songPath = self.nextSongReproduccion()
        self.paused = False
        self.loadSong()
        self.playSong()

    def prevSongControl(self):
        self.songPath = self.prevSongReproduccion()
        self.paused = False
        self.loadSong()
        self.playSong()

    def calculateVolume(self):
        return ((pow(100,self.volume)-1)/(100-1))

    def decreaseVolume(self):
        if (self.volume <= 0):
            self.volume = 0
        else:
            self.volume = self.volume -0.02
        self.playback.set_volume(self.calculateVolume())

    def increaseVolume(self):
        if (self.volume >= 1):
            self.volume = 1
        else:
            self.volume = self.volume +0.02
        self.playback.set_volume(self.calculateVolume())

    def volumePercentage(self):
        return round(self.volume*100)

    def shuffleToggle(self):
        if(self.shuffle == False):
            self.shuffle = True
        else:
            self.shuffle = False

    def viewShuffleToggle(self):
        return toggles(self.shuffle)

    def autoPlay(self):
        if (self.paused == False  and self.playback.active == False ):
            self.nextSongControl()

    def pauseResumeControl(self):
        if(self.playback.paused):
            self.resumeSong()
        else:
            self.pauseSong()
