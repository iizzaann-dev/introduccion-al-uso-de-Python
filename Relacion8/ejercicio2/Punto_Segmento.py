import math

class Punto:
    def __init__(self, coordenadaX: int = 0, coordenadaY: int = 0):
        if not (-100 <= coordenadaX <= 100) or not (-100 <= coordenadaY <= 100):
            raise ValueError("Las coordenadas deben estar entre -100 y 100")
        
        self.coordenadaX = coordenadaX
        self.coordenadaY = coordenadaY
        
        
    def __eq__(self, punto: Punto):
        iguales = False
        
        if self.coordenadaX == punto.coordenadaX and self.coordenadaY == punto.coordenadaY:
            igualdad = True
            
        return igualdad
    
    
    
    def __str__(self):
        return f"Punto -> Coordenada X: {self.coordenadaX}; Coordenada Y: {self.coordenadaY}"


class Segmento:
    def __init__(self, puntoA: Punto = Punto(0,0), puntoB: Punto = Punto(1,1)):
        self.puntoA = puntoA
        self.puntoB = puntoB
        
        
    def longitud(self):
        disX = self.puntoA.coordenadaX - self.puntoB.coordenadaX
        disY = self.puntoB.coordenadaY - self.puntoB.coordenadaY
        
        return math.sqrt(disX**2 + disY**2)
        
    def __eq__(self, value):
        igualdad = False
        if self.puntoA == Segmento.puntoA and self.puntoB == Segmento.puntoB:
            igualdad = True
            
        return igualdad

    def __str__(self):
        return f"Segmento -> Punto A: {self.puntoA}; Punto B: {self.puntoB}"
        

punto1 = Punto(3, 4)
punto2 = Punto(3, -3)

print(punto1)
print(punto2)

segmento = Segmento(punto1, punto2)
print(segmento)
print(segmento.longitud())

