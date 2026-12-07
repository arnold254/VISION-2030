from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates


app = FastAPI()

templates = Jinja2Templates(directory="templates")



@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )
@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="register.html",
        context={"request": request}
    )


@app.get("/about")
async def about():
    return {"message": "we are software engineers"}


        
@app.post("/register")
async def register_user(
    fullname: str = Form(),
    email: str = Form(),
    password: str = Form(),
    confirm_password: str = Form()
):
    if password != confirm_password:
        return {"message": "Passwords do not match!"}

    return {
        "message": "Registration successful!",
        "fullname": fullname,
        "email": email
    }
 
