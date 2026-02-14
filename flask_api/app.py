from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, Story, Page, Choice
from functools import wraps

API_KEY = "SUPER_SECRET_KEY"

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///stories.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

with app.app_context():
    db.create_all()

def require_api_key(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        key = request.headers.get("X-API-KEY")
        if key != API_KEY:
            return jsonify({"error": "Unauthorized"}), 401
        return f(*args, **kwargs)
    return decorated

@app.route("/stories")
def get_stories():
    status = request.args.get("status", "published")
    stories = Story.query.filter_by(status=status).all()
    return jsonify([{
        "id": s.id,
        "title": s.title,
        "description": s.description,
        "start_page_id": s.start_page_id
    } for s in stories])

@app.route("/stories/<int:story_id>/start")
def get_start(story_id):
    s = Story.query.get_or_404(story_id)
    return jsonify({"start_page_id": s.start_page_id})

@app.route("/pages/<int:page_id>")
def get_page(page_id):
    p = Page.query.get_or_404(page_id)
    choices = Choice.query.filter_by(page_id=p.id).all()
    return jsonify({
        "id": p.id,
        "text": p.text,
        "is_ending": p.is_ending,
        "ending_label": p.ending_label,
        "choices": [{"text": c.text, "next_page_id": c.next_page_id} for c in choices]
    })

@app.route("/stories", methods=["POST"])
@require_api_key
def create_story():
    data = request.json
    s = Story(
        title=data["title"],
        description=data["description"],
        owner_id=data.get("owner_id")
    )
    db.session.add(s)
    db.session.commit()
    return jsonify({"id": s.id})

if __name__ == "__main__":
    app.run(debug=True)
