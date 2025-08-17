# Comment Service API Routes

## Add Comment
- **Method:** POST
- **Route:** `/videos/{video_id}/comments`
- **Description:** Add a new comment to a video. Fetches user info from user-management service.
- **Request Body:**
  - `user_id` (int): ID of the user adding the comment
  - `content` (string): The comment text
- **Response:**
  - `id`, `video_id`, `user_id`, `username`, `content`

## List Video Comments
- **Method:** GET
- **Route:** `/videos/{video_id}/comments`
- **Description:** List all comments for a video.
- **Response:**
  - List of comment objects

## Get Comment
- **Method:** GET
- **Route:** `/comments/{comment_id}`
- **Description:** Get details of a specific comment.
- **Response:**
  - Comment object

## Edit Comment
- **Method:** PUT
- **Route:** `/comments/{comment_id}`
- **Description:** Edit an existing comment.
- **Request Body:**
  - `content` (string): The new comment text
- **Response:**
  - Updated comment object

## Delete Comment
- **Method:** DELETE
- **Route:** `/comments/{comment_id}`
- **Description:** Delete a comment.
- **Response:**
  - `{ "id": comment_id, "deleted": True }`

## Delete specific video all Comment
- **Method:** DELETE
- **Route:** `/comments/video/{video_id}`
- **Description:** Delete all comments for a video, when video is being deleted.

---

### Notes
- All endpoints return 404 if the resource is not found.
- Adding a comment requires a valid user (checked via user-management service).
- All responses are JSON.
