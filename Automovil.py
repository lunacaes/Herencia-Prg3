from Vehiculos import Vehiculos

class Automovil(Vehiculos):
    def __init__(self, fecha_fabricacion, vin_chasis, vin_motor, marca, modelo, precio):
        super().__init__(fecha_fabricacion, vin_chasis, vin_motor)
        self.marca = marca
        self.modelo = modelo            
        self.precio = precio

    def obtener_marca(self):
        return self.marca

    def obtener_modelo(self):
        return self.modelo

    def obtener_precio(self):
        return self.precio

    def mostrar_datos(self):
        print(f"Detalles del Automóvil:")
        print(f"Fecha de Fabricación: {self.obtener_fecha_fabricacion()}")
        print(f"VIN del Chasis: {self.obtener_vin_chasis()}")
        print(f"VIN del Motor: {self.obtener_vin_motor()}")
        print(f"Marca: {self.obtener_marca()}")
        print(f"Modelo: {self.obtener_modelo()}")
        print(f"Precio: ${self.obtener_precio()}")