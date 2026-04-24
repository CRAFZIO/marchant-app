from app.database import supabase
from fastapi import HTTPException

class UserService:
    @staticmethod
    async def get_user_profile(user_id: str):
        res = supabase.table("merchants").select("*").eq("id", user_id).single().execute()
        if not res.data:
            # Fallback to profiles if not in merchants yet
            res = supabase.table("profiles").select("*").eq("id", user_id).single().execute()
        if not res.data:
            raise HTTPException(status_code=404, detail="User not found")
        return res.data

    @staticmethod
    async def update_user(user_id: str, data: dict):
        res = supabase.table("merchants").update(data).eq("id", user_id).execute()
        if not res.data:
            raise HTTPException(status_code=400, detail="Failed to update user")
        return res.data[0]

    @staticmethod
    async def get_all_users():
        # Get from merchants as primary source for admin panel
        res = supabase.table("merchants").select("*").execute()
        return res.data

    @staticmethod
    async def block_user(user_id: str, is_blocked: bool):
        # Update BOTH for consistency
        supabase.table("profiles").update({"is_blocked": is_blocked}).eq("id", user_id).execute()
        res = supabase.table("merchants").update({"is_blocked": is_blocked}).eq("id", user_id).execute()
        
        # Log the action
        supabase.table("activity_logs").insert({
            "user_id": user_id,
            "action": f"{'Blocked' if is_blocked else 'Unblocked'} user",
            "details": {"is_blocked": is_blocked}
        }).execute()

        if not res.data:
             # If not in merchants, just return profiles update status
             return {"status": "Updated in profiles only"}
        return res.data[0]

    @staticmethod
    async def delete_user(user_id: str):
        # Delete from both
        supabase.table("profiles").delete().eq("id", user_id).execute()
        res = supabase.table("merchants").delete().eq("id", user_id).execute()
        
        # Log the action
        supabase.table("activity_logs").insert({
            "action": f"Deleted user {user_id}",
            "details": {"deleted_user_id": user_id}
        }).execute()
        
        return True
