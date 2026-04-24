from app.database import supabase
from fastapi import HTTPException
from app.schemas.schemas import ProductCreate

class ProductService:
    @staticmethod
    async def get_products(user_id: str, search: str = None, low_stock: bool = False):
        query = supabase.table("products").select("*").eq("user_id", user_id)
        
        if search:
            query = query.ilike("name", f"%{search}%")
        
        if low_stock:
            query = query.lt("quantity", 5)
            
        res = query.order("created_at", desc=True).execute()
        return res.data

    @staticmethod
    async def create_product(product: ProductCreate, user_id: str):
        if product.quantity < 0:
            raise HTTPException(status_code=400, detail="Quantity cannot be negative")
        
        data = product.dict()
        data["user_id"] = user_id
        res = supabase.table("products").insert(data).execute()
        if not res.data:
            raise HTTPException(status_code=400, detail="Failed to create product")
        return res.data[0]

    @staticmethod
    async def update_product(product_id: str, product: ProductCreate, user_id: str):
        if product.quantity < 0:
            raise HTTPException(status_code=400, detail="Quantity cannot be negative")

        res = supabase.table("products").update(product.dict()).eq("id", product_id).eq("user_id", user_id).execute()
        if not res.data:
            raise HTTPException(status_code=404, detail="Product not found or unauthorized")
        return res.data[0]

    @staticmethod
    async def delete_product(product_id: str, user_id: str):
        res = supabase.table("products").delete().eq("id", product_id).eq("user_id", user_id).execute()
        if not res.data:
            raise HTTPException(status_code=404, detail="Product not found or unauthorized")
        return True
