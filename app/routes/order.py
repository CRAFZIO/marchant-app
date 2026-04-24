from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.schemas.schemas import OrderCreate, Order, OrderItem
from app.dependencies.auth import get_current_user
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=Order)
async def create_order(order_data: OrderCreate, user = Depends(get_current_user)):
    return await OrderService.create_order_transactional(user.id, order_data.items)

@router.get("/", response_model=List[Order])
async def get_orders(search: str = None, user = Depends(get_current_user)):
    return await OrderService.get_orders(user.id, search)

@router.get("/{order_id}", response_model=Order)
async def get_order(order_id: str, user = Depends(get_current_user)):
    return await OrderService.get_order_by_id(order_id, user.id)
