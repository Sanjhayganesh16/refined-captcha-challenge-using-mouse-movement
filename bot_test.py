import requests
import time

# Generate synthetic straight-line bot movement
movements = []
x_start, y_start = 0, 0
x_end, y_end = 600, 350
steps = 5  # few steps → likely detected as bot
start_time = int(time.time() * 1000)

for i in range(steps):
    t = int(time.time() * 1000) - start_time
    x = x_start + (x_end - x_start) * i / (steps - 1)
    y = y_start + (y_end - y_start) * i / (steps - 1)
    movements.append({"x": x, "y": y, "t": t})
    time.sleep(0.05)  # constant small delay → bot-like

# Send to Flask server
url = "http://127.0.0.1:5000/submit"
response = requests.post(url, json={"movements": movements})

print(response.json())
