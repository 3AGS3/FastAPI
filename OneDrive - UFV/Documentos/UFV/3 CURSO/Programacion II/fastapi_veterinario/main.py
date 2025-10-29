from fastapi import FastAPI, HTTPException
from models import Veterinario
from db_sqlite import SqliteDatabase

app = FastAPI()
db = SqliteDatabase()

@app.post("/veterinarios/create")
async def create_veterinario(veterinario: Veterinario):
    return await db.create_veterinario(veterinario)

@app.post("/veterinarios/update")
async def update_veterinario(veterinario: Veterinario):
    return await db.update_veterinario(veterinario)

@app.get("/veterinarios/all")
async def get_all():
    return await db.get_veterinarios()

@app.get("/veterinarios/v_id={v_id}")
async def get_by_id(v_id: int):
    vet = await db.get_veterinario_by_id(v_id)
    if not vet:
        raise HTTPException(status_code=404, detail="No encontrado")
    return vet
