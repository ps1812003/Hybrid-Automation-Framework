import requests

def get_users_api():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    return response