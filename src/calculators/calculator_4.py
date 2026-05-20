from typing import Dict, List

from flask import Request as FlaskRequest

from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError


class Calculator4:
    def __init__(self, driver_handler: DriverHandlerInterface) -> None:
        self.__driver_handler = driver_handler

    def calculate(self, request: FlaskRequest) -> Dict:
        body = request.get_json()
        input_data = self.__validate_body(body)
        media = self.__media(input_data)
        formatted_response = self.formatted_response(input_data, media)
        return formatted_response
    
    def __validate_body(self, body: Dict) -> List[float]:
        if "numbers" not in body:
            raise HttpUnprocessableEntityError("Body mal formatado!") 
        input_data = body["numbers"]
        return input_data
    
    def __media(self, numbers: List) -> float:
        media = self.__driver_handler.media(numbers)
        return float(media)
    
    def formatted_response(self, numbers: List[float], media: float) -> Dict:
        return {
            "data": {
                "Calculator": 4,
                "Números": numbers,
                "Soma": sum(numbers),
                "Média": media
            }
        }