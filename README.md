# Taskm

To-Do List web application using Python (Django) and Vue JS.

## Features

1. Admin dashboard
    Overall users and tasks count.
    Create own tasks, assign task, receive tasks.
    Update delete tasks, resign to user, update the status of tasks

2. User Dashboard
    Create own tasks, assign task, receive tasks.
    Update delete tasks, resign to user, update the status of tasks


## 📁 Project Structure

```
backend/
client/
```


# Project Setup

```
git clone https://github.com/iyappan04/taskm.git
```

## Project Requirements Version

```
node v20 or v22
python3.13
```

## Step 1: Backend Setup

```
cd backend
python3.13 -m venv .env
source .env/bin/activate
pip install -r requirements.txt
python manage.py makemigrations main 
python manage.py migrate
python manage.py runserver
```


## Step 2: Frontend Setup

```
cd client
yarn
yarn serve
```


## Final view to project.
frontend url: http://localhost:8080/
backend url: http://localhost:8000/


## Create admin user login

```
cd backend
python manage.py createsuperuser -> login with username and password on frontend.
```





