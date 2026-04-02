from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_risk(sleep, water, screen, mood):
    score = 0

    if sleep < 5:
        score += 3
    elif sleep < 7:
        score += 2

    if water < 2:
        score += 2

    if screen > 8:
        score += 3
    elif screen > 5:
        score += 2

    if mood in ["stressed", "anxious", "sad", "angry"]:
        score += 3
    elif mood in ["tired", "bored", "okay"]:
        score += 1

    if score >= 7:
        return "High Risk", score
    elif score >= 4:
        return "Medium Risk", score
    else:
        return "Low Risk", score


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    chart_data = None

    if request.method == 'POST':
        sleep = float(request.form.get('sleep', 0))
        water = float(request.form.get('water', 0))
        screen = float(request.form.get('screen', 0))
        mood = request.form.get('mood', 'okay')

        risk, score = calculate_risk(sleep, water, screen, mood)

        result = {"risk": risk, "score": score}
        chart_data = {
            "sleep": sleep,
            "water": water,
            "screen": screen,
            "score": score
        }

    return render_template('index.html', result=result, chart_data=chart_data)


if __name__ == '__main__':
    app.run(debug=True)