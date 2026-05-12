from datetime import datetime, timezone
from app import db


class Thought(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    automatic_thought = db.Column(db.Text, nullable=False)
    cognitive_distortions = db.Column(db.Text, nullable=True)
    rational_response = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def distortions_list(self):
        import json
        if self.cognitive_distortions:
            return json.loads(self.cognitive_distortions)
        return []

    def set_distortions(self, distortions):
        import json
        self.cognitive_distortions = json.dumps(distortions)
