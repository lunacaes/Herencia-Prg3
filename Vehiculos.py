class Vehiculos:

    def __init__ (self, fecha_fabricacion, vin_chasis, vin_motor):

        self.fecha_fabricacion = fecha_fabricacion
        self.vin_chasis = vin_chasis
        self.vin_motor = vin_motor

    def obtener_fecha_fabricacion(self):
        return self.fecha_fabricacion   

    def obtener_vin_chasis(self):
        return self.vin_chasis

    def obtener_vin_motor(self):
        return self.vin_motor


   