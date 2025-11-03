import os
from app import create_app, db
from app.models import User

app = create_app()

@app.cli.command('create_admin')
def create_admin():
    """Create an admin user."""
    admin = User(username='admin', email='admin@example.com', role='admin')
    admin.set_password('adminpassword')
    db.session.add(admin)
    db.session.commit()
    print("Admin user created successfully!")

if __name__ == "__main__":
    app.run()
