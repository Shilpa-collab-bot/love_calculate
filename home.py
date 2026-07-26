from fastapi import FastAPI,Depends,HTTPException,Header
import random ,time
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database1 import *
app=FastAPI()

app.add_middleware(CORSMiddleware,
                  allow_origins=["*"], 
                # portnumber
                   allow_credentials=True,

                   allow_methods=["*"],
                #    get post put delete
                   allow_headers=["*"]

                   )

class Calculate(BaseModel):
    name:str
    crushname:str


# @app.post('/calculate')
# def calculate(data:Calculate):
#     love=random.randint(10,100)
#     return f"{data.name} Your love percenatge with {data.crushname} is {love} %"


@app.post('/registers')
def register(data:Calculate,db=Depends(get_db)):
    rec=db.query(Love).filter(Love.name==data.name,Love.crushname==data.crushname,).first()
    if rec:
        return {"message": f"Data already exists for {rec.name} and {rec.crushname}. Love percentage: {rec.percentage}%", "percentage": rec.percentage}
    else:
        import random
        love_perc=random.randint(10,100)
        record=Love(name=data.name,crushname=data.crushname,percentage=love_perc)
        db.add(record)
        db.commit()
        return {"message": f"{data.name}, your love percentage is {love_perc}%", "percentage": love_perc}

@app.get('/delete')
def delete(db=Depends(get_db)):
    rec=db.query(Love).delete()
    db.commit()
    return 'deleted successfully'