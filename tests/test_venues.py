import pytest
import main

def test_get_venues(client):
    # 发送 GET 请求
    response = client.get("/venues")

    # 检查 HTTP 状态码
    assert response.status_code == 200

    # 获取 JSON 响应
    data = response.json()

    # 检查业务状态码
    assert data["code"] == 200
    assert data['message'] == '获取场馆列表成功'

    # 检查场馆数量
    assert len(data["data"]) == 3

    # 检查第一个场馆
    assert data["data"][0]["name"]== "一号羽毛球场"
    assert data['data'][0]['sport_type'] == '羽毛球'
    assert data['data'][0]['status'] == 'open'

    # 检查第二个场馆
    assert data["data"][1]["name"]== "二号篮球场"
    assert data['data'][1]['sport_type'] == '篮球'
    assert data['data'][1]['status'] == 'open'

    # 检查第三个场馆

    assert data["data"][2]["name"]== "三号乒乓球场"
    assert data['data'][2]['sport_type'] == '乒乓球'
    assert data['data'][2]['status'] == 'maintenance'

    assert isinstance(data,dict)
    assert isinstance(data['data'],list)
    assert isinstance(data['data'][0],dict)

@pytest.mark.parametrize(
    "index, expected_name",
    [
        (0,'一号羽毛球场'),
        (1,'二号篮球场'),
        (2,'三号乒乓球场')
    ]
)
def test_venue_name(client, index, expected_name):
    response = client.get('/venues')
    data = response.json()

    assert response.status_code == 200
    assert data['data'][index]['name'] == expected_name

def test_get_venue_by_id(client):
    response = client.get("/venues/1")

    assert response.status_code == 200

    data = response.json()

    assert data["data"]["id"] == 1
    assert data["data"]["name"] == "一号羽毛球场"

def test_get_nonexistent_venue(client):
    response = client.get("/venues/999")

    assert response.status_code == 404

    data = response.json()

    assert data['detail'] == "场馆不存在"



def test_get_venue_invalid_id(client):
    response = client.get("/venues/abc")

    assert response.status_code == 422

