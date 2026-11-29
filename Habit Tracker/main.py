import requests
import datetime as dt

USERNAME = "solo-accel"
TOKEN = "h1oih4kh4il124li124k12iu"
pixela_endpoint = " https://pixe.la/v1/users"
GRAPH_ID = "mygraph1"

user_parameters = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

# user = requests.post(url=pixela_endpoint, json=user_parameters)
# print(user.text)

graphs_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_parameters = {
    "id": GRAPH_ID,
    "name": "Walking Graph",
    "unit": "Km",
    "type": "float",
    "color": "momiji",
}

headers = {
    "X-USER-TOKEN": TOKEN,
}

# graph = requests.post(url=graphs_endpoint, json=graph_parameters, headers=headers)
# print(graph.text)

pixel_post_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"

today = dt.datetime.now()
# DATE = today.strftime("%Y%m%d")

pixel_post_parameters = {
    "date": today.strftime("%Y%m%d"),
    "quantity": "13.55",
}

pixel_post = requests.post(url=pixel_post_endpoint, json=pixel_post_parameters, headers=headers)
print(pixel_post.text)

# pixel_put_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{DATE}"
# pixel_put_parameters = {
#     "quantity": "14.85",
# }
#
# pixel_put = requests.put(url=pixel_put_endpoint, json=pixel_put_parameters, headers=headers)
# print(pixel_put.text)

# pixel_delete_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{DATE}"

# pixel_delete = requests.delete(url=pixel_delete_endpoint, headers=headers)
# print(pixel_delete.text)