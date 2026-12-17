## Running the Project with Docker

This project includes a Docker setup for easy environment management and reproducibility. The provided `Dockerfile` uses Python 3.13-slim and installs all dependencies from `requirments.txt` in a virtual environment. All necessary code, configuration, and resource files are included in the image.

### Build and Run Instructions

1. **Build the Docker image and start the service:**
   ```bash
   docker compose up --build
   ```
   This will build the image using the provided `Dockerfile` and start the application using `run.py`.

2. **Service Details:**
   - The service runs as a non-root user for improved security.
   - No ports are exposed by default, as the application does not require external access.
   - No environment variables are required for basic operation. If you add a `.env` file, uncomment the `env_file` line in `docker-compose.yml`.
   - No volumes or external dependencies are configured; all required files are included in the image.

3. **Custom Configuration:**
   - All configuration files are located in the `config/` and `configs/` directories and are copied into the container at build time.
   - Video resources are included in the `res/` directory.

4. **Default Command:**
   - The container runs `python run.py` by default. You can override this by modifying the `CMD` in the `Dockerfile` or the `command` in `docker-compose.yml` if needed.

---

*For further customization, such as adding environment variables or exposing ports, update the `docker-compose.yml` and `Dockerfile` as appropriate for your use case.*