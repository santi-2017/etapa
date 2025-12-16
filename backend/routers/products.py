from fastapi import APIRouter, HTTPException
from backend.db.supabase import supabase
from backend.models.product import Product, ProductCreate, ProductUpdate
from typing import List

router = APIRouter(
    prefix="/products",
    tags=["products"],
)

@router.get("/", response_model=List[Product])
def get_products():
    response = supabase.table("products").select("*").execute()
    return response.data

@router.post("/", response_model=Product)
def create_product(product: ProductCreate):
    response = supabase.table("products").insert(product.dict()).execute()
    if not response.data:
        raise HTTPException(status_code=400, detail="Could not create product")
    return response.data[0]

@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int):
    response = supabase.table("products").select("*").eq("id", product_id).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Product not found")
    return response.data[0]

@router.put("/{product_id}", response_model=Product)
def update_product(product_id: int, product: ProductUpdate):
    # Filter out None values to only update provided fields
    update_data = {k: v for k, v in product.dict().items() if v is not None}
    response = supabase.table("products").update(update_data).eq("id", product_id).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Product not found")
    return response.data[0]

@router.delete("/{product_id}")
def delete_product(product_id: int):
    response = supabase.table("products").delete().eq("id", product_id).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted successfully"}
