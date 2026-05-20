import numpy
from typing import List
from .interfaces.driver_handler_interface import DriverHandlerInterface

class NumpyHandler(DriverHandlerInterface):
    def __init__(self) -> None:
        self.__np = numpy

    def standard_derivation(self, numbers: List[float]) -> float:
        return self.__np.std(numbers)
    
    def variance(self, numbers: List[float]) -> float:
        return self.__np.var(numbers)
    
    def media(self, numbers: List[float]) -> float:
        self.numbers = numbers
        soma = sum(numbers)
        tamanho = len(numbers)
        media = soma / tamanho
        return media
