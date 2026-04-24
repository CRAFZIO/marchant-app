from fastapi import Request, HTTPException, Depends
from app.database import supabase

async def get_current_user(request: Request):
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    
    token = auth_header.replace("Bearer ", "")
    try:
        user_res = supabase.auth.get_user(token)
        if not user_res or not user_res.user:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        # Check if user is blocked in the merchants table
        merchant_res = supabase.table("merchants").select("is_blocked").eq("id", user_res.user.id).execute()
        if merchant_res.data and merchant_res.data[0].get("is_blocked"):
            raise HTTPException(status_code=403, detail="Your account has been blocked by an administrator")
            
        return user_res.user
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))

async def require_admin(user = Depends(get_current_user)):
    try:
        # Check if user exists in the 'craf' (admin) table
        admin_res = supabase.table("craf").select("id").eq("id", user.id).single().execute()
        if admin_res.data:
            return user
        
        # Fallback check on profiles role (for backward compatibility if needed)
        profile_res = supabase.table("profiles").select("role").eq("id", user.id).single().execute()
        if profile_res.data and profile_res.data.get("role") == "admin":
            return user
            
        raise HTTPException(status_code=403, detail="Admin privileges required")
    except Exception:
        raise HTTPException(status_code=403, detail="Admin privileges required")
