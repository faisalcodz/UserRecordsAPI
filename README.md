# User Records API

## About

This is a simple User Records API made with Flask and MongoDB. It can add, show, update and delete user records.

## Tools Used

- Python
- Flask
- MongoDB
- PyMongo
- Postman

## What it  acctually can do

- Add a user
- Show all users
- Show one user by ID
- Update a user
- Delete a user

## How to Run

1. Open the project folder.
2. Activate the virtual environment.
3. Install the packages.

```bash
pip install -r requirements.txt
```

4. Make sure MongoDB is running.
5. Run the project.

```bash
python app.py
```

The server will start on:

```text
http://127.0.0.1:5000
```

## API

| Method | URL | Work |
|--------|-----|------|
| GET | / | Home Page |
| POST | /users | Add User |
| GET | /users | Show All Users |
| GET | /users/<id> | Show One User |
| PUT | /users/<id> | Update User |
| DELETE | /users/<id> | Delete User |

## Example User

```json
{
    "name": "Ali",
    "email": "ali@gmail.com",
    "age": 21
}
```

## Notes

- MongoDB should be running before starting the project.
- Use Postman to test the API.
- Invalid IDs return an error message.

## Author

Mian Faisal
