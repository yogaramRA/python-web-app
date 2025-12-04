from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import secrets
from typing import List

app = FastAPI(
    title="Token Generator API",
    description="A FastAPI application that generates secure tokens",
    version="1.0.0"
)

# Pydantic models
class TokenRequest(BaseModel):
    """Request model for token generation"""
    count: int = Field(default=1, ge=1, le=100, description="Number of tokens to generate (1-100)")
    length: int = Field(default=32, ge=8, le=128, description="Length of each token (8-128)")

class TokenResponse(BaseModel):
    """Response model containing generated tokens"""
    tokens: List[str]
    count: int

# In-memory storage for generated tokens
token_storage: List[str] = []

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the HTML form"""
    with open("python-fastapi-app/static/index.html", "r") as f:
        return f.read()

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Token Generator API is running"}

@app.post("/generate-token", response_model=TokenResponse)
async def generate_token(request: TokenRequest):
    """
    Generate secure random tokens
    
    Args:
        request: TokenRequest with count and length parameters
        
    Returns:
        TokenResponse containing list of generated tokens
    """
    try:
        tokens = [secrets.token_urlsafe(request.length)[:request.length] for _ in range(request.count)]
        
        # Store tokens in memory
        token_storage.extend(tokens)
        
        return TokenResponse(tokens=tokens, count=len(tokens))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating tokens: {str(e)}")

@app.get("/tokens", response_model=TokenResponse)
async def get_all_tokens():
    """
    Retrieve all generated tokens from storage
    
    Returns:
        TokenResponse containing all stored tokens
    """
    return TokenResponse(tokens=token_storage, count=len(token_storage))

@app.delete("/tokens")
async def clear_tokens():
    """
    Clear all stored tokens
    
    Returns:
        Success message with count of deleted tokens
    """
    count = len(token_storage)
    token_storage.clear()
    return {"message": f"Cleared {count} tokens", "remaining": 0}

@app.get("/tokens/{token_id}")
async def get_token_by_id(token_id: int):
    """
    Get a specific token by its index
    
    Args:
        token_id: Index of the token in storage
        
    Returns:
        The token at the specified index
    """
    if token_id < 0 or token_id >= len(token_storage):
        raise HTTPException(status_code=404, detail="Token not found")
    
    return {"token": token_storage[token_id], "index": token_id}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
