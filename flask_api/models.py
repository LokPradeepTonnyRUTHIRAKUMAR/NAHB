from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Story(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default="draft")
    start_page_id = db.Column(db.Integer, nullable=True)
    owner_id = db.Column(db.Integer, nullable=True)

class Page(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    story_id = db.Column(db.Integer, db.ForeignKey('story.id'))
    text = db.Column(db.Text)
    is_ending = db.Column(db.Boolean, default=False)
    ending_label = db.Column(db.String(200), nullable=True)

class Choice(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    page_id = db.Column(db.Integer, db.ForeignKey('page.id'))
    text = db.Column(db.String(200))
    next_page_id = db.Column(db.Integer)
