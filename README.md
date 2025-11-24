# CSS Interview Project

## Project dependencies:
- Python 3.13
- Docker
- Docker Compose
- Make

## Setup Instructions
1. Clone the repository to your local machine.
2. Navigate to the project directory.
3. With python installed, install the dependency management tool:
   ```bash
   pip install uv
4. Install the project dependencies:
   ```bash
   uv sync
   ```

## Running the Application
Create a `.env` file in the project root directory with the following content:
```env
USER_ITEMS_API_BASE_URL=http://user-items-api:8000
RESTAURANT_MENU_API_BASE_URL=http://restaurant-menu-api:8000
MAX_TIMEOUT=60
```

To build and run the application using Docker Compose, execute the following command:
```bash
make build
make run
```
This will build the Docker images and start the application.

To access the application, open your web browser and navigate to `http://localhost:8001/docs`.

## Stop the Application
To stop the application, run the following command:
```bash
make stop
```

## Running Tests
To run the test suite, use the following command:
```bash
make test-integration
```
