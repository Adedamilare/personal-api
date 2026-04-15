from fastapi import FastAPI
from fastapi.responses import JSONResponse
 
app = FastAPI(title="Personal API", version="1.0.0")
 
 
@app.get("/")
async def root():
    return JSONResponse(
        status_code=200,
        content={"message": "API is running"}
    )
 
 
@app.get("/health")
async def health():
    return JSONResponse(
        status_code=200,
        content={"message": "healthy"}
    )
 
 
@app.get("/me")
async def me():
    return JSONResponse(
        status_code=200,
        content={
            "name": "Oluwadare Adesogan",
            "email": "Oluwadare.adesogan@gmail.com",
            "github": "https://github.com/Adedamilare"
        }
    )