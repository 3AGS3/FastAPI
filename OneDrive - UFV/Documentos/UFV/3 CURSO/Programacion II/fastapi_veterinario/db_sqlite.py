import aiosqlite
from typing import List, Optional
from models import Veterinario
from db_abstract import AbstractDatabase

class SqliteDatabase(AbstractDatabase):
    def __init__(self, db_url="vet.db"):
        self.db_url = db_url

    async def create_veterinario(self, veterinario: Veterinario) -> Veterinario:
        async with aiosqlite.connect(self.db_url) as db:
            await db.execute(
                "INSERT INTO veterinarios (id, nombre, email, especialidad) VALUES (?, ?, ?, ?)",
                (veterinario.id, veterinario.nombre, veterinario.email, veterinario.especialidad)
            )
            await db.commit()
        return veterinario

    async def update_veterinario(self, veterinario: Veterinario) -> Veterinario:
        async with aiosqlite.connect(self.db_url) as db:
            await db.execute(
                "UPDATE veterinarios SET nombre=?, email=?, especialidad=? WHERE id=?",
                (veterinario.nombre, veterinario.email, veterinario.especialidad, veterinario.id)
            )
            await db.commit()
        return veterinario

    async def get_veterinarios(self) -> List[Veterinario]:
        async with aiosqlite.connect(self.db_url) as db:
            cursor = await db.execute("SELECT id, nombre, email, especialidad FROM veterinarios")
            rows = await cursor.fetchall()
            return [Veterinario(id=row[0], nombre=row[1], email=row[2], especialidad=row[3]) for row in rows]

    async def get_veterinario_by_id(self, v_id: int) -> Optional[Veterinario]:
        async with aiosqlite.connect(self.db_url) as db:
            cursor = await db.execute("SELECT id, nombre, email, especialidad FROM veterinarios WHERE id=?", (v_id,))
            row = await cursor.fetchone()
            if row:
                return Veterinario(id=row[0], nombre=row[1], email=row[2], especialidad=row[3])
            return None