import py5
particulas = []

class Particulas:
    def __init__(self,x,y):
        self.x = x
        self.y = y

        self.vel_x = py5.random(-1.5, 1.5)
        self.vel_y = py5.random(-1.5, 1.5)
        self.vida = 255.0

    def update(self):
        self.x += self.vel_x
        self.y += self.vel_y
        self.vida -= 2.0

        if self.x > py5.width or self.x < 0:
            self.vel_x *= -1
        if self.y > py5.height or self.y < 0:
            self.vel_y *= -1

    def exibir(self):
        py5.stroke(255,self.vida)
        py5.fill(255,self.vida/2)
        py5.circle(self.x,self.y,10)

    def delete(self):
        return self.vida <= 0

def setup():
    py5.size(800,600)

def draw():
    py5.background(20)
    global particulas

    desenhar_teias()

    for particula in particulas:
        particula.update()
        particula.exibir()

    if py5.is_mouse_pressed:
        particulas.append(Particulas(py5.mouse_x, py5.mouse_y))

    particulas = [particula for particula in particulas if not particula.delete()]

def desenhar_teias():
    global particulas
    for i in range(len(particulas)):
        p1 = particulas[i]
        for j in range(i+1,len(particulas)):
            p2 = particulas[j]
            distancia = py5.dist(p1.x,p1.y,p2.x,p2.y)
            if distancia <= 100:
                opacidade = py5.remap(distancia,0,100,255,0)
                py5.stroke(255,opacidade)
                py5.stroke_weight(1)
                py5.line(p1.x,p1.y,p2.x,p2.y)


if __name__ == "__main__":
    py5.run_sketch()

