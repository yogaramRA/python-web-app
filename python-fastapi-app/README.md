# Token Generator API

A FastAPI application that generates secure random tokens with a beautiful web interface.

## Features

- 🔐 Generate secure random tokens using Python's `secrets` module
- 📝 RESTful API with automatic OpenAPI documentation
- 🎨 Modern, responsive HTML interface
- ✅ Comprehensive test coverage with pytest
- 🔍 Input validation using Pydantic models
- 💾 In-memory token storage

## API Endpoints

### `POST /generate-token`
Generate one or more secure tokens.

**Request Body:**
\`\`\`json
{
  "count": 1,
  "length": 32
}
\`\`\`

**Response:**
\`\`\`json
{
  "tokens": ["generated-token-here"],
  "count": 1
}
\`\`\`

### `GET /tokens`
Retrieve all generated tokens from storage.

**Response:**
\`\`\`json
{
  "tokens": ["token1", "token2", "token3"],
  "count": 3
}
\`\`\`

### `DELETE /tokens`
Clear all stored tokens.

**Response:**
\`\`\`json
{
  "message": "Cleared 3 tokens",
  "remaining": 0
}
\`\`\`

### `GET /tokens/{token_id}`
Get a specific token by its index.

**Response:**
\`\`\`json
{
  "token": "specific-token-here",
  "index": 0
}
\`\`\`

### `GET /health`
Health check endpoint.

**Response:**
\`\`\`json
{
  "status": "healthy",
  "message": "Token Generator API is running"
}
\`\`\`

## Installation

1. **Install dependencies:**
\`\`\`bash
pip install -r requirements.txt
\`\`\`

## Running the Application

1. **Start the server:**
\`\`\`bash
cd python-fastapi-app
python main.py
\`\`\`

Or using uvicorn directly:
\`\`\`bash
uvicorn main:app --reload
\`\`\`

2. **Access the application:**
- Web Interface: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Alternative API Docs: http://localhost:8000/redoc

## Running Tests

\`\`\`bash
cd python-fastapi-app
pytest tests/test_main.py -v
\`\`\`

For coverage report:
\`\`\`bash
pytest tests/test_main.py --cov=main --cov-report=html
\`\`\`

## Project Structure

\`\`\`
python-fastapi-app/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── static/
│   └── index.html      # Web interface
├── tests/
│   └── test_main.py    # Test suite
└── README.md           # Documentation
\`\`\`

## Technology Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server for running the application
- **Pytest**: Testing framework
- **Python Secrets**: Cryptographically strong random token generation

## Development

### Adding New Endpoints

1. Define Pydantic models for request/response
2. Create the endpoint function with proper type hints
3. Add tests in `tests/test_main.py`

### API Documentation

FastAPI automatically generates interactive API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Security Notes

- Tokens are generated using Python's `secrets` module for cryptographic strength
- Input validation ensures safe parameter ranges (1-100 tokens, 8-128 length)
- In-memory storage - tokens are cleared on server restart

## License

MIT License - feel free to use this project for learning and development!
