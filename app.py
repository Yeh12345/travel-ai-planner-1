from flask import Flask, render_template, request
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = OpenAI()

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        city = request.form["city"]
        days = request.form["days"]

        prompt = f"帮我规划一个{city}{days}天旅行，详细一点"

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

    return render_template("index.html", result=result)

@app.route("/compare")
def compare():
    return render_template("compare.html")

if __name__ == "__main__":
    app.run(debug=True)
