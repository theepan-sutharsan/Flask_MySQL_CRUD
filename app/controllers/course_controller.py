from flask import request, jsonify
from app import db
from app.Models.course_model import Course

# Create new course
def create_course():
    try:
        data = request.get_json()
        # Validate required fields:
        # Check if data is provided
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        # Validate course_title
        if not data.get('course_title'):
            return jsonify({'error': 'Course title is required'}), 400
        # Validate course_fee
        if not data.get('course_fee'):
            return jsonify({'error': 'Course fee is required'}), 400
        if data.get('course_fee') <= 0:
            return jsonify({'error': 'Course fee must be a positive number'}), 400
        # Validate duration_months
        if not data.get('duration_months'):
            return jsonify({'error': 'Duration in months is required'}), 400
        if data.get('duration_months') <= 0:
            return jsonify({'error': 'Duration in months must be a positive integer'}), 400
        
        # Check duplicate course title
        existing_course = Course.query.filter_by(course_title=data['course_title']).first()
        if existing_course:
            return jsonify({'error': 'Course title already exists'}), 400

        new_course = Course(
            course_title=data['course_title'],
            course_fee=data['course_fee'],
            description=data.get('description', ''),
            duration_months=data['duration_months']
        )
        db.session.add(new_course)
        db.session.commit()
        return jsonify({'message': 'Course created successfully!'}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Get all courses
def get_courses():
    try:
        courses = Course.query.all()
        if not courses:
            return jsonify({'message': 'No courses found'}), 404
        course_list = []
        for course in courses:
            course_list.append({
                'id': course.id,
                'course_title': course.course_title,
                'course_fee': course.course_fee,
                'description': course.description,
                'duration_months': course.duration_months
            })
        return jsonify(course_list), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    
# Get course by ID
def get_course(id):
    try:
        course = Course.query.get(id)
        if not course:
            return jsonify({'error': 'Course not found'}), 404
        return jsonify({
            'id': course.id,
            'course_title': course.course_title,
            'course_fee': course.course_fee,
            'description': course.description,
            'duration_months': course.duration_months
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Update course by ID
def update_course(id):
    try:
        course = Course.query.get(id)
        if not course:
            return jsonify({'error': 'Course not found'}), 404
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        if data.get('course_fee') is not None and data.get('course_fee') <= 0:
            return jsonify({'error': 'Course fee must be a positive number'}), 400
        # Check duplicate course title
        if data.get('course_title'):
            existing_course = Course.query.filter_by(course_title=data['course_title']).first()
            if existing_course and existing_course.id != id:
                return jsonify({'error': 'Course title already exists'}), 400

        course.course_title = data.get('course_title', course.course_title)
        course.course_fee = data.get('course_fee', course.course_fee)
        course.description = data.get('description', course.description)
        course.duration_months = data.get('duration_months', course.duration_months)
        db.session.commit()
        return jsonify({'message': 'Course updated successfully!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Delete course by ID
def delete_course(id):
    try:
        course = Course.query.get(id)
        if not course:
            return jsonify({'error': 'Course not found'}), 404
  
        db.session.delete(course)
        db.session.commit()
        return jsonify({'message': f'Course ID {id} deleted successfully!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
