from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.schemas.schemas import ProductCreate, Product
from app.dependencies.auth import get_current_user
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/", response_model=List[Product])
async def get_products(
    search: str = None, 
    low_stock: bool = False, 
    user = Depends(get_current_user)
):
    return await ProductService.get_products(user.id, search, low_stock)

@router.post("/", response_model=Product)
async def create_product(product: ProductCreate, user = Depends(get_current_user)):
    return await ProductService.create_product(product, user.id)

@router.put("/{product_id}", response_model=Product)
async def update_product(product_id: str, product: ProductCreate, user = Depends(get_current_user)):
    return await ProductService.update_product(product_id, product, user.id)

@router.delete("/{product_id}")
async def delete_product(product_id: str, user = Depends(get_current_user)):
    await ProductService.delete_product(product_id, user.id)
    return {"message": "Product deleted successfully"}
