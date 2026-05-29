import pyxel

class personnage:
    def __init__(self, x, y):
        self.x=x
        self.y=y
        self.index=1
        
    def update(self):
        if pyxel.btn(pyxel.KEY_UP):
            self.y-=1
        if pyxel.btn(pyxel.KEY_DOWN):
            self.y+=1
        if pyxel.btn(pyxel.KEY_LEFT):
            self.x-=1
            self.index=-1
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.x+=1
            self.index=1
            
    def draw(self):
        pyxel.blt(self.x, self.y, 0, 0, 56, 8*self.index, 8, 15, 0, 1)




class Fleur:
    def __init__(self, x, y):
        self.x=x
        self.y=y
        self.indey=11
        
    def update(self, x_zombie,_yzombie):
        if pyxel.frame_count(10):
            if x_zombie==self.x and _yzombie==self.y:
                self.index=12
        self.index=11

    
    def draw(self):
        
        #pour dessiner la fleur au millieu (-4)
        pyxel.blt(self.x-4, self.y-4, 0, 0, 8*self.indey, 8, 8, 15, 0, 1)

class App:
    def __init__(self):
        pyxel.init(128, 128, title="TAC O TAC") # nom à changer
        pyxel.load("U4.pyxres")
        self.perso=personnage(50, 50)
        self.fleur=Fleur(64, 64)
        
        pyxel.run(self.update, self.draw)
        
    def update(self):
        self.perso.update()
        self.fleur.update(10,10)
    
    def draw(self):
        pyxel.cls(11)
        
        #dessine la fleur
        self.fleur.draw()
        
        #dessine le joueur
        self.perso.draw()


App()
    