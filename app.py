from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

def analyze_mouse(movements):
    if len(movements) < 5:
        return False  # Too few movements → likely bot

    speeds = []
    angles = []

    for i in range(1, len(movements)):
        dx = movements[i]['x'] - movements[i-1]['x']
        dy = movements[i]['y'] - movements[i-1]['y']
        dt = (movements[i]['t'] - movements[i-1]['t']) / 1000
        if dt == 0:
            continue
        speed = math.sqrt(dx**2 + dy**2) / dt
        speeds.append(speed)
        angle = math.atan2(dy, dx)
        angles.append(angle)

    if len(speeds) < 2:
        return False

    avg_speed = sum(speeds)/len(speeds)
    speed_variance = sum((s-avg_speed)**2 for s in speeds)/len(speeds)
    total_curve = sum(abs(angles[i]-angles[i-1]) for i in range(1,len(angles)))

    if speed_variance > 50 and total_curve > 1.0:
        return True
    return False

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    movements = data.get("movements", [])
    is_human = analyze_mouse(movements)
    return jsonify({"human": is_human})

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

