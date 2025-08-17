from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Comment(Base):
    __tablename__ = "comments"
    comment_id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, index=True, nullable=False)
    user_id = Column(Integer, nullable=False)
    username = Column(String(255))
    content = Column(Text)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
