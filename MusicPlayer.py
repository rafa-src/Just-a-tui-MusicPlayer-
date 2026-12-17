
from pathlib import Path
from textual.app import App, ComposeResult
from textual.widgets import Footer, Static

from Player import Player

p = Path(r'') #Here put the path of your Music



class Main (App):

    BINDINGS = [
        ("space","pausaResume", "Pausa y Reanudar"),
        ("q","atras","Atras"),
        ("e","siguiente","Siguiente"),
        ("w","subir","Subir Volumen"),
        ("s", "bajar","Bajar Volumen"),
        ("z","shuffle","Shuffle")
    ]

    def compose(self) -> ComposeResult:
        self.nombreCancion = Static("Cargando...")
        self.duracionCancion =Static("Cargando...")
        self.tiempoTranscurridoCancion = Static("Cargando...")
        self.shuffle = Static("Desactivado")

        yield self.nombreCancion
        yield self.duracionCancion
        yield self.tiempoTranscurridoCancion
        yield self.shuffle
        yield Footer()

    def on_mount(self) -> None:
        self.player = Player(p)
        self.player.loadPlaylist()
        self.player.loadSong()

        self.set_interval(0.25,self.actualizarInfo)
        self.player.playSong()

    def action_pausaResume(self) -> None:
        self.player.pauseResumeControl()

    def action_atras(self)-> None:
        self.player.prevSongControl()

    def action_siguiente(self)-> None:
        self.player.nextSongControl()

    def action_subir(self)-> None:
        self.player.increaseVolume()

    def action_bajar(self)-> None:
        self.player.decreaseVolume()

    def action_shuffle(self) -> None:
        self.player.shuffleToggle()

    def actualizarInfo(self) -> None:
        self.nombreCancion.update(self.player.songName())
        self.duracionCancion.update(self.player.songDuration())
        self.tiempoTranscurridoCancion.update(self.player.timeConcurred())
        self.shuffle.update(self.player.viewShuffleToggle())
        self.player.autoPlay()

app = Main ()
app.run()
