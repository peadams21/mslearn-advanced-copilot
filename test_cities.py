import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_cities_route_spain():
    """
    Test the /countries/Spain/cities route to ensure it returns the correct list of cities for Spain.
    """
    response = client.get('/countries/Spain/cities')
    assert response.status_code == 200
    cities = response.json()
    # Spain must exist in the data and only Seville should be present
    assert isinstance(cities, list)
    assert cities == ['Seville']
    # Ensure cities that do not exist are not included
    assert 'Madrid' not in cities
    assert 'Barcelona' not in cities
