from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from uuid import UUID

class UserProfile(BaseModel):
    id: UUID
    name: Optional[str]
    business_name: Optional[str] = None
    address: Optional[str] = None
    contact_number: Optional[str] = None
    role: str
    is_blocked: bool

class ProductBase(BaseModel):
    name: str
    quantity: int
    cost_price: float
    selling_price: float

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

class OrderItemBase(BaseModel):
    product_id: UUID
    quantity: int

class OrderCreate(BaseModel):
    items: List[OrderItemBase]

class OrderItem(BaseModel):
    id: UUID
    order_id: UUID
    product_id: UUID
    quantity: int
    price: float
    profit: float

class UserUpdate(BaseModel):
    name: Optional[str] = None
    business_name: Optional[str] = None
    address: Optional[str] = None
    contact_number: Optional[str] = None
    is_blocked: Optional[bool] = None

class DashboardStats(BaseModel):
    total_sales: float
    total_profit: float
    total_orders: int
    low_stock_count: int

class Order(BaseModel):
    id: UUID
    user_id: UUID
    total_amount: float
    total_profit: float
    items: Optional[List[OrderItem]] = []
    created_at: datetime
