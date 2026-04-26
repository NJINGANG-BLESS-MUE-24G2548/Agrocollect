from flask import Flask, render_template, request, jsonify
import json, os, uuid
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "data/reponses.json"
os.makedirs("data", exist_ok=True)

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except:
            return []

def save_data(records):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/formulaire")
def formulaire():
    return render_template("formulaire.html")

@app.route("/soumettre", methods=["POST"])
def soumettre():
    data = request.get_json()
    champs = ["nom", "prenom", "email", "region", "type_activite"]
    for champ in champs:
        if not data.get(champ):
            return jsonify({"success": False, "message": "Champ manquant"}), 400
    record = {
        "id":          str(uuid.uuid4())[:8].upper(),
        "date":        datetime.now().strftime("%Y-%m-%d %H:%M"),
        "nom":         data["nom"],
        "prenom":      data["prenom"],
        "email":       data["email"],
        "region":      data["region"],
        "activite":    data["type_activite"],
        "superficie":  data.get("superficie", ""),
        "animaux":     data.get("animaux", ""),
        "problemes":   ", ".join(data.get("problemes", [])),
        "commentaire": data.get("commentaire", "")
    }
    records = load_data()
    records.append(record)
    save_data(records)
    return jsonify({"success": True, "id": record["id"]})

@app.route("/dashboard")
def dashboard():
    records = load_data()
    regions = {}
    activites = {}
    for r in records:
        reg = r.get("region", "Inconnu")
        act = r.get("activite", "Inconnu")
        regions[reg] = regions.get(reg, 0) + 1
        activites[act] = activites.get(act, 0) + 1
    return render_template("dashboard.html",
                           total=len(records),
                           records=records,
                           regions=regions,
                           activites=activites)

@app.route("/api/stats")
def stats():
    records = load_data()
    return jsonify({"total": len(records), "data": records})

if __name__ == "__main__":
    app.run(debug=True, port=5000)