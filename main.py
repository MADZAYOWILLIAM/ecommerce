from fastapi import FastAPI 

app=FastAPI()




@app.get("/prodcuts")
async def read():
    return {"Hello": "World"}