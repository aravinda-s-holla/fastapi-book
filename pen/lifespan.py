from sqlalchemy import text

from pen.database import Base, engine

async def startup():
    # Base.metadata.create_all(bind=engine)
    with engine.begin() as conn:
        conn.execute(
            text("""
            CREATE TABLE IF NOT EXISTS pen_items (
                id INTEGER,
                name VARCHAR(255) NOT NULL,
                brand VARCHAR,
                price DOUBLE,
                is_active BOOLEAN DEFAULT FALSE
            )
            """)
        )
