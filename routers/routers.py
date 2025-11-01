from fastapi import HTTPException, APIRouter
from models.model import Boxes, Pers
from routers.json_func import save_data, load_data, UM_PERS
import random

router = APIRouter()

@router.get("/perses/play", summary="Рандомайзер для игры", tags=["Играть!"])
def lets_play():
    all_perses = load_data()
    perses = [p for p in all_perses if p["block"] == False]
    pers_1 = perses[random.randint(1, len(perses)) - 1]
    perses.remove(pers_1)
    pers_2 = perses[random.randint(1, len(perses)) - 1]
    return pers_1, pers_2

@router.get("/perses", summary="Увидеть всех персонажей", tags=["Глянуть"])
def get_perses():
    return load_data()

@router.post("/perses", summary="Добавить персонажа", tags=["Добавка"])
def add_pers(p_name: str, block: bool, box: Boxes):
    perses = load_data()
    new_id = max((p["id"] for p in perses), default=0) + 1
    
    if any(p["p_name"].lower() == p_name.lower() for p in perses):
        raise HTTPException(status_code=400, detail="Персонаж с таким именем уже существует")

    new_pers = Pers(id=new_id, p_name=p_name, block=block, box=box)
    perses.append(new_pers.model_dump())
    save_data(perses)
    return {"message": "Персонаж добавлен", "id": new_id}

@router.get("/perses/by_name/{p_name}", summary="Найти перса по имени", tags=["Глянуть"])
def get_pers(p_name: str):
    perses = load_data()
    pers = ""
    for p in perses:
        if p_name.lower() in p["p_name"].lower():
            pers = p
    if not pers:
        raise HTTPException(status_code=400, detail="Персонаж не найден")
    return pers

@router.get("/perses/box/{box}", summary="Посмотреть всех в коробке", tags=["Глянуть"])
def get_box(box: Boxes):
    perses = load_data()
    pers = []
    for p in perses:
        if box.value == p["box"]:
            pers.append(p)
    if not pers:
        raise HTTPException(status_code=400, detail="!!!!")
    return pers

@router.put("/perses/block", summary="Заблокировать перса", tags=["Действия"])
def block_pers(p_name: str):
    perses = load_data()
    pers = ""
    for p in perses:
        if p_name.lower() in p["p_name"].lower():
            pers = p
    if not pers:
        raise HTTPException(status_code=400, detail="Персонаж не найден")
    elif pers["block"]:
        raise HTTPException(status_code=400, detail="Персонаж уже в блоке")
    else:
        pers["block"] = True
        save_data(perses)
    return {"message": "Персонаж заблокирован", "id": pers["id"]}

@router.put("/perses/unblock", summary="Разблокировать перса", tags=["Действия"])
def unblock_pers(p_name: str):
    perses = load_data()
    pers = ""
    for p in perses:
        if p_name.lower() in p["p_name"].lower():
            pers = p
    if not pers:
        raise HTTPException(status_code=400, detail="Персонаж не найден")
    elif not pers["block"]:
        raise HTTPException(status_code=400, detail="Персонаж и так не в блоке")
    else:
        pers["block"] = False
        save_data(perses)
    return {"message": "Персонаж разблокирован", "id": pers["id"]}

@router.delete("/perses/delete", summary="Удалить персонажа", tags=["Прощай"])
def delete_pers(p_name:str):
    perses = load_data()
    pers = ""
    for p in perses:
        if p_name.lower() in p["p_name"].lower():
            pers = p
    if not pers:
        raise HTTPException(status_code=400, detail="Персонаж не найден")
    else:
        perses.remove(pers)
    save_data(perses)
    return {"message": "Персонаж удален"}