key_switch_camera = 'c' # apakah kamera terhubung ke hero atau tidak
key_switch_mode = 'z' # bisa melewati  rintangan atau tidak
key_forward = 'w' # langkah maju (di mana kamera melihat)
key_back = 's' # langkah mundur
key_left = 'a' # langkah ke kiri (ke samping kamera)
key_right = 'd' # langkah ke kanan
key_up = 'e' # langkah ke atas
key_down = 'q' # langkah ke bawah
key_turn_left = 'n' # putar kamera ke kanan (dan dunia ke kiri)
key_turn_right = 'm' # putar kamera ke kiri (dan dunia ke kanan)
key_build = 'b' # bangun blok did depan Anda
key_destroy = 'v' # hancurkan blok di depan Anda
key_savemap = 'k'
key_loadmap = 'l'

class Hero():
    def __init__(self, pos, land):
        self.land = land
        self.mode = True # melewati semua mode
        self.hero = loader.loadModel('smiley')
        self.hero.setColor(1, 0.5, 0)
        self.hero.setScale(0.3)
        self.hero.setH(180)
        self.hero.setPos(pos)
        self.hero.reparentTo(render)
        self.cameraBind()
        self.accept_event()
    def cameraBind(self):
        base.disableMouse()
        # base.camera.setH(180)
        base.camera.reparentTo(self.hero)
        base.camera.setPos(0, 0, 1.5)
        self.cameraOn = True
    def cameraUp(self):
        pos = self.hero.getPos()
        base.mouseInterfaceNode.setPos(-pos[0], -pos[1], -pos[2]-3)
        base.camera.reparentTo(render)
        base.enableMouse()
        self.cameraOn = False