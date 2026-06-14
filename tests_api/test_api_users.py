import requests

def test_get_users():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    assert response.status_code == 200

    users = response.json()
    assert len(users) == 10
    assert users[0]["name"] == "Leanne Graham"

def test_create_user():
    payload = {"name": "Alexandr", "job":"QA Automation"}
    response = requests.post(
        "https://jsonplaceholder.typicode.com/users",
        json=payload
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Alexandr"