

from typing import Dict, List

from src.calculators.calculator_4 import Calculator4


class MockRequest:
    def __init__(self, body: Dict) -> Dict:
        self.json = body

    def get_json(self):
        return self.json

class MockDriverHandler:
    def media(self, numbers: List[float]) -> float:
        return 10

def test_calculate():
    mock_request = MockRequest(body={"numbers": [0, 5, 10, 15, 20]})

    driver = MockDriverHandler()
    calculator_4 = Calculator4(driver)
    response = calculator_4.calculate(mock_request)

    assert isinstance(response, dict)
    assert "data" in response
    assert "Calculator" in response["data"]
    assert "Média" in response["data"]
    assert "Números" in response["data"]
    assert "Soma" in response["data"]

    assert response["data"]["Calculator"] == 4
    assert response["data"]["Média"] == 10
    assert response["data"]["Números"] == [0, 5, 10, 15, 20]
    assert response["data"]["Soma"] == 50

    assert response == {'data': {'Calculator': 4, 'Números': [0, 5, 10, 15, 20], 'Soma': 50, 'Média': 10}}

