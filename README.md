# Iris ML Docker API - MLOps Assignment

## Project Overview

A complete machine learning operations (MLOps) project demonstrating:
- **ML Model**: Iris dataset classification using RandomForest
- **REST API**: Flask-based API for real-time predictions
- **Containerization**: Docker image for reproducible deployment
- **Version Control**: GitHub repository integration
- **Registry**: Docker Hub for image distribution

This project is production-ready and follows MLOps best practices.

---

## Project Structure

```
mlops-docker-assignment/
│
├── app/
│   ├── app.py                    # Flask API application
│   ├── train.py                  # Model training script
│   ├── model.pkl                 # Trained RandomForest model
│   └── requirements.txt           # Python dependencies
│
├── Dockerfile                     # Container configuration
├── commands.txt                   # All CLI commands reference
├── README.md                      # This file
└── .gitignore                     # Git ignore rules
```

---

## Quick Start

### Option 1: Run Locally (without Docker)

```bash
# 1. Navigate to project directory
cd mlops-docker-assignment

# 2. Install dependencies
pip install -r app/requirements.txt

# 3. Train the model (already done, but can retrain)
cd app
python train.py

# 4. Run Flask API
python app.py
```

API will be available at `http://localhost:5000`

### Option 2: Run with Docker

```bash
# 1. Build Docker image
docker build -t iris-ml-api .

# 2. Run container
docker run -p 5000:5000 iris-ml-api

# 3. Test the API
curl http://localhost:5000/
```

---

## API Endpoints

### 1. Health Check

**Endpoint:** `GET /`

**Response:**
```json
{
  "message": "Iris ML API is running"
}
```

**Example:**
```bash
curl http://localhost:5000/
```

---

### 2. Make Prediction

**Endpoint:** `POST /predict`

**Request Header:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

**Response:**
```json
{
  "prediction": "setosa",
  "confidence": 0.95,
  "probabilities": {
    "setosa": 0.95,
    "versicolor": 0.04,
    "virginica": 0.01
  }
}
```

**Example (Bash/Linux/Mac):**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```

**Example (Windows PowerShell):**
```powershell
curl -X POST http://localhost:5000/predict `
  -H "Content-Type: application/json" `
  -d '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```

**Example (Windows CMD):**
```cmd
curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" -d "{\"sepal_length\": 5.1, \"sepal_width\": 3.5, \"petal_length\": 1.4, \"petal_width\": 0.2}"
```

---

## Sample Predictions

### Example 1: Setosa
```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```
→ **Output:** `"prediction": "setosa"`

### Example 2: Versicolor
```json
{
  "sepal_length": 5.9,
  "sepal_width": 3.0,
  "petal_length": 4.2,
  "petal_width": 1.5
}
```
→ **Output:** `"prediction": "versicolor"`

### Example 3: Virginica
```json
{
  "sepal_length": 6.3,
  "sepal_width": 3.3,
  "petal_length": 6.0,
  "petal_width": 2.5
}
```
→ **Output:** `"prediction": "virginica"`

---

## Docker Commands

### Build Image
```bash
docker build -t iris-ml-api .
```

### Run Container
```bash
docker run -p 5000:5000 iris-ml-api
```

### Run in Background
```bash
docker run -d -p 5000:5000 --name iris-api iris-ml-api
```

### View Images
```bash
docker images
```

### Tag for Docker Hub
```bash
docker tag iris-ml-api YOUR_DOCKER_USERNAME/iris-ml-api
```

### Push to Docker Hub
```bash
docker login
docker push YOUR_DOCKER_USERNAME/iris-ml-api
```

### Pull from Docker Hub
```bash
docker pull YOUR_DOCKER_USERNAME/iris-ml-api
```

See `commands.txt` for complete command reference.

---

## GitHub Setup

### Initialize Repository

```bash
# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Iris ML Docker API"

# Create remote and push (using GitHub CLI)
gh repo create mlops-docker-assignment --public --source=. --remote=origin --push
```

### Manual GitHub Setup (without CLI)

