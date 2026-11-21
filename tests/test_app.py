import pytest

from app import create_app, db
from app.models import Contribution, Event, Gift, User


@pytest.fixture()
def app():
    app = create_app("config.TestConfig")
    with app.app_context():
        db.drop_all()
        db.create_all()
        yield app
        db.session.remove()


@pytest.fixture()
def client(app):
    return app.test_client()


def fresh(model, pk):
    """Reload from the DB - the test session can hold stale copies of rows
    that the app changed during a request."""
    db.session.expire_all()
    return db.session.get(model, pk)


def register(client, name, email, password="secret12"):
    return client.post("/register", data={"name": name, "email": email, "password": password},
                       follow_redirects=True)


def login(client, email, password="secret12"):
    return client.post("/login", data={"email": email, "password": password},
                       follow_redirects=True)


def make_event_with_gift(client, price="10000"):
    """Organiser registers, creates an event and one gift. Returns (event_id, gift_id)."""
    register(client, "Org Aniser", "org@example.com")
    client.post("/events/new", data={
        "title": "Test Wedding", "event_type": "Wedding", "date": "2030-01-15",
        "location": "Tumakuru", "description": "hello"})
    ev = Event.query.first()
    client.post(f"/events/{ev.id}/gifts/new", data={
        "gift_name": "Fridge", "estimated_price": price, "priority": "High"})
    client.post("/logout")
    return ev.id, Gift.query.first().id


# ---------- auth ----------

def test_register_and_login(client):
    res = register(client, "Asha K", "asha@example.com")
    assert b"Welcome to EventNest" in res.data
    assert User.query.count() == 1
    # password must not be stored in plain text
    assert User.query.first().password != "secret12"


def test_duplicate_email_rejected(client):
    register(client, "Asha K", "asha@example.com")
    client.post("/logout")
    res = register(client, "Someone Else", "asha@example.com")
    assert User.query.count() == 1
    assert b"already exists" in res.data


def test_wrong_password(client):
    register(client, "Asha K", "asha@example.com")
    client.post("/logout")
    res = client.post("/login", data={"email": "asha@example.com", "password": "nope"})
    assert res.status_code == 401


def test_dashboard_requires_login(client):
    res = client.get("/dashboard")
    assert res.status_code == 302 and "/login" in res.location


# ---------- events ----------

def test_create_event_validation(client):
    register(client, "Asha K", "asha@example.com")
    res = client.post("/events/new", data={"title": "", "event_type": "Wedding",
                                           "date": "2030-01-01", "location": "X"})
    assert res.status_code == 400
    assert Event.query.count() == 0


def test_only_owner_can_edit_or_delete(client):
    event_id, _ = make_event_with_gift(client)
    register(client, "Guest One", "guest@example.com")
    assert client.get(f"/events/{event_id}/edit").status_code == 403
    assert client.post(f"/events/{event_id}/delete").status_code == 403
    assert Event.query.count() == 1


def test_delete_event_removes_gifts(client):
    event_id, _ = make_event_with_gift(client)
    login(client, "org@example.com")
    client.post(f"/events/{event_id}/delete")
    assert Event.query.count() == 0
    assert Gift.query.count() == 0


# ---------- reservations ----------

def test_reserve_blocks_second_guest(client):
    _, gift_id = make_event_with_gift(client)
    register(client, "Guest One", "g1@example.com")
    client.post(f"/gifts/{gift_id}/reserve")
    assert fresh(Gift, gift_id).status == "reserved"
    client.post("/logout")

    register(client, "Guest Two", "g2@example.com")
    res = client.post(f"/gifts/{gift_id}/reserve", follow_redirects=True)
    assert b"no longer available" in res.data
    assert fresh(Gift, gift_id).reserver.email == "g1@example.com"


def test_owner_cannot_reserve_own_gift(client):
    _, gift_id = make_event_with_gift(client)
    login(client, "org@example.com")
    client.post(f"/gifts/{gift_id}/reserve")
    assert fresh(Gift, gift_id).status == "pending"


# ---------- contributions ----------

def test_contributions_fill_progress_and_fund_gift(client):
    _, gift_id = make_event_with_gift(client, price="10000")
    register(client, "Guest One", "g1@example.com")
    client.post(f"/gifts/{gift_id}/contribute", data={"amount": "4000"})
    gift = fresh(Gift, gift_id)
    assert gift.raised == 4000 and gift.percent == 40 and gift.status == "pending"
    client.post("/logout")

    register(client, "Guest Two", "g2@example.com")
    client.post(f"/gifts/{gift_id}/contribute", data={"amount": "6000"})
    gift = fresh(Gift, gift_id)
    assert gift.status == "funded" and gift.percent == 100
    assert Contribution.query.count() == 2


def test_cannot_overpay_or_pay_nothing(client):
    _, gift_id = make_event_with_gift(client, price="5000")
    register(client, "Guest One", "g1@example.com")
    client.post(f"/gifts/{gift_id}/contribute", data={"amount": "6000"})
    client.post(f"/gifts/{gift_id}/contribute", data={"amount": "-5"})
    client.post(f"/gifts/{gift_id}/contribute", data={"amount": "abc"})
    assert Contribution.query.count() == 0


def test_cannot_reserve_after_contribution(client):
    _, gift_id = make_event_with_gift(client)
    register(client, "Guest One", "g1@example.com")
    client.post(f"/gifts/{gift_id}/contribute", data={"amount": "1000"})
    client.post(f"/gifts/{gift_id}/reserve")
    assert fresh(Gift, gift_id).status == "pending"


def test_dashboard_counts(client):
    event_id, gift_id = make_event_with_gift(client)
    login(client, "org@example.com")
    client.post(f"/gifts/{gift_id}/mark-reserved")
    ev = fresh(Event, event_id)
    assert ev.stats["total"] == 1 and ev.stats["reserved"] == 1 and ev.stats["pending"] == 0
