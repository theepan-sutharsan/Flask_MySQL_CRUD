from sqlalchemy import text
from app import create_app, db

app = create_app()

if __name__ == '__main__':
    # Check Database Connection
    try:
        with app.app_context():
            db.session.execute(text('SELECT 1'))
            print("Database connection successful!")
            try:
                db.create_all()
                print("Tables created successfully!")
            except Exception as e:
                print(f"Error creating tables: {e}")
    except Exception as e:
        print(f"Error connecting to database: {e}")

    # Run application
    app.run(debug=app.config.get('DEBUG', True))
