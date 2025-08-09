from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    button_discord = False
    button_db = False
    if request.method == "POST":
        if "button_discord" in request.form:
            button_discord = True
        if "button_db" in request.form:
            button_db = True
    return render_template(
        "index.html",
        button_discord=button_discord,
        button_db=button_db
    )
if __name__ == "__main__":
    app.run(debug=True)
