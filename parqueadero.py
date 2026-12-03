from abc import ABC, abstractmethod
from datetime import datetime
from math import ceil
import re

class vehiculo(ABC):
     def __init__(self,placa,propietario):
          self.propietario=propietario
          self._placa=None
          self.placa=placa

     @property
     def placa(self):
          return self._placa

     @placa.setter
     def placa(self,nueva_placa):
          valor=valor.strip().upper()
          if not re.fullmatch(r"[A-Z]{3}\d{2}[A-Z0-9]", valor):
               raise ValueError (
                    f"placa invalida"
               )
          self._placa=valor

          @staticmethod
          def horas_a_cobrar(minutos):
               return max(1, ceil(minutos / 60))

          @staticmethod
          def cobro_con_tope(horas, tarifa, tope):
               dias,horas_restan=divmod(horas,24)
               return (dias*tope)+min(horas_restan*tarifa,tope)

          @abstractmethod
          def calcular_cobro(self, horas):

         
           def __repr__(self):
               return f"{type(self).__name__}(placa={self.placa!r},propietario={self.propietario!r})"


class carro(vehiculo):
       TARIFA_HORA=4000
       TOPE_DIARIO=30000

       def calcular_cobro(self,horas):
            return self.cobro_con_tope(horas,self.TARIFA_HORA,self.TOPE_DIARIO)


class moto(vehiculo):
     TARIFA_HORA=2000
     TOPE_DIARIO=12000

     def calcular_cobro(self,horas):
            return self.cobro_con_tope(horas,self.TARIFA_HORA,self.TOPE_DIARIO)

     
class camion(vehiculo):
     TARIFA_HORA=8000
     RECARGO_FIJO=5000

     def calcular_cobro(self,horas):
            return (horas,self.TARIFA_HORA)+self.RECARGO_FIJO

class paqueadero:
     def __init__(self,nombre,capacidad):
          self.nombre=nombre
               

