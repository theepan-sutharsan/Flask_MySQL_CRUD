from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

app=Flask(__name__)

#MySQL Connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root123@localhost/school'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

#Student Model
class Student(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  full_name = db.Column(db.String(100), nullable=False)
  email = db.Column(db.String(120), unique=True, nullable=False)
  age = db.Column(db.Integer, nullable=False)
  cgpa = db.Column(db.Float, nullable=False ,default=0.0)
  is_active = db.Column(db.Boolean, default=True)
  join_date = db.Column(db.Date, nullable=False)
  created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
  

@app.route('/')
def home():
    return 'Hello World!'

if __name__ == '__main__':

#Check Database Connection
    try:
        with app.app_context():
            db.session.execute(text('SELECT 1'))
            print("Database connection successful!")
            

    except Exception as e:
        print(f"Error connecting to database: {e}")

    app.run(debug=True)