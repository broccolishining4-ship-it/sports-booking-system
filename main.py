from fastapi import FastAPI, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from datetime import date, time
from pydantic import BaseModel, Field, model_validator
from sqlalchemy.orm import Session 
from database import get_db
from models import Booking


app = FastAPI(
    title="Sports Booking System",
    description="A sports venue reservation system",
    version="1.0.0"
)
app.mount(
    '/ui',
    StaticFiles(directory='static', html=True),
    name = 'ui'
)
class BookingCreate(BaseModel):
    user_id: int = Field(gt=0)
    venue_id: int = Field(gt=0)
    booking_date: date
    start_time: time
    end_time: time

    @model_validator(mode="after")
    def validate_booking_time(self):
        if self.end_time <= self.start_time:
            raise ValueError("结束时间必须晚于开始时间")

        return self

@app.get("/")
def home():
    return {
        "message": "Welcome to Sports Booking System!",
        "status": "success"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

# 模拟场馆数据
venues = [
    {
    "id": 1,
    "name": "一号羽毛球场",
    "sport_type": "羽毛球",
    "status": "open"
    },
    {
    "id": 2,
    "name": "二号篮球场",
    "sport_type": "篮球",
    "status": "open"
    },
    {
    "id": 3,
    "name": "三号乒乓球场",
    "sport_type": "乒乓球",
    "status": "maintenance"
    }
]

# bookings = []

@app.post("/bookings")
def create_booking(booking_data: BookingCreate, db: Session = Depends(get_db)):
    venue = next(
        (v for v in venues if v["id"] == booking_data.venue_id), 
        None
    )

    if venue is None:
        raise HTTPException(
            status_code = 404,
            detail = "场馆不存在"
        )

    if venue['status'] != 'open':
        raise HTTPException(
            status_code = 400,
            detail = '场馆当前不可预约'
        )

    existing_bookings = db.query(Booking).filter(
        Booking.venue_id == booking_data.venue_id,
        Booking.booking_date == booking_data.booking_date
    ).all()

    for existing_booking in existing_bookings:
        if (
            # existing_booking['venue_id'] == booking_data.venue_id
            # and existing_booking['booking_date'] == booking_data.booking_date
            existing_booking.start_time < booking_data.end_time
            and existing_booking.end_time > booking_data.start_time
        ):
            raise HTTPException(
                status_code = 409,
                detail = '该时间段已被预约'
            )

    
    # booking = booking_data.model_dump()
    # booking["id"] = len(bookings) + 1

    # bookings.append(booking)

    booking = Booking(
        user_id = booking_data.user_id,
        venue_id = booking_data.venue_id,
        booking_date = booking_data.booking_date,
        start_time = booking_data.start_time,
        end_time = booking_data.end_time
    )

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {
        "code": 200,
        "message": "预约创建成功",
        "data": {
            "id": booking.id,
            "user_id": booking.user_id,
            "venue_id": booking.venue_id,
            "booking_date": booking.booking_date,
            "start_time": booking.start_time,
            "end_time": booking.end_time
        }
    }

# 获取预定列表
@app.get("/bookings")
def get_booking(db: Session = Depends(get_db)):
    bookings = db.query(Booking).order_by(Booking.id).all()
    return {
        "code": 200,
        'message': '获取预约列表成功',
        "data": [
            {
            "id": booking.id,
            "user_id": booking.user_id,
            "venue_id": booking.venue_id,
            "booking_date": booking.booking_date,
            "start_time": booking.start_time,
            "end_time": booking.end_time
            }
            for booking in bookings
        ]
    }

# 获取场馆列表
@app.get("/venues")
def get_venues():
    return {
        "code": 200,
        "message": "获取场馆列表成功",
        "data": venues
    }

# 根据运动类型筛选场馆
@app.get("/venues/search")
def search_venues(sport_type: str):
    result = []

    for venue in venues:
        if venue["sport_type"] == sport_type:
            result.append(venue)

    return {
        "code": 200,
        "message": "场馆筛选成功",
        "data": result
    }

@app.get("/venues/{venue_id}")
def get_venue(venue_id: int):
    for venue in venues:
        if venue["id"] == venue_id:
            return {
                "code": 200,
                "message": "获取场馆详情成功",
                "data": venue
            }
    raise HTTPException(
        status_code=404,
        detail="场馆不存在"
    )

@app.delete('/bookings/{booking_id}')
def cancel_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()

    if booking is None:
        raise HTTPException(
            status_code = 404,
            detail = '预约记录不存在'
        )

    db.delete(booking)
    db.commit()

    return {
        'code': 200,
        'message': '预约取消成功',
        'data': {'booking_id': booking_id}
    }