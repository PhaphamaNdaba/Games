from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json, os
from intents import detect_intent, intent_reply
from datastore import SessionLocal, init_db, Booking, AgentMessage
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import text as sql_text

app = Flask(__name__)
CORS(app)

# Load menu into memory
MENU = {}
MENU_PATH = os.path.join(os.path.dirname(__file__), "data", "menu.json")
if os.path.exists(MENU_PATH):
    with open(MENU_PATH, "r", encoding="utf-8") as f:
        MENU = json.load(f)

# Init DB
init_db()

@app.route("/")
def welcome():
    return render_template("welcome.html")

@app.route("/chat")
def chat_page():  
    return render_template("index.html")

@app.get("/api/menu")
def get_menu():
    return jsonify(MENU)

@app.post("/api/chat")
def chat():
    data = request.get_json(force=True, silent=True) or {}
    message = data.get("message", "")
    intent, conf = detect_intent(message)

    # Lightweight router
    reply = intent_reply(intent)
    return jsonify({
        "intent": intent,
        "confidence": conf,
        "reply": reply
    })

@app.post("/api/book")
def create_booking():
    data = request.get_json(force=True, silent=True) or {}
    required = ["name", "phone", "date", "time", "guests"]
    missing = [k for k in required if not data.get(k)]
    if missing:
        return jsonify({"ok": False, "error": f"Missing fields: {', '.join(missing)}"}), 400

    # Parse date and time
    try:
        date_obj = datetime.strptime(data["date"], "%Y-%m-%d").date()
        time_obj = datetime.strptime(data["time"], "%H:%M").time()
        guests = int(data["guests"])
    except Exception as e:
        return jsonify({"ok": False, "error": "Invalid date/time/guests format"}), 400

    session = SessionLocal()
    try:
        booking = Booking(
            name=data["name"].strip(),
            phone=data["phone"].strip(),
            date=date_obj,
            time=time_obj,
            guests=guests,
            notes=(data.get("notes") or "").strip()
        )
        session.add(booking)
        session.commit()
        return jsonify({
            "ok": True,
            "message": "Booking confirmed!",
            "booking_id": booking.id
        })
    except SQLAlchemyError as e:
        session.rollback()
        return jsonify({"ok": False, "error": "Database error"}), 500
    finally:
        session.close()

@app.post("/api/handoff")
def handoff():
    data = request.get_json(force=True, silent=True) or {}
    required = ["name", "phone", "message"]
    missing = [k for k in required if not data.get(k)]
    if missing:
        return jsonify({"ok": False, "error": f"Missing fields: {', '.join(missing)}"}), 400

    session = SessionLocal()
    try:
        agent_msg = AgentMessage(
            name=data["name"].strip(),
            phone=data["phone"].strip(),
            topic=(data.get("topic") or "").strip(),
            message=(data.get("message") or "").strip(),
            status="open"
        )
        session.add(agent_msg)
        session.commit()
        return jsonify({"ok": True, "message": "An agent will reach out shortly.", "ticket_id": agent_msg.id})
    except SQLAlchemyError:
        session.rollback()
        return jsonify({"ok": False, "error": "Database error"}), 500
    finally:
        session.close()

# Simple demo endpoint to view agent inbox (for portfolio demo). In production, protect this.
@app.get("/api/agent/inbox")
def agent_inbox():
    session = SessionLocal()
    try:
        rows = session.query(AgentMessage).order_by(AgentMessage.created_at.desc()).all()
        inbox = [
            {
                "id": r.id,
                "name": r.name,
                "phone": r.phone,
                "topic": r.topic,
                "message": r.message,
                "status": r.status,
                "created_at": r.created_at.isoformat() + "Z"
            } for r in rows
        ]
        return jsonify({"ok": True, "inbox": inbox})
    finally:
        session.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)