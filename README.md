# HNG 13 Backend Task: Profile & Cat Fact API 🐾

## Overview

This project implements a lightweight and efficient backend API using Python with the FastAPI framework. It serves dynamic user profile information and integrates with an external API to fetch interesting cat facts.

## Features

- **User Profile Service**: Provides configurable user details (email, name, stack).
- **External API Integration**: Seamlessly fetches and displays random cat facts from `catfact.ninja`.
- **Asynchronous Operations**: Utilizes `asyncio` and `httpx` for non-blocking HTTP requests.
- **CORS Configuration**: Fully configured to handle Cross-Origin Resource Sharing, allowing access from any origin.
- **Structured Logging**: Implements standard Python logging for better observability and debugging.

## Getting Started

### Installation

To get this project up and running locally, follow these steps:

1.  📥 **Clone the Repository**:

    ```bash
    git clone https://github.com/yourusername/hng13-backend-task.git # Replace with your actual repository URL
    cd hng13-backend-task
    ```

2.  🐍 **Create a Virtual Environment**:
    It's recommended to use a virtual environment to manage dependencies.

    ```bash
    python3 -m venv venv
    ```

3.  🚀 **Activate the Virtual Environment**:

    - **On macOS/Linux**:
      ```bash
      source venv/bin/activate
      ```
    - **On Windows**:
      ```bash
      .\venv\Scripts\activate
      ```

4.  📦 **Install Dependencies**:
    Install all required Python packages using pip.

    ```bash
    pip install fastapi uvicorn[standard] httpx
    ```

5.  ▶️ **Run the Application**:
    Start the FastAPI application using Uvicorn. The `--reload` flag enables live reloading during development.
    ```bash
    uvicorn index:app --reload
    ```
    The API will be accessible at `http://127.0.0.1:8000`.

### Environment Variables

The application requires the following environment variables to be set. You can set them directly in your shell or use a `.env` file (though not explicitly implemented with `python-dotenv` in the provided code, it's a common practice).

| Variable Name      | Example Value                | Description                                       |
| :----------------- | :--------------------------- | :------------------------------------------------ |
| `USER_EMAIL`       | `olaleyeobidiya@example.com` | Email address for the user profile.               |
| `USER_NAME`        | `Olaleye Obidiya`            | Name for the user profile.                        |
| `USER_STACK`       | `Python/FastAPI`             | Technical stack description for the user profile. |
| `CAT_FACT_API_URL` | `https://catfact.ninja/fact` | URL for the external cat fact API.                |
| `REQUEST_TIMEOUT`  | `10`                         | Timeout in seconds for external HTTP requests.    |

**Example of setting environment variables (for Linux/macOS):**

```bash
export USER_EMAIL="john.doe@example.com"
export USER_NAME="John Doe"
export USER_STACK="Python/FastAPI"
export CAT_FACT_API_URL="https://catfact.ninja/fact"
export REQUEST_TIMEOUT="10"
uvicorn index:app --reload
```

## API Documentation

### Base URL

The base URL for all API endpoints is `http://127.00.0.1:8000`.

### Endpoints

#### GET /

**Description**: Returns a welcome message and the current stage status of the project. This is a basic health check and introductory endpoint.

**Request**:
No request payload is required.

**Response**:
A JSON object containing a welcome message and status.

```json
{
  "message": "Welcome to HNG 13 Backend Task",
  "status": "Stage 0"
}
```

**Errors**:
No specific error conditions are handled or returned by this endpoint.

#### GET /me

**Description**: Retrieves the configured user profile information, including email, name, stack, and a dynamically fetched cat fact. The `timestamp` reflects when the request was processed.

**Request**:
No request payload is required.

**Response**:
A JSON object containing user details, a timestamp, and a cat fact.

```json
{
  "status": "success",
  "user": {
    "email": "olaleyeobidiya@gmail.com",
    "name": "Olaleye Obidiya",
    "stack": "Python/FastAPI"
  },
  "timestamp": "2023-10-27T10:30:00.000Z",
  "fact": "A group of cats is called a clowder."
}
```

**Errors**:

- `200 OK`: If the external `CAT_FACT_API_URL` is unreachable or returns an error, the `fact` field in the response will contain a default message: `"Come back later for a cat fact!"`. The API will still return a `200 OK` status for the `/me` endpoint as the primary user profile data is available.

## Usage

Once the server is running, you can interact with the API using tools like `curl` or by visiting the endpoints in your web browser.

1.  **Access the Root Endpoint**:
    Open your browser to `http://127.0.0.1:8000` or use `curl`:

    ```bash
    curl http://127.0.0.1:8000
    ```

    Expected output:

    ```json
    { "message": "Welcome to HNG 13 Backend Task", "status": "Stage 0" }
    ```

2.  **Retrieve User Profile and Cat Fact**:
    Open your browser to `http://127.0.0.1:8000/me` or use `curl`:
    ```bash
    curl http://127.0.0.1:8000/me
    ```
    Expected output (fact will vary):
    ```json
    {
      "status": "success",
      "user": {
        "email": "olaleyeobidiya@gmail.com",
        "name": "Olaleye Obidiya",
        "stack": "Python/FastAPI"
      },
      "timestamp": "2023-10-27T10:30:00.000Z",
      "fact": "A cat's brain is 90% similar to a human's – more than a dog's."
    }
    ```

## Technologies Used

| Technology | Description                                   | Link                                                  |
| :--------- | :-------------------------------------------- | :---------------------------------------------------- |
| Python     | Programming language                          | [python.org](https://www.python.org/)                 |
| FastAPI    | Modern, fast (high-performance) web framework | [fastapi.tiangolo.com](https://fastapi.tiangolo.com/) |
| Uvicorn    | ASGI server for Python web applications       | [www.uvicorn.org](https://www.uvicorn.org/)           |
| httpx      | A next generation HTTP client for Python      | [www.python-httpx.org](https://www.python-httpx.org/) |
| Git        | Distributed version control system            | [git-scm.com](https://git-scm.com/)                   |

## Author Info

**Olaleye Obidiya**
A passionate backend developer with expertise in Python and FastAPI, focused on building scalable and robust API solutions.

- **LinkedIn**: [Your LinkedIn Profile](https://www.linkedin.com/in/yourusername) _(Please replace with your actual LinkedIn profile link)_
- **X (Twitter)**: [Your X Profile](https://x.com/yourusername) _(Please replace with your actual X profile link)_

## Badges

[![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-0.24.0-darkgreen?style=for-the-badge&logo=uvicorn)](https://www.uvicorn.org/)
[![httpx](https://img.shields.io/badge/httpx-0.25.1-red?style=for-the-badge&logo=httpx)](https://www.python-httpx.org/)
