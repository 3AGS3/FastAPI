from pydantic import BaseModel

class Veterinario(BaseModel):
    id: int
    nombre: str
    email: str
    especialidad: str