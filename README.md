# JWT Authentication with FastAPI & Vue

This example demonstrates secure JWT authentication using HttpOnly cookies between a FastAPI backend and Vue frontend.

## 🔑 Key Features

- **Backend (FastAPI)**: JWT token generation and validation
- **Frontend (Vue 3)**: Clean authentication UI
- **Secure Cookies**: HttpOnly, SameSite=Lax, Secure, Path=/
- **CORS Configuration**: Proper setup for cross-origin cookie transmission
- **Session Verification**: API endpoint that logs received cookies to console

## 📁 Project Structure

```
.
├── backend/
│   ├── main.py           # FastAPI application
│   └── requirements.txt  # Python dependencies
├── frontend/
│   └── index.html        # Vue 3 single-file application
└── README.md
```

## 🚀 Setup & Run

### Backend (Terminal 1)

```bash
# Navigate to backend directory
cd backend

# Install dependencies
pip install -r requirements.txt --break-system-packages

# Run FastAPI server
python main.py
```

Backend will be available at: http://localhost:8000

### Frontend (Terminal 2)

```bash
# Navigate to frontend directory
cd frontend

# Start a simple HTTP server (Python 3)
python -m http.server 5173

# Or use Node.js http-server if you have it installed:
# npx http-server -p 5173
```

Frontend will be available at: http://localhost:5173

## 🧪 Testing the Application

1. **Open Browser**: Navigate to http://localhost:5173
2. **Login**: Enter any username and password (no validation for demo)
3. **Verify Session**: Click "Verify Session" button
4. **Check Backend Console**: You'll see the cookie details printed:
   ```
   === Session Verification ===
   Cookie 'sessionId' received: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
   All cookies: {'sessionId': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...'}
   ==============================
   ```

5. **Get Protected Data**: Test the protected endpoint
6. **Logout**: Clear the session cookie

## 🔒 Security Features

### Cookie Attributes

- **HttpOnly**: ✅ Prevents JavaScript access (XSS protection)
- **SameSite=Lax**: ✅ CSRF protection
- **Secure**: Set to False for localhost (should be True in production with HTTPS)
- **Path=/**: ✅ Cookie sent with all requests to the domain
- **Max-Age**: 24 hours (86400 seconds)

### CORS Configuration

```python
CORSMiddleware(
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,  # Required for cookies!
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Frontend Request Configuration

```javascript
fetch(url, {
    credentials: 'include'  // Required to send cookies!
})
```

## 🛠️ API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/login` | POST | Authenticates user and sets JWT cookie |
| `/api/verify-session` | GET | Verifies session and prints cookie to console |
| `/api/protected` | GET | Protected route requiring authentication |
| `/api/logout` | POST | Clears session cookie |

## 📝 Important Notes

1. **credentials: 'include'**: Must be set in all fetch requests to send cookies
2. **allow_credentials: True**: Must be set in CORS middleware for cookies to work
3. **HttpOnly cookies**: Cannot be accessed via `document.cookie` in JavaScript (this is intentional for security)
4. **Backend Console**: Check the backend terminal to see cookie verification logs
5. **Production**: Change `Secure` to `True` and use HTTPS

## 🐛 Troubleshooting

### Cookies not being sent?

- Verify `credentials: 'include'` in fetch requests
- Check CORS `allow_credentials: True` is set
- Ensure frontend and backend URLs match the CORS configuration
- Check browser's Network tab → Headers → Cookie

### CORS errors?

- Verify the frontend origin matches `allow_origins` in CORS middleware
- Don't use wildcards (`*`) with `allow_credentials: True`

### Cookie not visible in browser DevTools?

- This is normal! HttpOnly cookies are hidden from JavaScript and DevTools Application tab
- Check Network tab → Headers → Set-Cookie (response) and Cookie (request)

## 🔍 Verifying CORS Works

When you click "Verify Session", check the backend console. You should see:

```
=== Session Verification ===
Cookie 'sessionId' received: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
All cookies: {'sessionId': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...'}
Headers: {...}
==============================
```

This confirms that:
- ✅ The cookie was set correctly by the backend
- ✅ The browser stored the cookie
- ✅ CORS is configured properly to send cookies cross-origin
- ✅ The backend successfully receives the cookie in subsequent requests

## 📚 Tech Stack

- **Backend**: FastAPI 0.104.1, PyJWT 2.8.0
- **Frontend**: Vue 3 (CDN), Vanilla JavaScript
- **Authentication**: JWT with HttpOnly cookies
- **Python**: 3.8+

## 🎯 Production Checklist

- [ ] Change `SECRET_KEY` to a strong, random value
- [ ] Store secrets in environment variables
- [ ] Set `secure=True` for cookies (requires HTTPS)
- [ ] Implement proper user authentication
- [ ] Add password hashing (bcrypt, argon2)
- [ ] Add rate limiting
- [ ] Configure proper CORS origins
- [ ] Add HTTPS/SSL certificates
- [ ] Implement token refresh mechanism
- [ ] Add logging and monitoring

## 📄 License

This is a demo project for educational purposes.
