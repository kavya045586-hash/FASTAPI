# ☕ FastAPI Tea Management API

A beginner-friendly REST API built using **Python, FastAPI, Pydantic, and Uvicorn**.

This project documents my hands-on learning of backend development: creating HTTP endpoints, validating request data, testing APIs with Swagger UI, and understanding how a Python application becomes accessible through a browser.

> **Project status:** Learning project. Implements Create, Read, and Delete operations using temporary in-memory storage. It does not yet have an update endpoint or database.

## 📌 Features

- Welcome endpoint
- List all teas
- Add a tea with validated input
- Find a tea using its ID
- Delete a tea using its ID
- Automatically generated Swagger UI documentation

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language and application logic |
| FastAPI | Defines API routes and handles requests |
| Pydantic | Validates request data using Python type hints |
| Uvicorn | ASGI server that serves the app over HTTP |
| OpenAPI | Machine-readable specification of the API |
| Swagger UI | Interactive interface for exploring and testing endpoints |

## 📁 Project Structure

```text
FASTAPI/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

Local folders such as `venv/` and `__pycache__/` are excluded from Git with `.gitignore`.

## 🚀 Installation and Setup

### 1. Clone the repository

```powershell
git clone https://github.com/kavya045586-hash/FASTAPI.git
cd FASTAPI
```

### 2. Create and activate a virtual environment (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

The terminal should now show `(venv)`.

### 3. Install dependencies

If `requirements.txt` contains the project dependencies:

```powershell
python -m pip install -r requirements.txt
```

Alternatively, install the two primary packages directly:

```powershell
python -m pip install fastapi uvicorn
```

To generate or refresh `requirements.txt` from the active environment:

```powershell
python -m pip freeze > requirements.txt
```

### 4. Start the application

```powershell
python -m uvicorn main:app --reload
```

**Command breakdown:**

- `python -m uvicorn`: Run Uvicorn using the active Python environment.
- `main`: Import the `main.py` module.
- `app`: Use the FastAPI application object named `app`.
- `--reload`: Automatically restart the development server when code changes.

Expected startup message includes:

```text
Uvicorn running on http://127.0.0.1:8000
Application startup complete.
```

`127.0.0.1` means the local computer, and `8000` is the port. Keep the terminal open while testing. Press `Ctrl+C` to stop the server.

## 🌐 Useful URLs

| URL | What it shows |
|---|---|
| http://127.0.0.1:8000/ | Welcome JSON response |
| http://127.0.0.1:8000/teas | Current tea list |
| http://127.0.0.1:8000/docs | Swagger UI |
| http://127.0.0.1:8000/redoc | ReDoc documentation |
| http://127.0.0.1:8000/openapi.json | Generated OpenAPI specification |

These localhost URLs work when the application is running on your own computer. Pushing the source code to GitHub does **not** deploy the API to the internet.

## 📖 API Endpoints

| Method | Endpoint | Function | Purpose |
|---|---|---|---|
| `GET` | `/` | `read_root()` | Welcome message |
| `GET` | `/teas` | `get_teas()` | List all teas |
| `POST` | `/teas` | `add_tea()` | Add a tea |
| `GET` | `/teas/{tea_id}` | `get_tea()` | Find a tea by ID |
| `DELETE` | `/teas/{tea_id}` | `delete_tea()` | Remove a tea by ID |

### 1. Creating the FastAPI application

```python
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()
```

- `FastAPI` creates the application and registers API endpoints.
- `BaseModel` provides structured data validation and serialization.
- `List` describes a list's element type in the type annotation.
- `app = FastAPI()` creates the application instance Uvicorn will run.

### 2. Defining the Tea model

```python
class Tea(BaseModel):
    id: int
    name: str
    origin: str
