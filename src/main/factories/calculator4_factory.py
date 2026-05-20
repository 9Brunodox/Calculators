from src.calculators.calculator_4_test import Calculator4
from src.drivers.numpy_handler import NumpyHandler

def calculator4_factory():
    driver_handler = NumpyHandler()
    calc = Calculator4(driver_handler=driver_handler)
    return calc