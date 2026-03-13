# 🧪 CodeCraftHub API - Testing Suite

This guide provides a series of **curl** commands to verify that your API is working correctly. You can copy and paste these commands into your terminal (Bash, Zsh, or command prompts that support curl).

> [!TIP]
> Make sure your Flask app is running (`python app.py`) before executing these tests!

---

## ✅ Success Scenarios

### 1. Add a New Course (POST)
This command adds a new course to your list.
```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Learn Python REST APIs",
    "description": "A beginner course on Flask and JSON.",
    "target_date": "2026-06-15",
    "status": "Not Started"
  }'
```
**Expected Response (201 Created):**
```json
{
  "id": 1,
  "name": "Learn Python REST APIs",
  "description": "A beginner course on Flask and JSON.",
  "target_date": "2026-06-15",
  "status": "Not Started",
  "created_at": "2026-03-13T18:15:00.000000"
}
```

### 2. Get All Courses (GET)
Retrieve the full list of courses currently stored.
```bash
curl -X GET http://127.0.0.1:5000/api/courses
```
**Expected Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Learn Python REST APIs",
    "description": "...",
    "target_date": "2026-06-15",
    "status": "Not Started",
    "created_at": "..."
  }
]
```

### 3. Update Course Status (PUT)
Change the status of the course with ID 1 to "In Progress".
```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "In Progress"
  }'
```
**Expected Response (200 OK):**
```json
{
  "id": 1,
  "name": "Learn Python REST APIs",
  "status": "In Progress",
  ...
}
```

### 4. Delete a Course (DELETE)
Remove the course with ID 1.
```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```
**Expected Response (200 OK):**
```json
{
  "message": "Course deleted successfully",
  "deleted_record": { "id": 1, "name": "..." }
}
```

---

## ❌ Error Scenarios (Validation)

### 5. Missing Required Fields
Testing what happens if you forget to send a description.
```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Fail Test",
    "target_date": "2026-01-01",
    "status": "Not Started"
  }'
```
**Expected Response (400 Bad Request):**
```json
{
  "error": "Missing required fields: description"
}
```

### 6. Invalid Status Value
Testing what happens if you provide a status that isn't allowed.
```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Invalid Status",
    "description": "Trying to set a weird status.",
    "target_date": "2026-01-01",
    "status": "Watching Netflix"
  }'
```
**Expected Response (400 Bad Request):**
```json
{
  "error": "Invalid status. Must be one of: Not Started, In Progress, Completed"
}
```

### 7. Course Not Found
Trying to get a course that doesn't exist.
```bash
curl -X GET http://127.0.0.1:5000/api/courses/999
```
**Expected Response (404 Not Found):**
```json
{
  "error": "Course not found"
}
```
