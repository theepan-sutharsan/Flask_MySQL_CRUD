from flask import Blueprint
from app.controllers import course_controller

course_bp = Blueprint('course_route', __name__)

@course_bp.route('/api/courses', methods=['POST'])
def create_course():
    return course_controller.create_course()

@course_bp.route('/api/courses', methods=['GET'])
def get_courses():
    return course_controller.get_courses()

@course_bp.route('/api/courses/<int:id>', methods=['GET'])
def get_course(id):
    return course_controller.get_course(id)

@course_bp.route('/api/courses/<int:id>', methods=['PUT'])
def update_course(id):
    return course_controller.update_course(id)

@course_bp.route('/api/courses/<int:id>', methods=['DELETE'])
def delete_course(id):
    return course_controller.delete_course(id)
