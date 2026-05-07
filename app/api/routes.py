from fastapi import APIRouter, HTTPException
from app.services.agent import agent
from app.api.schemas import QueryRequest

router = APIRouter()

@router.post("/query")
def query_endpoint(req: QueryRequest):
    try:
        result = agent(req.query)
        return {"response": result}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail= str(e))