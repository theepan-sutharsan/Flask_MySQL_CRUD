from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

app=Flask(__name__)

#MySQL Connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root123@localhost/school'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


@app.route('/')
def home():
    return 'Hello World!'

if __name__ == '__main__':

#Check Database Connection
    try:
        with app.app_context():
            db.session.execute(text('SELECT 1'))
            print("Database connection successful!")
            db.create_all()

    except Exception as e:
        print(f"Error connecting to database: {e}")

    app.run(debug=True)