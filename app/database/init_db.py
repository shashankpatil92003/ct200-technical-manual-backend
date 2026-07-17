from app.database.database import Base, engine

import app.models.db_models

Base.metadata.create_all(bind=engine)

print("Database Created")