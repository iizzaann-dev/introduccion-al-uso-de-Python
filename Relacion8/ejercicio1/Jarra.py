class Jarra:
    def __init__(self, capacidad: int, contenido: int = 0):
        self.capacidad = capacidad
        self.contenido = contenido
        
    def llenar(self, ):
        self.contenido = self.capacidad
        
    def vaciar(self):
        self.contenido = 0
        
    def servir(self, cantidad: int):
        if cantidad > self.contenido:
            raise ValueError("Cantidad insuficiente")
        else:
            self.contenido -= cantidad
            
    
    def llenar_desde(self, jarra: Jarra):
        
        if jarra.contenido == 0 and self.contenido == 0 or self.contenido == self.capacidad and jarra.contenido == jarra.capacidad:
            pass
        
        if self.capacidad - self.contenido <= jarra.contenido:
            self.llenar()
            jarra.servir(self.capacidad - self.contenido)
            
        
        elif self.capacidad - self.contenido > jarra.contenido:
            self.contenido += jarra.contenido 
        
        
    def __str__(self):
        return f"Jarra -> Capacidad: {self.capacidad}; Contenido: {self.contenido}"
        
        
        

jarra1 = Jarra(500)
jarra2 = Jarra(1000)

jarra1.llenar()
jarra2.llenar()

jarra1.servir(200)
jarra2.llenar_desde(jarra1)

print(jarra1)
print(jarra2)
    