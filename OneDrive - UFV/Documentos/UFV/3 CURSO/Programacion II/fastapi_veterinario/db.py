from abc import ABC, abstractmethod
from typing import List, Optional
from models import Veterinario

class AbstractDatabase(ABC):
    @abstractmethod
    async def create_veterinario(self, veterinario: Veterinario) -> Veterinario:
        pass

    @abstractmethod
    async def update_veterinario(self, veterinario: Veterinario) -> Veterinario:
        pass

    @abstractmethod
    async def get_veterinarios(self) -> List[Veterinario]:
        pass

    @abstractmethod
    async def get_veterinario_by_id(self, v_id: int) -> Optional[Veterinario]:
        pass