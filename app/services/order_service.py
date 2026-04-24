from app.database import supabase
from fastapi import HTTPException
import json

class OrderService:
    @staticmethod
    async def create_order_transactional(user_id: str, items: list):
        try:
            # We call the RPC function to execute the transaction safely
            items_json = [{"product_id": str(i.product_id), "quantity": i.quantity} for i in items]
            
            res = supabase.rpc("create_order_transaction", {
                "p_user_id": user_id,
                "p_items": items_json
            }).execute()
            
            if not res.data:
                raise HTTPException(status_code=500, detail="Failed to create order")
                
            # Fetch the newly created order
            order_id = res.data
            order_res = supabase.table("orders").select("*, items:order_items(*)").eq("id", order_id).single().execute()
            return order_res.data
            
        except Exception as e:
            # Check if it's our custom raised exceptions from postgres
            error_msg = str(e)
            if "Insufficient stock" in error_msg or "Product" in error_msg:
                raise HTTPException(status_code=400, detail=error_msg)
            raise HTTPException(status_code=500, detail=f"Transaction failed: {error_msg}")

    @staticmethod
    async def get_orders(user_id: str, search: str = None):
        query = supabase.table("orders").select("*, items:order_items(*)").eq("user_id", user_id)
        
        if search:
            # Simple search by partial ID
            query = query.ilike("id", f"%{search}%")
            
        res = query.order("created_at", desc=True).execute()
        return res.data

    @staticmethod
    async def get_order_by_id(order_id: str, user_id: str):
        res = supabase.table("orders").select("*, items:order_items(*)").eq("id", order_id).eq("user_id", user_id).single().execute()
        if not res.data:
            raise HTTPException(status_code=404, detail="Order not found")
        return res.data
