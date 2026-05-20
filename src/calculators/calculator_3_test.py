from typing import Dict, List

from pytest import raises

from .calculator_3 import Calculator3
from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface


class MockRequest:
    def __init__(self, body: Dict)-> None:
        self.json = body

    def get_json(self):
        return self.json
    
class MockDriverHandler:
    def variance(self, numbers: List[float]) -> float:
        return 2
    
class MockDriverHandlerError:
    def variance(self, numbers: List[float]) -> float:
        return 200
    

def test_calculate_with_variance_error():
    mock_request = MockRequest(body={"numbers": [1, 1, 1, 1, 100]})

    driver = MockDriverHandlerError()
    calculator_3 = Calculator3(driver)

    with raises(Exception) as exc_info:
        calculator_3.calculate(mock_request)

    assert str(exc_info.value) == "Falha no processo: Variância é maior que a multiplicação!"



def test_calculate():
    mock_request = MockRequest(body={"numbers": [1, 2, 3, 4, 5]})

    driver = MockDriverHandler()
    calculator_3 = Calculator3(driver)
    response = calculator_3.calculate(mock_request)

    assert isinstance(response, dict)
    assert "data" in response
    assert "Calculator" in response["data"]
    assert "Variance" in response["data"]
    assert "Multiplication" in response["data"]
    assert "success" in response["data"]

    assert response["data"]["Calculator"] == 3
    assert response["data"]["Variance"] == 2
    assert response["data"]["Multiplication"] == 120
    assert response["data"]["success"] is True

    assert response == {'data': {'Calculator': 3, 'Variance': 2.0, 'Multiplication': 120, 'success': True}}

    print(response)