```

The model describes the expected structure of a tea:

```json
{
  "id": 1,
  "name": "Green Tea",
  "origin": "China"
}
```

Pydantic checks the incoming request body. Missing required fields or invalid values normally result in an HTTP `422 Unprocessable Entity` validation response. Some values may be converted automatically if Pydantic can safely validate them.

### 3. Storing data in memory

```python
teas: List[Tea] = []
```

This creates an initially empty Python list intended to hold `Tea` objects. It is **not a database**: data is lost when the process restarts, and it is not shared reliably across multiple worker processes.

### 4. GET `/`: Welcome response

```python
@app.get("/")
def read_root():
    return {"message": "Welcome to Tea API"}
```

`@app.get("/")` connects the HTTP `GET /` request to the `read_root()` function. FastAPI converts the returned Python dictionary to a JSON response:

```json
{"message": "Welcome to Tea API"}
```

### 5. GET `/teas`: List all teas

```python
@app.get("/teas")
def get_teas():
    return teas
```

Initially, the response is:

```json
[]
```

After adding teas, the response contains their data as a JSON array.

### 6. POST `/teas`: Add a tea

```python
@app.post("/teas")
def add_tea(tea: Tea):
    teas.append(tea)
    return {"message": "Tea added successfully"}
```

- `@app.post("/teas")` handles POST requests to `/teas`.
- `tea: Tea` tells FastAPI to validate the JSON request body against the `Tea` model.
- `teas.append(tea)` adds the validated object to the list.
- The function returns a success message as JSON.

**Example request body:**

```json
{
  "id": 1,
  "name": "Green Tea",
  "origin": "China"
}
```

**Response:**

```json
{"message": "Tea added successfully"}
```

The current implementation returns HTTP `200 OK` on success; it could be improved to return `201 Created`.

### 7. GET `/teas/{tea_id}`: Find a tea

```python
@app.get("/teas/{tea_id}")
def get_tea(tea_id: int):
    for tea in teas:
        if tea.id == tea_id:
            return tea
    return {"message": "Tea not found"}
```

For `GET /teas/1`, FastAPI converts the path parameter to an integer and passes it to `get_tea()`. The loop checks each tea until the matching ID is found.

**Example response when found:**

```json
{
  "id": 1,
  "name": "Green Tea",
  "origin": "China"
}
```

**When not found:**

```json
{"message": "Tea not found"}
```

**Important:** This version still returns HTTP `200 OK` for a missing tea. A future improvement is to raise `HTTPException(status_code=404, detail="Tea not found")`.

### 8. DELETE `/teas/{tea_id}`: Remove a tea

```python
@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for tea in teas:
        if tea.id == tea_id:
            teas.remove(tea)
            return {"message": "Tea deleted successfully"}
    return {"message": "Tea not found"}
