from app.database import supabase
from datetime import datetime

class DashboardService:
    @staticmethod
    async def get_stats(user_id: str):
        now = datetime.now()
        today_start = datetime(now.year, now.month, now.day).isoformat()

        # Fetch today's orders
        orders_res = supabase.table("orders").select("*").eq("user_id", user_id).gte("created_at", today_start).execute()
        
        # Fetch products for low stock
        products_res = supabase.table("products").select("quantity").eq("user_id", user_id).execute()

        total_sales = 0
        total_profit = 0
        low_stock_count = 0

        for order in orders_res.data:
            total_sales += float(order.get("total_amount", 0))
            total_profit += float(order.get("total_profit", 0))

        for product in products_res.data:
            if product.get("quantity", 0) < 5:
                low_stock_count += 1

        return {
            "total_sales": total_sales,
            "total_profit": total_profit,
            "total_orders": len(orders_res.data),
            "low_stock_count": low_stock_count
        }
