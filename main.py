

from fastapi import FastAPI,Request,Form
from fastapi.responses import HTMLResponse,RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"),name="static")

templates= Jinja2Templates(directory="templates")


tasks = []

@app.get("/",response_class=HTMLResponse)
async def home(request : Request):

    return templates.TemplateResponse("index.html",{"request":request,"tasks":tasks})


@app.post("/add")

async def add_task(task:str=Form(...)):
    tasks.append(task)
    return RedirectResponse("/",status_code=303)

@app.post("/delete/{task_id}")

async def delete_task(task_id:int):
    if 0<=task_id < len(tasks):
        tasks.pop(task_id)
    return RedirectResponse("/",status_code=303)

# uvicorn main:app --reload