def test_create_booking_success(client):
    payload = {
        "user_id": 1001,
        "venue_id": 1,
        "booking_date": "2026-11-25",
        "start_time": "14:00",
        "end_time": "15:00"
    }

    response = client.post("/bookings", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "预约创建成功"
    assert data["data"]["user_id"] == 1001
    assert data["data"]["venue_id"] == 1
    assert data["data"]["booking_date"] == "2026-11-25"

@pytest.mark.parametrize(
    "payload",[
        {
            "user_id": "hello",
            "venue_id": 1,
            "booking_date": "2026-11-25",
            "start_time": "14:00",
            "end_time": "15:00"
        },
        {
            "user_id": 1001,
            "venue_id": -1,
            "booking_date": "2026-11-25",
            "start_time": "14:00",
            "end_time": "15:00"
        },
        {
            "user_id": 1001,
            "venue_id": 1,
            "booking_date": "not-a-date",
            "start_time": "14:00",
            "end_time": "15:00"
        }
    ]
)
def test_create_booking_invalid_date(client, payload):
    response = client.post("/bookings", json=payload)

    assert response.status_code == 422

def test_create_booking_missing_field(client):
    payload = {
        "venue_id": 1,
        "booking_date": "2026-11-25",
        "start_time": "14:00",
        "end_time": "15:00"
    }

    response = client.post("/bookings", json=payload)

    assert response.status_code == 422

@pytest.mark.parametrize(
    "start_time, end_time",
    [
        ("15:00", "14:00"),
        ("14:00", "14:00")
    ]
)
def test_create_booking_invalid_time(client, start_time, end_time):
    payload = {
        "user_id": 1001,
        "venue_id": 1,
        "booking_date": "2026-11-25",
        "start_time": start_time,
        "end_time": end_time
    }

    response = client.post("/bookings", json=payload)

    assert response.status_code == 422

def test_create_booking_venue_not_found(client):
    payload = {
        "user_id": 1001,
        "venue_id": 999,
        "booking_date": "2026-11-25",
        "start_time": "14:00",
        "end_time": "15:00"
    }

    response = client.post("/bookings", json=payload)

    assert response.status_code == 404

    data = response.json()

    assert data['detail'] == "场馆不存在"

def test_create_booking_venue_maintenance(client):
    booking_count_before = len(client.get('/bookings').json()['data'])

    payload = {
        "user_id": 1001,
        "venue_id": 3,
        "booking_date": "2026-11-25",
        "start_time": "14:00",
        "end_time": "15:00"
    }

    response = client.post("/bookings", json=payload)

    assert response.status_code == 400

    data = response.json()

    assert data['detail'] == "场馆当前不可预约"

    booking_count_after = len(client.get('/bookings').json()['data'])

    assert booking_count_after == booking_count_before

def test_booking_time_conflict(client):
    first_booking = {
        "user_id": 1001,
        "venue_id": 1,
        "booking_date": "2026-11-26",
        'start_time': '14:00',
        'end_time': '15:00'
    }

    response1 = client.post('/bookings', json=first_booking)

    assert response1.status_code == 200

    second_booking = {
        "user_id": 1002,
        "venue_id": 1,
        "booking_date": "2026-11-26",
        'start_time': '14:30',
        'end_time': '15:30'
    }

    response2 = client.post('/bookings', json=second_booking)

    assert response2.status_code == 409
    assert response2.json()['detail'] == "该时间段已被预约"

    bookings = client.get('/bookings').json()['data']

    assert len(bookings) == 1

def test_booking_adjacent_time_allowed(client):
    first_booking = {
        "user_id": 1001,
        "venue_id": 1,
        "booking_date": "2026-11-26",
        "start_time": "14:00",
        "end_time": "15:00"
    }

    client.post("/bookings", json=first_booking)

    second_booking = {
        "user_id": 1002,
        "venue_id": 1,
        "booking_date": "2026-11-26",
        "start_time": "15:00",
        "end_time": "16:00"
    }

    response = client.post("/bookings", json=second_booking)

    assert response.status_code == 200

    bookings = client.get("/bookings").json()["data"]

    assert len(bookings) == 2

@pytest.mark.parametrize(
    'venue_id, booking_date',
    [
        (2,'2026-11-26'),
        (1,'2026-11-27')
    ]
)
def test_booking_no_conflict_different_venue_or_date(client, venue_id, booking_date):
    first_booking = {
        "user_id": 1001,
        "venue_id": 1,
        "booking_date": "2026-11-26",
        "start_time": "14:00",
        "end_time": "15:00"
    }

    client.post('/bookings', json=first_booking)

    second_booking = {
        "user_id": 1001,
        "venue_id": venue_id,
        "booking_date": booking_date,
        "start_time": "14:00",
        "end_time": "15:00"
    }

    response = client.post('/bookings', json=second_booking)

    assert response.status_code == 200

def test_cancel_booking_success(client):
    booking_data= {
        'user_id': 1001,
        'venue_id': 1,
        'booking_date': '2026-11-27',
        'start_time': '14:00',
        'end_time': '15:00'
    }

    create_response = client.post('/bookings', json=booking_data)

    assert create_response.status_code == 200

    booking_id = create_response.json()['data']['id']

    cancel_response = client.delete(f'/bookings/{booking_id}')

    assert cancel_response.status_code == 200
    assert cancel_response.json()['message'] == '预约取消成功'

def test_cancel_booking_not_found(client):
    response = client.delete('/bookings/999')

    assert response.status_code == 404
    assert response.json()['detail'] == '预约记录不存在'

def test_cancel_booking_removed_from_list(client):
    booking_data = {
        "user_id": 1001,
        "venue_id": 1,
        "booking_date": "2026-11-27",
        "start_time": "14:00",
        "end_time": "15:00"
    }

    create_response = client.post('/bookings', json=booking_data)

    booking_id = create_response.json()['data']['id']

    cancel_response = client.delete(f'/bookings/{booking_id}')

    assert cancel_response.status_code == 200
    
    get_response = client.get('/bookings')

    assert get_response.status_code == 200

    bookings = get_response.json()['data']

    booking_ids = [booking['id'] for booking in bookings]

    assert booking_id not in booking_ids