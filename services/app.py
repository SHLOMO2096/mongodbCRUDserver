import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

from services.data_loader.DAL import DataLoader
from services.data_loader.record_structure import Soldier

app = FastAPI()

class SoldierModel(BaseModel):
    ID: int
    First_name: str
    last_name: str
    phone_number: str
    Rank: int


@app.get("/")
def root():
    return {"message": "Hello from fastapi!"}
@app.get("/soldiersdb/get")
def get_soldiers():
    DataLoader.read_data()

@app.post("/soldiersdb/add", )
def add_soldier(data: SoldierModel):
    soldier = Soldier(data.ID,data.First_name,data.last_name,data.phone_number,data.Rank)
    DataLoader.insert_document(soldier)

@app.put("/soldiersdb/update")
def update_soldier(id: int, data: dict):
    DataLoader.update_data(id, data)

@app.delete("/soldiersdb/delete")
def delete_soldier(id: int):
    DataLoader.delete_document(id)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)