from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class OrderRequest(BaseModel):
    order_id: str

class OrderResponse(BaseModel):
    order_id: str
    status: str
    delivery_date: str

@router.post("/get_order_status", response_model=OrderResponse)
async def get_order_status(req: OrderRequest):
    return OrderResponse(
        order_id=req.order_id,
        status="Shipped",
        delivery_date="2026-02-20"
    )
