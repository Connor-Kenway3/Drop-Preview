import requests
from fastapi import FastAPI, Form, Request, Response
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import os
import json
import httpx

app = FastAPI()
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), "..", "templates"))
app.mount("/static", StaticFiles(directory=os.path.join(os.path.dirname(__file__), "..", "static")), name="static")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RPCS_FILE = os.path.join(BASE_DIR, "rpcs.json")

client = httpx.AsyncClient(timeout=10)


with open(RPCS_FILE, "r") as f:
    RPC_DATA = json.load(f)


def get_chain_name(chain_id: int):
    for chain in RPC_DATA:
        if chain.get("chainId") == chain_id:
            return chain.get("name")
    return "Unknown Chain"

@app.get("/")
async def homepage(request: Request):
    print('rendered')
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/allocation")
async def check_allocation(request: Request, address: str = Form(...), project: str = Form(...)):
    print(address, project)
    if project = "Genlayer":
        project = "7dba0b23"
    url = f"https://acs-v4.clique.tech/allocations"
    payload = {"address": address, "appId": project}
    headers = {"Content-Type": "application/json"}
    try:
        resp = await client.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        response = resp.json()
        if not response.get("data"):
            allocation = 0
        else:
            allocation = int(response["data"][0]["allocation"]) / 10**18
        print(f'Allocation: {allocation}')
    except Exception as e:
        allocation = None
        try:
            print(resp.json())  # Only if response exists
        except:
            print("No JSON response")
        print(e)

    return JSONResponse({
        "allocation": allocation,
    })

@app.post("/contracts")
async def check_contract(request: Request):
    body = await request.json()
    project = body.get("project")
    print(project)
    url = f"https://acs-v4.clique.tech/deployment"
    payload = {"name": 'Distributor', "appId": project}
    headers = {"Content-Type": "application/json"}
    front_data={}
    try:
        resp = await client.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        roles = data.get("roles", {})
        chain_id = int(data.get("chainId", 0))
        front_data["Claim Chain"] = get_chain_name(chain_id)
        front_data["Airdrop Contract"] = roles.get("contract")
        print(front_data)
    except Exception as e  :
        front_data["Contract Info"] = "Deployment not added"
        try:
            print(resp.json())  # Only if response exists
        except:
            print("No JSON response")
        print(e)

    return JSONResponse(front_data)

