from typing import Dict, List
from flask import Request as FlaskRequest
from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError

class Calculator2:
    def __init__(self, driver_handler: DriverHandlerInterface) -> None:
        self.__driver_handler = driver_handler

    def calculate(self, request: FlaskRequest) -> Dict:
        body = request.get_json()
        input_data = self.__validate_body(body)
        first_process_result = self.first_process(input_data)
        second_process_result = self.second_process(first_process_result)
        third_process_result = self.third_process(second_process_result)
        return self.formated_response(third_process_result)

    
    def __validate_body(self, body: Dict) -> List[float]:
        if "numbers" not in body:
            raise HttpUnprocessableEntityError("Body mal formatado!") 
        input_data = body["numbers"]
        return input_data
    
    def first_process(self, numbers: List) -> float:
        new_numbers = [number * 11 for number in numbers]
        return new_numbers
    
    def second_process(self, numbers: list) -> float:
        new_numbers = [number ** 0.95 for number in numbers]
        return new_numbers
    
    def third_process(self, numbers: List) -> float:
        return self.__driver_handler.standard_derivation(numbers)
    
    def formated_response(self, calc_result: float) -> Dict:
        return {
            "data": {
                "Calculator": 2,
                "result": round(calc_result, 2)
            }
        }
        
        

