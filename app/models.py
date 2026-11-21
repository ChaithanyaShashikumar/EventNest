from datetime import date, datetime

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from . import db, login_manager

EVENT_TYPES = ["Wedding", "House Warming", "Baby Shower",
               "Naming Ceremony", "Birthday", "Anniversary", "Other"]
PRIORITIES = ["High", "Medium", "Low"]
PRIORITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}

PENDING = "pending"
RESERVED = "reserved"
FUNDED = "funded"


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password = db.Column(db.String(255), nullable=False)  # stores the hash

    events = db.relationship("Event", backref="owner", lazy=True)

    def set_password(self, raw):
        self.password = generate_password_hash(raw)

    def check_password(self, raw):
        return check_password_hash(self.password, raw)

    @property
    def first_name(self):
        return self.name.split()[0]


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    event_type = db.Column(db.String(40), nullable=False)
    date = db.Column(db.Date, nullable=False)
    location = db.Column(db.String(160), nullable=False)
    description = db.Column(db.Text, default="")
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    gifts = db.relationship("Gift", backref="event", lazy=True,
                            cascade="all, delete-orphan")

    @property
    def sorted_gifts(self):
        return sorted(self.gifts, key=lambda g: (PRIORITY_ORDER.get(g.priority, 1), g.id))

    @property
    def days_left(self):
        return (self.date - date.today()).days

    @property
    def stats(self):
        total = len(self.gifts)
        reserved = sum(1 for g in self.gifts if g.status in (RESERVED, FUNDED))
        return {
            "total": total,
            "reserved": reserved,
            "pending": total - reserved,
            "total_value": sum(g.estimated_price for g in self.gifts),
            "raised": sum(g.raised for g in self.gifts),
            "percent": int(reserved / total * 100) if total else 0,
        }


class Gift(db.Model):
    __tablename__ = "gifts"

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("events.id"), nullable=False)
    gift_name = db.Column(db.String(120), nullable=False)
    estimated_price = db.Column(db.Float, nullable=False, default=0)
    priority = db.Column(db.String(10), nullable=False, default="Medium")
    status = db.Column(db.String(10), nullable=False, default=PENDING)
    # extra column (not in the original schema) so we know who reserved it
    reserved_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    reserver = db.relationship("User", foreign_keys=[reserved_by])
    contributions = db.relationship("Contribution", backref="gift", lazy=True,
                                    cascade="all, delete-orphan")

    @property
    def raised(self):
        return sum(c.amount for c in self.contributions)

    @property
    def remaining(self):
        return max(self.estimated_price - self.raised, 0)

    @property
    def percent(self):
        if self.status == FUNDED:
            return 100
        if self.estimated_price <= 0:
            return 0
        return min(int(self.raised / self.estimated_price * 100), 100)

    @property
    def is_open(self):
        return self.status == PENDING


class Contribution(db.Model):
    __tablename__ = "contributions"

    id = db.Column(db.Integer, primary_key=True)
    gift_id = db.Column(db.Integer, db.ForeignKey("gifts.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User")