```

For `DELETE /teas/1`, the function searches the list and removes the first tea whose ID equals `1`.

**Response on success:**

```json
{"message": "Tea deleted successfully"}
```

Because duplicate IDs are not prevented, this function only removes the first matching entry.

## 🧠 My Key Learning: How Can Python Code Open in a Browser?

At first, I wondered: **I only wrote Python code. I didn't create HTML, CSS, or JavaScript. So how can I access HTTP URLs and Swagger UI?**

Here is what happens:

1. I define an application with `app = FastAPI()` and routes with decorators like `@app.get()`.
2. I run `python -m uvicorn main:app --reload`.
3. Uvicorn starts an **ASGI web server** on `127.0.0.1:8000`.
4. My browser sends an HTTP request to that server.
5. FastAPI matches the requested URL and method to my Python function.
6. The function returns data; FastAPI serializes it (usually as JSON).
7. The HTTP response is sent back to the browser.

**A JSON API response is not the same as an HTML webpage.** The browser can display raw JSON without a frontend application.

### How does Swagger UI appear automatically?

FastAPI automatically provides documentation routes by default:

- `/openapi.json` describes the routes, parameters, and request models in the OpenAPI format.
- `/docs` serves an HTML page that loads Swagger UI.
- Swagger UI reads the OpenAPI specification and creates interactive API testing controls.
- `/redoc` provides another documentation interface.

So I did **not** write the Swagger UI buttons or layout. FastAPI integrates the documentation tools, and Uvicorn serves the pages and API responses.

### What happens when I click Execute in Swagger UI?

For `POST /teas`:

1. I enter JSON in Swagger UI.
2. Swagger UI sends an HTTP POST request to `/teas`.
3. Uvicorn passes the request to FastAPI.
4. FastAPI uses Pydantic to validate the body as a `Tea` object.
5. `add_tea()` appends the object to the `teas` list.
6. FastAPI returns the success message in an HTTP JSON response.
7. Swagger UI displays the response status and body.

### Is Swagger UI my frontend?

Swagger UI is a **ready-made interface for API documentation and testing**, not a custom Tea Management website. A separate user-facing frontend could later be built with HTML, CSS, JavaScript, or a framework such as React.

## 🧪 Testing the API in Swagger UI

Open **http://127.0.0.1:8000/docs** while Uvicorn is running.

1. Expand **GET /**, click **Try it out**, then **Execute**. Check the welcome message.
2. Execute **GET /teas**. Initially it returns `[]`.
3. Expand **POST /teas**, click **Try it out**, and submit:

   ```json
   {
     "id": 1,
     "name": "Green Tea",
     "origin": "China"
   }
   ```

4. Execute **GET /teas** again. The list should now contain Green Tea.
5. Execute **GET /teas/{tea_id}** with `tea_id = 1`.
6. Execute **DELETE /teas/{tea_id}** with `tea_id = 1`.
7. Execute **GET /teas** once more to confirm the tea was removed.

Swagger UI can send `GET`, `POST`, and `DELETE` requests. Simply typing a URL into the browser address bar normally sends a `GET` request.

## 📚 HTTP Concepts Learned

| Concept | Meaning |
|---|---|
| HTTP | Protocol used for communication between clients and servers |
| GET | Request to retrieve data |
| POST | Request to submit/create data |
| DELETE | Request to remove data |
| Path parameter | Variable in a URL, such as `{tea_id}` |
| Request body | Data sent by the client, often JSON |
| Response body | Data returned by the server |
| `200 OK` | Request succeeded |
| `201 Created` | Resource created successfully (not used by the current POST route) |
| `404 Not Found` | Resource not found (planned improvement) |
| `422` | Request validation failed |
| REST API | API style based on resources and HTTP operations |

## ⚠️ Current Limitations

- Data is stored in memory and disappears after a server restart.
- Duplicate tea IDs are accepted.
- Missing IDs return a JSON message with HTTP `200`, instead of HTTP `404`.
- Only Create, Read, and Delete are implemented; **Update is not yet implemented**.
- No authentication, database, or automated test suite yet.
- Intended for local development and learning, not production deployment.

## 🎯 Next Learning Goals

- [ ] Add `PUT` or `PATCH` to update teas
- [ ] Use `HTTPException` for correct error status codes
- [ ] Prevent duplicate tea IDs
- [ ] Connect SQLite for persistent data
- [ ] Write tests using FastAPI's `TestClient`
- [ ] Explore a simple frontend that calls the API

## 📝 GitHub Notes

A useful `.gitignore` includes:

```gitignore
venv/
.venv/
__pycache__/
*.py[cod]
.env
.env.*
!.env.example
.pytest_cache/
```

Commit source code, `README.md`, `requirements.txt`, and `.gitignore`. Do not upload virtual environments, cache files, or credentials.

---

## ✅ Final Takeaway

Through this project, I learned how to define REST API endpoints in Python, validate request bodies with Pydantic, run an HTTP server with Uvicorn, and test requests using Swagger UI. The most useful insight was understanding that **FastAPI automatically generates OpenAPI documentation and integrates Swagger UI**, so I can test a backend without first building a separate frontend.

**Repository:** https://github.com/kavya045586-hash/FASTAPI
