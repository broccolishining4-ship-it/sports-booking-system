from database import engine, Base
from models import Booking

Base.metadata.create_all(bind=engine)

print('数据库表创建成功！')