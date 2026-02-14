# emp_Django_GraphQL

![Python](https://img.shields.io/badge/Python-3.x-blue)
![MongoDB](https://img.shields.io/badge/Database-MongoDB-green)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## Project Overview 📖

> This is a **Django** practice project following **GraphQL **style. 

## Prerequisites 📦

Make sure your system has the following installed:

- Python >= 3.8
- Other dependencies are managed via `requirements.txt`

## How to run 🚀

1. **Clone the repository**

   ```bash
   git clone https://github.com/SimpleJerry/emp_Django_GraphQL.git
   cd emp_Django_GraphQL
   ```

2. **Create a virtual environment and install dependencies**

   ```
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Docker**

   MongoDB：

   ```
   docker run -d --name mongodb -p 27017:27017 -v mongo-data:/data/db -e MONGO_INITDB_ROOT_USERNAME=<your_username> -e MONGO_INITDB_ROOT_PASSWORD=<your_username> mongo:7
   ```

   PostgreSQL：

   ```
   docker run -d --name postgres-db -e POSTGRES_USER=<your_username> -e POSTGRES_PASSWORD=<your_password> -e POSTGRES_DB=mydb -p 5432:5432 -v postgres_data:/var/lib/postgresql/data postgres:16
   ```

   - Replace the <your_username> and <your_password> with your own.

4. **Database Settings**

   **config/__init__.py(if you use MongoDB)**

   ```
   connect(
       db=os.getenv("DB_NAME"),
       username=os.getenv("DB_USER"),
       password=os.getenv("DB_PASSWORD"),
       host=os.getenv("DB_HOST"),
       port=27017,
       authentication_source="admin"
   )
   ```

   **settings.py (if you use PostgreSQL)**

   ```
   # setting.py
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'mydb',
           'USER': '<your_username>',
           'PASSWORD': '<your_password>',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

5. **.env file**

   ```
   DB_NAME=mydb
   DB_USER=<your_username>
   DB_PASSWORD=<your_password>
   DB_HOST=localhost
   ```

   - Replace the <your_username> and <your_password> with your own.

6. **Migrate (if you use PostgreSQL)**

   ```
   ## If you didn't make migration, run the command below first.
   
   # python manage.py makemigrations
   
   python manage.py migrate
   ```

7. **Run the project**

   ```
   python manage.py runserver
   ```

8. **Create a superuser (Optional)**

   ```
   python manage.py createsuperuser
   ```

9. **Check the API (Optional)**

   ```
   python manage.py show_urls
   ```

​	
