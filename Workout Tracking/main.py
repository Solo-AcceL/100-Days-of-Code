import requests
import datetime as dt

nutritionix_app_id = "55c3b32b"
nutritionix_api_key = "0dda58a5af4c6752f56ef8fdf28ced2e"
nutritionix_endpoint = "https://trackapi.nutritionix.com/v2/natural/exercise"

headers = {
    "x-app-id": nutritionix_app_id,
    "x-app-key": nutritionix_api_key,
}
nutritionix_parameters = {
    "query": input("What Exercises you did today how long? "),
    "gender": "Male",
    "weight_kg": 78,
    "height_cm": 177.8,
    "age": 21,
}

today = dt.datetime.now()
DATE = today.date().strftime("%x")
TIME = today.time().strftime("%X")

nutritionix_exercise = requests.post(url=nutritionix_endpoint, json=nutritionix_parameters, headers=headers)
result = nutritionix_exercise.json()

for exercise in result["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": DATE,
            "time": TIME,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

sheety_headers = {"Authorization": "Bearer yousonofagun"}

sheety_endpoint = "https://api.sheety.co/5f0af096990400e78d88574841f54911/workoutTracking/workouts"

sheety_post = requests.post(url=sheety_endpoint, json=sheet_inputs, headers=sheety_headers)
print(sheety_post.text)