from particula import Particula
import json

class Cons:
    def __init__(self):
        self.__lista = []

    def agregar_final(self, particula:Particula):
        self.__lista.append(particula)

    def agregar_inicio(self, particula:Particula):
        self.__lista.insert(0, particula)

    def mostrar(self):
        for v in self.__lista:
            print(v)

    def __str__(self):
        return "".join(
            str(v) + "\n" for v in self.__lista
        )
    
    def __len__(self):
        return(
            len(self.__lista)
        )
    
    def __iter__(self):
        self.cont = 0

        return self
    
    def __next__(self):
        if self.cont < len(self.__lista):
            part = self.__lista[self.cont]
            self.cont += 1
            return part
        
        else:
            raise StopIteration
        
    def guardar(self, ubicacion):
        try:
            with open(ubicacion, 'w') as archivo:
                listas = [particula.to_dict() for particula in self.__lista]
                print(listas)
                json.dump(listas, archivo, indent=5)
                return 1
        except:
            return 0
    

    def abrir(self, ubicacion):
        try:
            with open(ubicacion, 'r') as archivo:
                listas = json.load(archivo)
                self.__lista = [Particula(**particula)for particula in listas]
                return 1
        except:
            return 0
        
    def get_lista(self):
        return self.__lista