import aiosqlite

async def init_db():
    async with aiosqlite.connect("vet.db") as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS veterinarios (
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            email TEXT,
            especialidad TEXT
        )
        """)
        await db.commit()