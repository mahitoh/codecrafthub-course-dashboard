# 🚀 CodeCraftHub - Personalized Learning API

Welcome to **CodeCraftHub**! This project is a lightweight, beginner-friendly REST API designed to help developers track their learning journey. Whether you're learning Python, Web Development, or Data Science, CodeCraftHub provides a simple way to manage your courses.

This project is specifically built for beginners who are learning about **HTTP methods**, **CRUD operations**, and **RESTful API design**.

---

## ✨ Features
*   **Add Courses**: Track new courses with titles, descriptions, and target completion dates.
*   **View All Courses**: Retrieve a full list of your learning progress.
*   **Update Progress**: Change course status (e.g., from "In Progress" to "Completed").
*   **Delete Courses**: Remove courses you no longer need to track.
*   **No Database Required**: Uses a local `courses.json` file for data persistence.
*   **Beginner Friendly**: Comprehensive error messages and simple code structure.

---

## 🛠️ Installation (Step-by-Step)

### 1. Prerequisite
Make sure you have **Python 3.8+** installed on your system.

### 2. Set Up a Virtual Environment (Recommended)
This keeps your project dependencies isolated from your global Python installation.
```powershell
# Create a virtual environment
python -m venv .venv

# Activate it
# On Windows:
.\.venv\Scripts\activate
# On Mac/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
Install Flask and other required tools:
```powershell
pip install -r requirements.txt
```

---

## 🏃 How to Run the Application

Start the Flask server by running the main script:
```powershell
python app.py
```
Wait for the terminal to display:
`API is active at: http://127.0.0.1:5000`

> [!NOTE]
> The server will automatically restart whenever you save changes to `app.py` because **Debug Mode** is enabled.

---

## 📡 API Endpoints Documentation

All endpoints are prefixed with `/api/courses`.

### 1. Add a New Course
*   **Method**: `POST`
*   **URL**: `/api/courses`
*   **Body (JSON)**:
    ```json
    {
      "name": "Flask for Beginners",
      "description": "Learn how to build REST APIs.",
      "target_date": "2026-12-31",
      "status": "Not Started"
    }
    ```

### 2. Get All Courses
*   **Method**: `GET`
*   **URL**: `/api/courses`

### 3. Get a Specific Course
*   **Method**: `GET`
*   **URL**: `/api/courses/<id>` (e.g., `/api/courses/1`)

### 4. Update a Course
*   **Method**: `PUT`
*   **URL**: `/api/courses/<id>`
*   **Body (JSON)** — Only include the fields you want to change:
    ```json
    {
      "status": "In Progress"
    }
    ```

### 5. Delete a Course
*   **Method**: `DELETE`
*   **URL**: `/api/courses/<id>`

---

## 🧪 Testing Instructions

### Using PowerShell (included script)
We have included a test script that automatically verifies all endpoints:
```powershell
.\test_api.ps1
```

### Using Browser/Postman
You can visit `http://127.0.0.1:5000/api/courses` in your browser to see all your saved courses in JSON format. For `POST`, `PUT`, and `DELETE` requests, we recommend using tools like **Postman** or the **VS Code Thunder Client** extension.

---

## 📂 Project Structure Explanation
```plaintext
CodeCraftHub/
├── .venv/               # Virtual environment (contains Flask)
├── app.py               # Main Flask code (The "Brain" of the API)
├── courses.json         # Storage file (Created automatically on first run)
├── requirements.txt     # List of needed Python packages
└── test_api.ps1         # Automated testing script for PowerShell
```

---

## ❓ Troubleshooting Common Issues

### ❌ "Could not find import of flask"
*   **Cause**: Your editor is looking at the wrong Python version.
*   **Solution**: In VS Code, press `Ctrl+Shift+P`, type `Python: Select Interpreter`, and select the one inside your `.venv` folder.

### ❌ "404 Not Found"
*   **Cause**: You might be visiting `http://127.0.0.1:5000/` instead of an API route.
*   **Solution**: Make sure your URL includes `/api/courses`.

### ❌ "Address already in use"
*   **Cause**: Another app (or an old instance of this app) is using port 5000.
*   **Solution**: Close your terminal and open a new one, or change `port=5000` to `port=5001` at the bottom of `app.py`.

---

## 📜 Disclaimer
This project is for educational purposes. For production applications, consider using a formal database like PostgreSQL or MongoDB.

