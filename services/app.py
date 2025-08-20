import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

from services.data_loader.DAL import DataLoader
from services.data_loader.record_structure import Soldier

app = FastAPI()

class SoldierModel(BaseModel):
    ID: int
    First_name: str
    Last_name: str
    Phone_number: str
    Rank: int

class UpdateDataModel(BaseModel):
    First_name: Optional[str] = None
    Last_name: Optional[str] = None
    Phone_number: Optional[str] = None
    Rank: Optional[int] = None


@app.get("/")
def root():
    return {"message": "Hello from fastapi!"}

@app.get("/soldiersdb/get")
def get_soldiers():
    DataLoader.read_data()

@app.post("/soldiersdb/add")
def add_soldier(data: SoldierModel):
    soldier = Soldier(data.ID,data.First_name,data.Last_name,data.Phone_number,data.Rank)
    DataLoader.insert_document(soldier)

@app.patch("/soldiersdb/update/{id}")
def update_soldier(id: int, data: UpdateDataModel):
    DataLoader.update_data(id, data.model_dump(exclude_none=True))

@app.delete("/soldiersdb/delete/{id}")
def delete_soldier(id: int):
    DataLoader.delete_document(id)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)