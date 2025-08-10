from sqlalchemy import create_engine, Column, Integer, String, Float, Text, Table, MetaData
from sqlalchemy.orm import sessionmaker
import json
from config import DB_FILE

engine = create_engine(f"sqlite:///{DB_FILE}", echo=False)
metadata = MetaData()

alerts_table = Table('alerts', metadata,
    Column('id', Integer, primary_key=True),
    Column('alert_id', String),
    Column('type', String),
    Column('magnitude', Float),
    Column('text', Text),
    Column('severity', String),
    Column('timestamp', String),
    Column('lat', Float),
    Column('lon', Float),
    Column('city', String)
)

metadata.create_all(engine)
Session = sessionmaker(bind=engine)
