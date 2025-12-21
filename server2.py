from fastapi import FastAPI, HTTPException
app = FastAPI()

@app.get('/')
def home():
    return "Hello from Server 2!"
    raise HTTPException(
        status_code=500,
        detail={
            "error": "Internal Server Error",
            "details": "Something went wrong"
        }
    )

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5002)

