import pytest
from fastapi.testclient import TestClient
import main
from main import app
from database import SessionLocal
from models import Booking

@pytest.fixture
def client():
    # main.bookings.clear()

    db = SessionLocal()
    db.query(Booking).delete()
    db.commit()
    db.close()

    with TestClient(app) as test_client:
        yield test_client
    
    # main.bookings.clear()
    db = SessionLocal()
    db.query(Booking).delete()
    db.commit()
    db.close()