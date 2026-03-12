# Dict database
from typing import Dict

from app.schemas.tasks import Task


class IdCounter():
    def __init__(self, start: int = 1):
        self._id: int = start

    def get_next(self) -> int:
        # Returns IdCouner.__id and increase it
        temp = self._id
        self._id += 1
        return temp

    def clear(self) -> None:
        # Reset counter
        self._id = 1
        return None


tasks: Dict[int, Task] = {}
counter = IdCounter()