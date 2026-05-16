from app import create_app
from app.models import init_db
from app.db import get_db

app = create_app()

# Initialize database (first run)
with app.app_context():
    init_db()

if __name__ == "__main__":
    app.run(debug=True)