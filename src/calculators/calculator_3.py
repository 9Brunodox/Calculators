from typing import Dict, List
from flask import Request as FlaskRequest
from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface
import numpy as np
from src.errors.http_bad_request import BadRequestError
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError

class Calculator3:
    def __init__(self, driver_handler: DriverHandlerInterface) -> None:
        self.__driver_handler = driver_handler

    def calculate(self, request: FlaskRequest) -> Dict:
        body = request.get_json()
        input_data = self.__validate_body(body)
        variance = self.__variance_process(input_data)
        multi = self.__multiplication(input_data) 
        return self.formated_response(variance, multi)


    
    def __validate_body(self, body: Dict) -> List[float]:
        if "numbers" not in body:
            raise HttpUnprocessableEntityError("Body mal formatado!") 
        input_data = body["numbers"]
        return input_data
    
    def __variance_process(self, numbers: List) -> float:
        variance = self.__driver_handler.variance(numbers)
        return float(variance)
    
    def __multiplication(self, numbers: List) -> float:
        multi = 1
        for num in numbers: multi *= num
        return multi
    
    def __verify_results(self, variance: float, multi: float) -> bool:
        if variance > multi:
            raise BadRequestError("Falha no processo: Variância é maior que a multiplicação!") 
        else:
            return True
        
    def formated_response(self, variance: float, multi: float) -> Dict:
        return {
            "data": {
                "Calculator": 3,
                "Variance": variance,
                "Multiplication": multi,
                "success": self.__verify_results(variance, multi)
            }
        }