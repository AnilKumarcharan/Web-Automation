'''
import requests

#GET - read user
def test_get_user():
#send GET request    
    response = requests.get("https://jsonplaceholder.typicode.com/users/1")
#check status_code == 200     
    assert response.status_code == 200
#check data
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"
#print name    
    print("API TEST PASSED - USER IS:", data["name"])


#POST- create new user
def test_post_user():
    payload = {"name":"User",
            "username":"test123",
            "email":"test@test.com"}
    
    response = requests.post("https://jsonplaceholder.typicode.com/users",json=payload)
    assert response.status_code == 201

    print("POST TEST PASSED -NEW ID:",response.json()["id"])


#PUT - update the user
def test_update_user():
    payload = {"name":"Updated Name",
            "username":"updated123"}

    response = requests.put("https://jsonplaceholder.typicode.com/users/1",json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["name"] == "Updated Name"

    print("PUT TEST PASSED -USER IS:",data["name"])


#DELETE - delete user
def test_delete_user():
    response = requests.delete("https://jsonplaceholder.typicode.com/users/1")
    assert response.status_code == 200
    print("DELETE TEST PASSED")    

'''
'''
import requests

class APIClient:
    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"

    def get_user(self, user_id):
        return requests.get(f"{self.base_url}/users/{user_id}",timeout =10)

    def create_user(self, data):
        return requests.post(f"{self.base_url}/users", json=data ,timeout=10)

    def update_user(self, user_id, data):
        return requests.put(f"{self.base_url}/users/{user_id}", json=data,timeout=10)

    def delete_user(self, user_id):
        return requests.delete(f"{self.base_url}/users/{user_id}",timeout=10)
'''

'''
#update test_api.py:
import requests
from api_client import APIClient

client = APIClient()

def test_get_user_with_client():
    response = client.get_user(1)
    assert response.status_code == 200
    assert response.json()["id"] == 1
    print("CLIENT TEST PASSED")
'''



