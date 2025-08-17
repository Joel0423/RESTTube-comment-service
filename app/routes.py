from fastapi import APIRouter, HTTPException, Depends, Request
from sqlalchemy.orm import Session
from app.crud import add_comment, list_video_comments, get_comment, edit_comment, delete_comment
from app.database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/videos/{video_id}/comments")
async def add_comment_route(video_id: int, request: Request, db: Session = Depends(get_db)):
    data = await request.json()
    user_id = data.get("user_id")
    content = data.get("content")
    comment = add_comment(db, video_id, user_id, content)
    if not comment:
        raise HTTPException(status_code=404, detail="User not found")
    return comment

@router.get("/videos/{video_id}/comments")
def list_video_comments_route(video_id: int, db: Session = Depends(get_db)):
    return list_video_comments(db, video_id)

@router.get("/comments/{comment_id}")
def get_comment_route(comment_id: int, db: Session = Depends(get_db)):
    comment = get_comment(db, comment_id)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    return comment

@router.put("/comments/{comment_id}")
async def edit_comment_route(comment_id: int, request: Request, db: Session = Depends(get_db)):
    data = await request.json()
    content = data.get("content")
    comment = edit_comment(db, comment_id, content)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    return comment

@router.delete("/comments/{comment_id}")
def delete_comment_route(comment_id: int, db: Session = Depends(get_db)):
    comment = delete_comment(db, comment_id)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    return {"id": comment_id, "deleted": True}

@router.delete("/comments/video/{video_id}")
def delete_comments_by_video_route(video_id: int, db: Session = Depends(get_db)):
    from app.crud import delete_comments_by_video
    delete_comments_by_video(db, video_id)
    return {"video_id": video_id, "deleted": True}
