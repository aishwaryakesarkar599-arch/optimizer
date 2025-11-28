📦 Transportation Optimizer API

Linear Programming using PuLP + FastAPI
This project is a transportation optimization API built using FastAPI and PuLP.
It solves a classical transportation problem—deciding how much product each factory should ship to each region while minimizing total cost.

🚀 Features

✔ FastAPI backend
✔ Optimization using PuLP
✔ Fully JSON-based input/output
✔ Auto-generated docs via Swagger UI
✔ Test script included

🛠️ Installation
1️⃣ Create a virtual environment
python -m venv .venv

2️⃣ Activate
.venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ Run the API
uvicorn app:app --reload

API will start at:

📌 http://127.0.0.1:8000

📌 Docs: http://127.0.0.1:8000/docs