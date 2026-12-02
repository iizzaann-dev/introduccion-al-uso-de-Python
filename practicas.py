from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, id_empleado: int, nombre: str, salario_base: float = 0):

        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self):
        pass

    @abstractmethod
    def obtener_rol(self):
        pass

    def __str__(self):
        return f"[{self.id_empleado}] {self.nombre} | Rol: {self.obtener_rol()} | Salario {self.calcular_salario()}"

    def __gt__(self, otro_empleado):
        self.calcular_salario() > otro_empleado.calcular_salario()


class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, id_empleado: int, nombre: str, salario_base: float = 0, bono_fijo: float = 100):
        super().__init__(id_empleado, nombre, salario_base)
        self.bono_fijo = bono_fijo

    def calcular_salario(self):
        return self.calcular_salario() + self.bono_fijo


    def obtener_rol(self):
        return "Tiempo Completo"


class EmpleadoTiempoParcial(Empleado):
    def __init__(self, id_empleado, nombre, horas: int, salario_hora: float):
        super().__init__(id_empleado, nombre)
        self.horas = horas
        self.salario_hora = salario_hora

    def calcular_salario(self):
        return self.horas * self.salario_hora

    def obtener_rol(self):
        return "Tiempo parcial"


class Gerente(Empleado):
    def __init__(self, id_empleado, nombre, salario_base = 0, empleados_a_cargo = 0, comision_por_empleado = 0):
        super().__init__(id_empleado, nombre, salario_base)
        self.empleados_a_cargo = empleados_a_cargo
        self.comision_por_empleado = comision_por_empleado

    def calcular_salario(self):
        return self.salario_base + (self.empleados_a_cargo * self.comision_por_empleado)

    def obtener_rol(self):
        return "Gerente"