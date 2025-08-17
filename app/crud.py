from sqlalchemy.orm import Session
from app.models import Comment
import requests

def get_user_info(user_id):
    try:
        resp = requests.get(f"http://user-management:8000/users/{user_id}")
        resp.raise_for_status()
        return resp.json()
    except Exception:
        return None

def add_comment(db: Session, video_id: int, user_id: int, content: str):
    user = get_user_info(user_id)
    if not user:
        return None
    comment = Comment(video_id=video_id, user_id=user_id, username=user.get("username"), content=content)
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment

def list_video_comments(db: Session, video_id: int):
    return db.query(Comment).filter(Comment.video_id == video_id).all()

def get_comment(db: Session, comment_id: int):
    return db.query(Comment).filter(Comment.comment_id == comment_id).first()

def edit_comment(db: Session, comment_id: int, content: str):
    comment = get_comment(db, comment_id)
    if comment:
        comment.content = content
        db.commit()
        db.refresh(comment)
    return comment

def delete_comment(db: Session, comment_id: int):
    comment = get_comment(db, comment_id)
    if comment:
        db.delete(comment)
        db.commit()
    return comment

def delete_comments_by_video(db: Session, video_id: int):
    db.query(Comment).filter(Comment.video_id == video_id).delete()
    db.commit()
    return True