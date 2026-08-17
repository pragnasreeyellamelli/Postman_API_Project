import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

data = response.json()

df = pd.json_normalize(data)

df.to_csv("users.csv", index=False)

print("CSV file created successfully!")