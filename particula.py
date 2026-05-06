from math import factorial, sqrt
from algoritmos import distancia_euclidiana
class Particula:
    def __init__(self, id = "", origen_x = 0, origen_y = 0, destino_x = 0, destino_y = 0, velocidad = 0, red = 0, green = 0, blue = 0, distancia = 0.0):
        self.__id = id
        self.__origen_x = int(origen_x)
        self.__origen_y = int(origen_y)
        self.__destino_x = int(destino_x)
        self.__destino_y = int(destino_y)
        self.__velocidad = int(velocidad)
        self.__red = int(red) if red !="" else 0
        self.__green = int(green) if green !="" else 0
        self.__blue = int(blue) if blue !="" else 0
        self.distancia = distancia_euclidiana(self.__origen_x, self.__destino_x, self.__origen_y, self.__destino_y )
    

    def __str__(self):
        return(
            "id " + self.__id + "\n" +
            "origen x " + str(self.__origen_x) + "\n" +
            "origen y " + str(self.__origen_y) + "\n" +
            "destino x " + str(self.__destino_x) + "\n" +
            "destino y " + str(self.__destino_y) + "\n" +
            "velocidad " + str(self.__velocidad) + "\n" +
            "red " + str(self.__red) + "\n" +
            "green " + str(self.__green) + "\n" +
            "blue " + str(self.__blue) + "\n" +
            "distancia " + str(self.distancia) + "\n"
        #"Peso: " + str(self.__peso) + "\n"

        )
    def to_dict(self):
        return{
            "id": self.__id,
            "origen_x": self.__origen_x,
            "origen_y": self.__origen_y,
            "destino_x": self.__destino_x,
            "destino_y": self.__destino_y,
            "velocidad": self.__velocidad,
            "red": self.__red,
            "green": self.__green,
            "blue": self.__blue,
            "distancia": self.distancia
        }
    @property
    def id(self):
        return self.__id
    
    @property
    def origen_x(self):
        return self.__origen_x
    
    @property
    def origen_y(self):
        return self.__origen_y
    
    @property
    def destino_x(self):
        return self.__destino_x
    
    @property
    def destino_y(self):
        return self.__destino_y
    
    @property
    def velocidad(self):
        return self.__velocidad
    
    @property
    def red(self):
        return self.__red
    
    @property
    def green(self):
        return self.__green
    
    @property
    def blue(self):
        return self.__blue
    



