from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

# List of backend servers
SERVERS = [
    "http://127.0.0.1:5001",
    "http://127.0.0.1:5002",
    "http://127.0.0.1:5003"
]

current_index = 0

@app.get('/')
def balance_request():
    global current_index

    # Pick the next server (Round Robin)
    target = SERVERS[current_index]
    current_index = (current_index + 1) % len(SERVERS)

    try:
        response = requests.get(target)
        return {
            "target_server": target,
            "response": response.text
        }
    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail={
                "error": f"Server {target} unreachable",
                "details": str(e)
            }
        )


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
