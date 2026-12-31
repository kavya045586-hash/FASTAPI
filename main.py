from fastapi import FastAPI
from pydantic import BaseModel   #usefull for data validation and serialization
from typing import List    

app=FastAPI()

class Tea(BaseModel):
    id : int
    name : str
    origin : str

teas :List[Tea] = []

@app.get("/")
def read_root():
    return {"message":"Welcome to Tea API"}

@app.get("/teas")
def get_teas():
    return teas

@app.post("/teas")
def add_tea(tea: Tea):
    teas.append(tea)
    return {"message":"Tea added successfully"} 

@app.get("/teas/{tea_id}")
def get_tea(tea_id: int):
    for tea in teas:
        if tea.id == tea_id:
            return tea
    return {"message":"Tea not found"}  

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for tea in teas:
        if tea.id == tea_id:
            teas.remove(tea)
            return {"message":"Tea deleted successfully"}
    return {"message":"Tea not found"}

