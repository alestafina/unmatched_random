from pydantic import BaseModel, Field
from enum import Enum

class Boxes(str, Enum):
    Red_hat_Beowulf = "Красная шапочка и Беовульф"
    Japan = "Родина солнца"
    Houdini_Genie = "Гудини и Джинн"
    Legends_2 = "Битва Легенд. Том второй"
    Fate = "Удары судьбы"

class Pers(BaseModel):
    id: int | None
    p_name: str = Field("", description="Как зовут героя?")
    block: bool = Field(False, description="Блокируем перса?")
    box: Boxes = Field(..., description="Из какой коробки перс?")
        