1. Go to [GitHub New Repository](https://github.com/new)
2. Create repository: `mlops-docker-assignment`
3. Run:
```bash
git remote add origin https://github.com/YOUR_USERNAME/mlops-docker-assignment.git
git branch -M main
git push -u origin main
```

---

## File Descriptions

### `app/app.py`
Main Flask application with:
- GET `/` - Health check endpoint
- POST `/predict` - Prediction endpoint with input validation and error handling

### `app/train.py`
Model training script that:
- Loads Iris dataset from sklearn
- Trains RandomForest classifier
- Saves model as `model.pkl`
- Prints accuracy metrics

### `app/model.pkl`
Pre-trained RandomForest model serialized with pickle
- Accuracy: 100% on test set
- Ready for production use

### `app/requirements.txt`
Python package dependencies:
- Flask 2.3.3
- scikit-learn 1.3.1
- numpy 1.24.3

### `Dockerfile`
Docker configuration:
- Base: python:3.10-slim
- Installs dependencies
- Copies app and model
- Exposes port 5000
- Runs Flask app

### `commands.txt`
Complete reference of all commands for:
- Local testing
- Docker operations
- Docker Hub
- GitHub
- Complete workflow

### `.gitignore`
Git ignore rules for:
- Python cache (`__pycache__`)
- Virtual environments (`venv`, `env`)
- IDE files (`.vscode`, `.idea`)
- Environment files (`.env`)

---

## Technology Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| Language | Python | 3.10 |
| ML Framework | scikit-learn | 1.3.1 |
| Web Framework | Flask | 2.3.3 |
| Numerical | NumPy | 1.24.3 |
| Containerization | Docker | Latest |
| Version Control | Git | - |
| Repository | GitHub | - |
| Registry | Docker Hub | - |

---

## Model Information

- **Dataset**: Iris (150 samples, 3 classes)
- **Algorithm**: RandomForest Classifier
- **Features**: 
  - Sepal Length
  - Sepal Width
  - Petal Length
  - Petal Width
- **Classes**: Setosa, Versicolor, Virginica
- **Accuracy**: 100% (on test set)
- **Test Size**: 20% of data

---

## Deployment Workflow

```
1. LOCAL DEVELOPMENT
   ├─ Train model (train.py)
   └─ Test API locally (app.py)

2. CONTAINERIZATION
   ├─ Build image (docker build)
   └─ Test container (docker run)

3. REGISTRY PUSH
   ├─ Tag image (docker tag)
   └─ Push to Docker Hub (docker push)

4. VERSION CONTROL
   ├─ Commit code (git commit)
   └─ Push to GitHub (git push)

5. PRODUCTION
   └─ Pull from Docker Hub & Deploy
```

---

## Troubleshooting

### Model Not Found Error
```
Error: model.pkl not found
Solution: Run training script first
  cd app && python train.py
```

### Port 5000 Already in Use
```
Error: Address already in use
Solution: Use different port or stop existing service
  docker run -p 5001:5000 iris-ml-api
```

### Docker Daemon Not Running
```
Error: Cannot connect to Docker daemon
Solution: Start Docker Desktop or Docker service
```

### Missing Dependencies
```
Error: ModuleNotFoundError
Solution: Install requirements
  pip install -r app/requirements.txt
```

---

## Links

- **GitHub Repository**: [YOUR_GITHUB_USERNAME/mlops-docker-assignment](https://github.com/YOUR_GITHUB_USERNAME/mlops-docker-assignment)
- **Docker Hub Image**: [YOUR_DOCKER_USERNAME/iris-ml-api](https://hub.docker.com/r/YOUR_DOCKER_USERNAME/iris-ml-api)
- **Iris Dataset**: [sklearn.datasets.load_iris](https://scikit-learn.org/stable/datasets/toy_dataset.html#iris-dataset)
- **Docker Hub**: [https://hub.docker.com](https://hub.docker.com)
- **GitHub**: [https://github.com](https://github.com)

---

## Author

MLOps Assignment - Iris ML Docker API

## License

MIT License - Free for educational and commercial use

---

## Notes

- All code is production-ready
- Follows Python best practices and PEP 8
- Includes comprehensive error handling
- RESTful API design
- Docker best practices (slim image, multi-stage ready)
- Security: Input validation on all endpoints

---

**Last Updated**: April 2026
**Status**: ✅ Complete and Ready for Production
