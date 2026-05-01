from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/items", tags=["items"])

_db: dict[int, dict] = {}
_next_id = 1


class ItemCreate(BaseModel):
    name: str
    description: str = ""


class Item(BaseModel):
    id: int
    name: str
    description: str


@router.get("/", response_model=list[Item])
def list_items():
    return list(_db.values())


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in _db:
        raise HTTPException(status_code=404, detail="Item not found")
    return _db[item_id]


@router.post("/", response_model=Item, status_code=201)
def create_item(body: ItemCreate):
    global _next_id
    item = {"id": _next_id, "name": body.name, "description": body.description}
    _db[_next_id] = item
    _next_id += 1
    return item


@router.put("/{item_id}", response_model=Item)
def update_item(item_id: int, body: ItemCreate):
    if item_id not in _db:
        raise HTTPException(status_code=404, detail="Item not found")
    _db[item_id].update({"name": body.name, "description": body.description})
    return _db[item_id]


@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in _db:
        raise HTTPException(status_code=404, detail="Item not found")
    del _db[item_id]
