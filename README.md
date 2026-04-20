# 💬 Real-Time Chat App (Django + WebSocket)

## 🚀 Overview

Simple real-time chat application using:

* Django + DRF
* Django Channels (WebSocket)
* PostgreSQL

---

## ⚙️ Setup

```bash
git clone <repo-url>
cd project-folder

python -m venv myvenv
myvenv\Scripts\activate

pip install -r requirements.txt
```

---

## 🔑 `.env` File

```env
DEBUG=True
SECRET_KEY=your-secret-key

DB_NAME=chatdb
DB_USER=postgres
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
```

---

## 🗄️ Run Project

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

---

## 🔌 WebSocket URL

```bash
ws://127.0.0.1:8000/ws/chat/<room_name>/
```

👉 Example:

```bash
ws://127.0.0.1:8000/ws/chat/room1/
```

---

## 🧪 Test (Postman)

Send:

```json
{
  "message": "Hello",
  "user": "Aniket"
}
```

---

## 🔥 Features

* Real-time chat
* Multi-room support
* PostgreSQL storage

---

## 👨‍💻 Author

Aniket Gupta
