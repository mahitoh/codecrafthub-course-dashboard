from flask import Flask, jsonify, request, send_file
import json
import os
from datetime import datetime

# ==========================================
# CodeCraftHub - Personalized Learning API
# ==========================================
# This Flask application provides a REST API for developers to track courses.
# It uses a local JSON file for data persistence, making it easy for beginners
# to learn about HTTP methods, CRUD operations, and data management.

app = Flask(__name__)

# Route to serve the frontend
@app.route('/')
def index():
    return send_file('index.html')

# Configuration: Data is stored in 'courses.json' in the current directory
DATA_FILE = 'courses.json'

# --- 🛠️ Helper Functions ---

def load_courses():
    """
    Reads the courses from the JSON file.
    If the file doesn't exist, it creates it with an empty list.
    """
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump([], f)
        return []
    
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (json.JSONDecodeError, IOError):
        # Return an empty list if there's an error reading or decoding the file
        return []

def save_courses(courses):
    """
    Writes the course list back to the JSON file with pretty formatting.
    """
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(courses, f, indent=4)
        return True
    except Exception:
        return False

def get_next_id(courses):
    """
    Generates an auto-incrementing ID starting from 1.
    """
    if not courses:
        return 1
    # Find the highest existing ID and add 1
    return max((c.get('id', 0) for c in courses), default=0) + 1

# --- 📡 API Endpoints (CRUD) ---

# 1. GET /api/courses - Get all courses
@app.route('/api/courses', methods=['GET'])
def get_all_courses():
    courses = load_courses()
    return jsonify({
        'success': True,
        'count': len(courses),
        'courses': courses
    }), 200

# 2. GET /api/courses/<id> - Get a specific course
@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    courses = load_courses()
    # Use a generator to find the course with the matching ID
    course = next((c for c in courses if c['id'] == course_id), None)
    
    if course:
        return jsonify({
            'success': True, 
            'course': course
        }), 200
        
    return jsonify({
        'success': False, 
        'error': 'Course not found'
    }), 404

# 3. POST /api/courses - Add a new course
@app.route('/api/courses', methods=['POST'])
def add_course():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'success': False, 'error': 'Invalid JSON body'}), 400

    # 1. Check for missing required fields
    required_fields = ['name', 'description', 'target_date', 'status']
    for field in required_fields:
        if field not in data:
            return jsonify({
                'success': False,
                'error': f'Missing required field: {field}'
            }), 400

    # 2. Validate status
    valid_statuses = ["Not Started", "In Progress", "Completed"]
    if data['status'] not in valid_statuses:
        return jsonify({
            'success': False,
            'error': f'Invalid status. Must be one of: {", ".join(valid_statuses)}'
        }), 400

    # 3. Validate target_date format
    try:
        datetime.strptime(data['target_date'], '%Y-%m-%d')
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'target_date must use format YYYY-MM-DD'
        }), 400

    courses = load_courses()
    
    # 4. Form the new course object
    new_course = {
        'id': get_next_id(courses),
        'name': data['name'],
        'description': data['description'],
        'target_date': data['target_date'],
        'status': data['status'],
        'created_at': datetime.now().isoformat()
    }
    
    courses.append(new_course)
    
    if save_courses(courses):
        return jsonify({
            'success': True,
            'message': 'Course added successfully',
            'course': new_course
        }), 201
    else:
        return jsonify({
            'success': False,
            'error': 'Failed to save course to data file'
        }), 500

# 4. PUT /api/courses/<id> - Update a course
@app.route('/api/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'success': False, 'error': 'Invalid JSON body'}), 400

    courses = load_courses()
    
    # Find the index of the course we want to update
    course_idx = next((i for i, c in enumerate(courses) if c['id'] == course_id), None)
    
    if course_idx is None:
        return jsonify({
            'success': False, 
            'error': 'Course not found'
        }), 404
    
    # Validation for fields if they are being updated
    if 'status' in data and data['status'] not in ["Not Started", "In Progress", "Completed"]:
        return jsonify({'success': False, 'error': 'Invalid status'}), 400
    
    if 'target_date' in data:
        try:
            datetime.strptime(data['target_date'], '%Y-%m-%d')
        except ValueError:
            return jsonify({'success': False, 'error': 'Invalid date format (use YYYY-MM-DD)'}), 400
            
    # Update fields selectively
    course = courses[course_idx]
    for field in ['name', 'description', 'target_date', 'status']:
        if field in data:
            course[field] = data[field]
            
    if save_courses(courses):
        return jsonify({
            'success': True,
            'message': 'Course updated successfully',
            'course': course
        }), 200
    else:
        return jsonify({'success': False, 'error': 'Failed to save updates'}), 500

# 5. DELETE /api/courses/<id> - Delete a course
@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    courses = load_courses()
    
    course_idx = next((i for i, c in enumerate(courses) if c['id'] == course_id), None)
    
    if course_idx is None:
        return jsonify({
            'success': False, 
            'error': 'Course not found'
        }), 404
    
    deleted_course = courses.pop(course_idx)
    
    if save_courses(courses):
        return jsonify({
            'success': True,
            'message': 'Course deleted successfully',
            'deleted_course': deleted_course
        }), 200
    else:
        return jsonify({'success': False, 'error': 'Failed to delete course'}), 500

# --- 🚀 Run the Application ---

if __name__ == '__main__':
    print("Welcome to CodeCraftHub!")
    print(f"Data will be stored in: {os.path.abspath(DATA_FILE)}")
    print("API is starting at: http://127.0.0.1:5000")
    
    # Run the server
    # debug=True allows the server to restart automatically when code changes
    # host='0.0.0.0' allows connections from other devices on your network
    app.run(debug=True, host='0.0.0.0', port=5000)
