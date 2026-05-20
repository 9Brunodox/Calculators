from typing import Dict
from pytest import raises
from src.calculators.calculator_1 import Calculator1


class MockRequest:
    def __init__(self, body: Dict)-> None:
        self.json = body

    def get_json(self):
        return self.json

def test_calculate():
    mock_request = MockRequest(body={"number": 3})

    calculator_1 = Calculator1()

    response = calculator_1.calculate(mock_request)
    
    assert "data" in response
    assert "Calculator" in response["data"]
    assert "result" in response["data"]

    assert response["data"]["Calculator"] == 1
    assert response["data"]["result"] == 15.71

def test_calculate_with_body_error():
    mock_request = MockRequest(body={"num": 3})
    calculator_1 = Calculator1()

    with raises(Exception) as excinfo:
        calculator_1.calculate(mock_request)
    
    assert "Body mal formatado!" in str(excinfo.value)



