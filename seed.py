"""Fills the database with demo data.  Run:  python seed.py
Every demo user has the password  eventnest123
"""
from datetime import date, timedelta

from app import create_app, db
from app.models import FUNDED, RESERVED, Contribution, Event, Gift, User

PASSWORD = "eventnest123"


def make_user(name, email):
    u = User(name=name, email=email)
    u.set_password(PASSWORD)
    db.session.add(u)
    return u


def seed():
    db.drop_all()
    db.create_all()

    meera = make_user("Meera Rao", "meera@example.com")
    karthik = make_user("Karthik Gowda", "karthik@example.com")
    divya = make_user("Divya Shenoy", "divya@example.com")
    arjun = make_user("Arjun Patil", "arjun@example.com")
    db.session.flush()

    today = date.today()

    wedding = Event(
        title="Meera & Karthik's Wedding", event_type="Wedding",
        date=today + timedelta(days=45), location="Tumakuru",
        description="We are moving into a rented flat after the wedding, so most of what "
                    "we need is for the kitchen and bedroom. Your blessings matter most!",
        created_by=meera.id)
    housewarming = Event(
        title="Griha Pravesh - Shenoy Residence", event_type="House Warming",
        date=today + timedelta(days=20), location="Bengaluru",
        description="Small family function. We already have furniture, so please check the list.",
        created_by=divya.id)
    baby = Event(
        title="Baby Shower for Ananya", event_type="Baby Shower",
        date=today + timedelta(days=70), location="Mysuru",
        description="", created_by=karthik.id)
    birthday = Event(
        title="Arjun turns 25", event_type="Birthday",
        date=today + timedelta(days=9), location="Hubballi",
        description="Mostly interested in things for my new desk setup.",
        created_by=arjun.id)
    db.session.add_all([wedding, housewarming, baby, birthday])
    db.session.flush()

    def gift(event, name, price, priority):
        g = Gift(event_id=event.id, gift_name=name, estimated_price=price, priority=priority)
        db.session.add(g)
        db.session.flush()
        return g

    # wedding
    fridge = gift(wedding, "Double-door refrigerator", 28000, "High")
    gift(wedding, "Pressure cooker (5 L)", 2200, "High")
    mixer = gift(wedding, "Mixer grinder", 3500, "Medium")
    gift(wedding, "Bedsheet set (3 pairs)", 2400, "Medium")
    gift(wedding, "Dinner set", 4500, "Low")
    washer = gift(wedding, "Front-load washing machine", 32000, "High")

    # housewarming
    gift(housewarming, "Water purifier", 12000, "High")
    gift(housewarming, "Wall clock", 1200, "Low")
    gift(housewarming, "Pooja essentials set", 1800, "Medium")
    gift(housewarming, "Indoor plants (set of 4)", 1500, "Medium")

    # baby shower
    gift(baby, "Baby stroller", 9000, "High")
    gift(baby, "Baby monitor", 5500, "Medium")
    gift(baby, "Cotton swaddle wraps", 1200, "Low")

    # birthday
    gift(birthday, "Mechanical keyboard", 6000, "Medium")
    gift(birthday, "Monitor stand", 2500, "Low")

    # a few reservations and contributions so the dashboard isn't empty
    mixer.status, mixer.reserved_by = RESERVED, divya.id

    for user, amt in [(divya, 8000), (arjun, 6000), (karthik, 4000)]:
        db.session.add(Contribution(gift_id=fridge.id, user_id=user.id, amount=amt))
    for user, amt in [(divya, 20000), (arjun, 12000)]:
        db.session.add(Contribution(gift_id=washer.id, user_id=user.id, amount=amt))
    washer.status = FUNDED

    db.session.commit()
    print("Seeded 4 users, 4 events. Password for all users:", PASSWORD)


if __name__ == "__main__":
    with create_app().app_context():
        seed()
