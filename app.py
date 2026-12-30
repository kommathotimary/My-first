from flask import Flask, render_template, request, redirect, session, url_for
import os, pickle

app = Flask(__name__)
app.secret_key = "marygrace123"

users = {"admin": "admin123"}  # demo login

model = None
if os.path.exists("model.pkl"):
    model = pickle.load(open("model.pkl","rb"))

@app.route("/")
def index():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]; p = request.form["password"]
        if users.get(u) == p:
            session["user"] = u
            return redirect(url_for("home"))
        return render_template("login.html", error="Wrong username or password")
    return render_template("login.html")

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        users[request.form["username"]] = request.form["password"]
        return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/home")
def home():
    if "user" not in session: return redirect(url_for("login"))
    return render_template("home.html", user=session["user"])

@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session: return redirect(url_for("login"))
    age = float(request.form["age"])
    escore = float(request.form["escore"]); nscore = float(request.form["nscore"])
    oscore = float(request.form["oscore"]); ascore = float(request.form["ascore"])
    cscore = float(request.form["cscore"]); ss = float(request.form["ss"])
    impulsive = 1 if request.form["impulsive"]=="Yes" else 0

    if model:
        features = [[age, escore, nscore, oscore, ascore, cscore, impulsive, ss]]
        pred = model.predict(features)[0]
        prob = model.predict_proba(features)[0][1] if hasattr(model,"predict_proba") else 0.78
    else:
        # Demo logic - model.pkl vachaka idhi automatic ga maaruthundi
        score = (escore*0.2 + ss*0.3 + impulsive*0.3 + oscore*0.1 - cscore*0.1)
        prob = max(0.05, min(0.95, 0.5 + score/10))
        pred = 1 if prob > 0.5 else 0

    return render_template("result.html", pred=int(pred), confidence=round(prob*100))

@app.route("/dashboard")
def dashboard():
    if "user" not in session: return redirect(url_for("login"))
    return render_template("dashboard.html", user=session["user"])

@app.route("/logout")
def logout():
    session.clear(); return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)