from flask import request, jsonify
from app import db
from app.Models.student_model import Student

# Create new student
def create_student():
    try:
        data = request.get_json()
        # Validate required fields:
        # Check if data is provided
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        # Validate full_name
        if not data.get('full_name'):
            return jsonify({'error': 'Full name is required'}), 400
        # Validate email
        if not data.get('email'):
            return jsonify({'error': 'Email is required'}), 400
        # Validate age
        if not data.get('age'):
            return jsonify({'error': 'Age is required'}), 400
        if data.get('age') <= 0:
            return jsonify({'error': 'Age must be a positive integer'}), 400
        # Validate joined_date
        if not data.get('joined_date'):
            return jsonify({'error': 'Joined date is required'}), 400
        # Validate cgpa
        if not data.get('cgpa'):
            return jsonify({'error': 'CGPA is required'}), 400
        # Check duplicate email
        existing_email = Student.query.filter_by(email=data['email']).first()
        if existing_email:  
            return jsonify({'error': 'Email already exists'}), 400
      
        new_student = Student(
            full_name=data['full_name'],
            email=data['email'],
            age=data['age'],
            cgpa=data.get('cgpa', 0.0),
            is_active=data.get('is_active', True),
            joined_date=data['joined_date']
        )
        db.session.add(new_student)
        db.session.commit()
        return jsonify({'message': 'Student created successfully!'}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Get all students
def get_students():
    try:
        students = Student.query.all()
        if not students:
            return jsonify({'message': 'No students found'}), 404
        student_list = []
        for student in students:
            student_list.append({
                'id': student.id,
                'full_name': student.full_name,
                'email': student.email,
                'age': student.age,
                'cgpa': student.cgpa,
                'is_active': student.is_active,
                'joined_date': student.joined_date.strftime('%Y-%m-%d') if hasattr(student.joined_date, 'strftime') else str(student.joined_date),
                'created_at': student.created_at.strftime('%Y-%m-%d') if hasattr(student.created_at, 'strftime') else str(student.created_at)
            })
        return jsonify(student_list), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    
# Get student by ID
def get_student(id):
    try:
        student = Student.query.get(id)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        return jsonify({
            'id': student.id,
            'full_name': student.full_name,
            'email': student.email,
            'age': student.age,
            'cgpa': student.cgpa,
            'is_active': student.is_active,
            'joined_date': student.joined_date.strftime('%Y-%m-%d') if hasattr(student.joined_date, 'strftime') else str(student.joined_date),
            'created_at': student.created_at.strftime('%Y-%m-%d') if hasattr(student.created_at, 'strftime') else str(student.created_at)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Update student by ID
def update_student(id):
    try:
        student = Student.query.get(id)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        if data.get('age') is not None and data.get('age') <= 0:
            return jsonify({'error': 'Age must be a positive integer'}), 400
        # Check duplicate email
        if data.get('email'):
            existing_email = Student.query.filter_by(email=data['email']).first()
            if existing_email and existing_email.id != id:
                return jsonify({'error': 'Email already exists'}), 400

        student.full_name = data.get('full_name', student.full_name)
        student.email = data.get('email', student.email)
        student.age = data.get('age', student.age)
        student.cgpa = data.get('cgpa', student.cgpa)
        student.is_active = data.get('is_active', student.is_active)
        student.joined_date = data.get('joined_date', student.joined_date)
        db.session.commit()
        return jsonify({'message': 'Student updated successfully!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Delete student by ID
def delete_student(id):
    try:
        student = Student.query.get(id)
        if not student:
            return jsonify({'error': 'Student not found'}), 404
  
        db.session.delete(student)
        db.session.commit()
        return jsonify({'message': f'Student ID {id} deleted successfully!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
