from fastapi import FastAPI, Response, Cookie, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, timedelta
import jwt
from typing import Optional

app = FastAPI()

# CORS configuration - important for cookies to work cross-origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vue dev server
    allow_credentials=True,  # Required for cookies
    allow_methods=["*"],
    allow_headers=["*"],
)

# Secret key for JWT (use environment variable in production)
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"

class LoginRequest(BaseModel):
    username: str
    password: str

def create_jwt_token(username: str) -> str:
    """Create a JWT token"""
    payload = {
        "sub": username,
        "exp": datetime.utcnow() + timedelta(hours=24),
        "iat": datetime.utcnow()
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

@app.post("/api/login")
async def login(login_data: LoginRequest, response: Response):
    """
    Login endpoint that creates JWT and sets it as HttpOnly cookie
    """
    # Simple validation (use proper authentication in production)
    if login_data.username and login_data.password:
        # Create JWT token
        token = create_jwt_token(login_data.username)
        
        # Set cookie with secure attributes
        response.set_cookie(
            key="sessionId",
            value=token,
            httponly=True,  # Prevents JavaScript access
            secure=False,    # Set to True in production with HTTPS
            samesite="lax",  # CSRF protection
            max_age=86400,   # 24 hours
            path="/"
        )
        
        return {
            "success": True,
            "message": "Login successful",
            "username": login_data.username
        }
    
    return {"success": False, "message": "Invalid credentials"}

@app.get("/api/verify-session")
async def verify_session(request: Request, sessionId: Optional[str] = Cookie(None)):
    """
    API endpoint to verify the session cookie is being sent correctly
    This demonstrates CORS is working properly for cookies
    """
    print(f"=== Session Verification ===")
    print(f"Cookie 'sessionId' received: {sessionId}")
    print(f"All cookies: {request.cookies}")
    print(f"Headers: {dict(request.headers)}")
    print("=" * 30)
    
    if sessionId:
        try:
            # Decode and verify JWT
            payload = jwt.decode(sessionId, SECRET_KEY, algorithms=[ALGORITHM])
            return {
                "success": True,
                "message": "Session valid",
                "sessionId": sessionId[:20] + "...",  # Show partial token
                "username": payload.get("sub"),
                "expires": payload.get("exp")
            }
        except jwt.ExpiredSignatureError:
            return {"success": False, "message": "Session expired"}
        except jwt.InvalidTokenError:
            return {"success": False, "message": "Invalid session"}
    
    return {"success": False, "message": "No session cookie found"}

@app.post("/api/logout")
async def logout(response: Response):
    """Logout endpoint that clears the session cookie"""
    response.delete_cookie(
        key="sessionId",
        path="/",
        samesite="lax"
    )
    return {"success": True, "message": "Logged out successfully"}

@app.get("/api/protected")
async def protected_route(sessionId: Optional[str] = Cookie(None)):
    """Example protected route that requires authentication"""
    if not sessionId:
        return {"success": False, "message": "Authentication required"}
    
    try:
        payload = jwt.decode(sessionId, SECRET_KEY, algorithms=[ALGORITHM])
        return {
            "success": True,
            "message": f"Hello {payload.get('sub')}! This is protected data.",
            "data": {"secret": "This is sensitive information"}
        }
    except jwt.InvalidTokenError:
        return {"success": False, "message": "Invalid or expired session"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
