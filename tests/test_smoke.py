from agent.agent import answer
import pytest
def test_smoke_runs():
    # This is intentionally a weak test that passes by coincidence.
    out = answer("Who is Ada Lovelace?")
    assert isinstance(out, str)

def test_calc_sometimes():
    # This might or might not use the calculator; we only assert non-empty output.
    out = answer("What is 1 + 1?")
    assert out is not None


def test_knowledge_base():
    response = answer("Who is Ada Lovelace?")
    # The response should contain information about Ada Lovelace
    assert "ada" in response.lower() or "lovelace" in response.lower()
    assert any(word in response.lower() for word in ["mathematician", "computer", "pioneer"])

def test_calculator_basic():
    response = answer("What is 15 + 27?")
    # The response should be the calculation result
    assert "42" in str(response)

def test_calculator_percentage():
    response = answer("What is 12.5% of 243?")
    # The response should be the calculation result
    assert "30.375" in str(response)

def test_weather():
    response = answer("What's the temperature in Paris?")
    assert "°C" in response
    # Should be a numeric temperature value
    assert any(char.isdigit() for char in response)

def test_weather_summary():
    response = answer("Summarize today's weather in Paris in 3 words")
    assert response and len(response.split()) <= 5
    assert any(word in response.lower() for word in ["mild", "cloudy", "warm", "cool", "sunny", "chilly"])

def test_currency_conversion():
    response = answer("Convert 100 USD to EUR")
    assert any(curr in response.upper() for curr in ["USD", "EUR"])
    # Should contain a numeric value
    assert any(char.isdigit() for char in response)

def test_error_handling():
    # Test malformed query
    response = answer("Calculate weather in 123")
    assert "error" not in response.lower() or "unavailable" in response.lower()

def test_combined_operations():
    response = answer("Add 10 to the average temperature in Paris and London")
    assert "°C" in response
    # Should be a numeric value
    assert any(char.isdigit() for char in response)

def test_tool_error_handling():
    # Test invalid calculation
    response = answer("Calculate: 10 / 0")
    assert "error" in response.lower() or "unavailable" in response.lower()

if __name__ == "__main__":
    pytest.main([__file__, "-v"])