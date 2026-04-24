from app.database import supabase
from app.schemas.schemas import DashboardStats
from datetime import datetime, timedelta

class AdminService:
    @staticmethod
    def get_global_stats():
        # 1. Total Users (Merchants)
        merchants = supabase.table("merchants").select("id", count="exact").execute()
        total_users = merchants.count if merchants.count is not None else 0

        # 2. Active Users Today (Signups or logins logged in activity_logs)
        today = datetime.now().date().isoformat()
        active_users = supabase.table("activity_logs").select("user_id", count="exact")\
            .filter("created_at", "gte", today).execute()
        active_today = active_users.count if active_users.count is not None else 0

        # 3. Total Orders
        orders_res = supabase.table("orders").select("total_amount", "total_profit", count="exact").execute()
        total_orders = orders_res.count if orders_res.count is not None else 0

        # 4. Total Revenue & Profit
        total_revenue = sum(float(o.get('total_amount', 0)) for o in orders_res.data)
        total_profit = sum(float(o.get('total_profit', 0)) for o in orders_res.data)

        return {
            "total_users": total_users,
            "active_today": active_today,
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "total_profit": total_profit
        }

    @staticmethod
    def get_all_users():
        res = supabase.table("merchants").select("*").order("created_at", desc=True).execute()
        return res.data

    @staticmethod
    def get_user_details(user_id: str):
        # Merchant Info
        merchant = supabase.table("merchants").select("*").eq("id", user_id).single().execute()
        
        # Stats for this user
        orders = supabase.table("orders").select("*").eq("user_id", user_id).execute()
        products = supabase.table("products").select("*", count="exact").eq("user_id", user_id).execute()
        
        total_sales = sum(float(o.get('total_amount', 0)) for o in orders.data)
        total_profit = sum(float(o.get('total_profit', 0)) for o in orders.data)
        
        return {
            "profile": merchant.data,
            "stats": {
                "total_products": products.count,
                "total_orders": len(orders.data),
                "total_sales": total_sales,
                "total_profit": total_profit
            },
            "recent_orders": orders.data[:5]
        }

    @staticmethod
    def get_global_inventory():
        # Get all products across all merchants
        res = supabase.table("products").select("*, merchants(name)").order("created_at", desc=True).execute()
        return res.data

    @staticmethod
    def get_activity_logs(limit: int = 50):
        res = supabase.table("activity_logs").select("*, merchants(name)").order("created_at", desc=True).limit(limit).execute()
        return res.data
