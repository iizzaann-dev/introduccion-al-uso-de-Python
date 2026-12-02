# practica32.py
# Introducción al uso de Python
# Práctica 3.2. Objetos


# Importamos ABC y abstractmethod para crear una clase abstracta
from abc import ABC, abstractmethod


# --------------------------------------------------
# CLASE EMPLEADO (CLASE ABSTRACTA BASE)
# --------------------------------------------------

class Empleado(ABC):

    # Constructor de la clase Empleado
    def __init__(self, id_empleado: int, nombre: str, salario_base: float = 0):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base

    # Método abstracto que calcula el salario
    @abstractmethod
    def calcular_salario(self) -> float:
        pass

    # Método abstracto que devuelve el rol
    @abstractmethod
    def obtener_rol(self) -> str:
        pass

    # Devuelve una cadena con los datos del empleado
    def __str__(self):
        return f"[{self.id_empleado}] {self.nombre} | Rol: {self.obtener_rol()} | Salario: {self.calcular_salario()}"

    # Compara el salario del empleado actual con otro empleado
    def __gt__(self, otro_empleado):
        return self.calcular_salario() > otro_empleado.calcular_salario()


# --------------------------------------------------
# CLASE EMPLEADO A TIEMPO COMPLETO
# HEREDA DE EMPLEADO
# --------------------------------------------------

class EmpleadoTiempoCompleto(Empleado):

    # Constructor de la clase
    def __init__(self, id_empleado: int, nombre: str, salario_base: float, bono_fijo: float = 100):
        super().__init__(id_empleado, nombre, salario_base)
        self.bono_fijo = bono_fijo

    # Calcula el salario sumando el salario base y el bono fijo
    def calcular_salario(self) -> float:
        return self.salario_base + self.bono_fijo

    # Devuelve el rol del empleado
    def obtener_rol(self) -> str:
        return "Tiempo Completo"


# --------------------------------------------------
# CLASE EMPLEADO A TIEMPO PARCIAL
# HEREDA DE EMPLEADO
# --------------------------------------------------

class EmpleadoTiempoParcial(Empleado):

    # Constructor de la clase
    def __init__(self, id_empleado: int, nombre: str, horas: int, salario_hora: float):
        super().__init__(id_empleado, nombre)
        self.horas = horas
        self.salario_hora = salario_hora

    # Calcula el salario multiplicando las horas por el salario por hora
    def calcular_salario(self) -> float:
        return self.horas * self.salario_hora

    # Devuelve el rol del empleado
    def obtener_rol(self) -> str:
        return "Tiempo Parcial"


# --------------------------------------------------
# CLASE GERENTE
# HEREDA DE EMPLEADO
# --------------------------------------------------

class Gerente(Empleado):

    # Constructor de la clase
    def __init__(self, id_empleado: int, nombre: str, salario_base: float, empleados_a_cargo: int = 0, comision_por_empleado: float = 0):
        super().__init__(id_empleado, nombre, salario_base)
        self.empleados_a_cargo = empleados_a_cargo
        self.comision_por_empleado = comision_por_empleado

    # Calcula el salario sumando el salario base y las comisiones
    def calcular_salario(self) -> float:
        return self.salario_base + (self.empleados_a_cargo * self.comision_por_empleado)

    # Devuelve el rol del gerente
    def obtener_rol(self) -> str:
        return "Gerente"


# --------------------------------------------------
# CREACIÓN DE LOS EMPLEADOS
# --------------------------------------------------

# Creamos un empleado a tiempo completo
pikachu = EmpleadoTiempoCompleto(1, "Pikachu", 1000, 200)

# Creamos un empleado a tiempo parcial
charizard = EmpleadoTiempoParcial(2, "Charizard", 40, 7.5)

# Creamos un gerente
bulbasaur = Gerente(3, "Bulbasaur", 1500, 10, 50)


# --------------------------------------------------
# MOSTRAR LOS SALARIOS DE LOS TRES EMPLEADOS
# --------------------------------------------------

print("SALARIOS DE LOS EMPLEADOS")

print(f"{pikachu.nombre}: {pikachu.calcular_salario()} euros")
print(f"{charizard.nombre}: {charizard.calcular_salario()} euros")
print(f"{bulbasaur.nombre}: {bulbasaur.calcular_salario()} euros")
