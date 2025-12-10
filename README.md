# Simple Todo API

A lightweight REST API for managing todo lists, built with Python Flask.

## Features

- Create, read, update, and delete todos
- In-memory storage (simple and fast)
- RESTful API design
- Input validation and error handling
- JSON responses

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd simple-todo-api-1765385272
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Start the Flask application:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Documentation

### Endpoints

#### GET /todos
Retrieve all todos.

**Response:**
```json
[
  {
    "id": "uuid-string",
    "title": "Sample todo",
    "completed": false,
    "created_at": "2023-12-10T10:30:00.123456"
  }
]
```

#### POST /todos
Create a new todo.

**Request Body:**
```json
{
  "title": "New todo item"
}
```

**Response:**
```json
{
  "id": "uuid-string",
  "title": "New todo item",
  "completed": false,
  "created_at": "2023-12-10T10:30:00.123456"
}
```

**Status Codes:**
- `201` - Todo created successfully
- `400` - Bad request (missing or empty title)

#### PUT /todos/<id>
Update an existing todo.

**Request Body:**
```json
{
  "title": "Updated title",
  "completed": true
}
```

**Response:**
```json
{
  "id": "uuid-string",
  "title": "Updated title",
  "completed": true,
  "created_at": "2023-12-10T10:30:00.123456",
  "updated_at": "2023-12-10T11:00:00.123456"
}
```

**Status Codes:**
- `200` - Todo updated successfully
- `400` - Bad request (empty title)
- `404` - Todo not found

#### DELETE /todos/<id>
Delete a todo.

**Response:**
```json
{
  "id": "uuid-string",
  "title": "Deleted todo",
  "completed": false,
  "created_at": "2023-12-10T10:30:00.123456"
}
```

**Status Codes:**
- `200` - Todo deleted successfully
- `404` - Todo not found

### Error Responses

All error responses follow this format:
```json
{
  "error": "Error description"
}
```

## Examples

### Create a todo
```bash
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries"}'
```

### Get all todos
```bash
curl http://localhost:5000/todos
```

### Update a todo
```bash
curl -X PUT http://localhost:5000/todos/<todo-id> \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Delete a todo
```bash
curl -X DELETE http://localhost:5000/todos/<todo-id>
```

## Data Structure

Each todo contains:
- `id`: Unique identifier (UUID string)
- `title`: Todo title (string)
- `completed`: Completion status (boolean)
- `created_at`: Creation timestamp (ISO 8601 string)
- `updated_at`: Last update timestamp (ISO 8601 string, only present after updates)

## Notes

- Data is stored in memory and will be lost when the application restarts
- The API runs on port 5000 by default
- Debug mode is enabled for development