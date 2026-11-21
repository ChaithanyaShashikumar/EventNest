from datetime import datetime

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from . import db
from .models import EVENT_TYPES, Contribution, Event, Gift

bp = Blueprint("events", __name__)


def get_event_or_404(event_id):
    event = db.session.get(Event, event_id)
    if event is None:
        abort(404)
    return event


def owner_only(event):
    if event.created_by != current_user.id:
        abort(403)


def _read_event_form(form):
    """Returns (cleaned_values, error_message)."""
    title = form.get("title", "").strip()
    event_type = form.get("event_type", "")
    location = form.get("location", "").strip()
    description = form.get("description", "").strip()
    raw_date = form.get("date", "")

    if not title:
        return None, "Give your event a title."
    if event_type not in EVENT_TYPES:
        return None, "Pick an event type from the list."
    if not location:
        return None, "Where is it happening?"
    try:
        when = datetime.strptime(raw_date, "%Y-%m-%d").date()
    except ValueError:
        return None, "Enter a valid date."

    return {"title": title, "event_type": event_type, "location": location,
            "description": description, "date": when}, None


@bp.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("events.dashboard"))
    return render_template("index.html")


@bp.route("/explore")
def explore():
    q = request.args.get("q", "").strip()
    query = Event.query
    if q:
        like = f"%{q}%"
        query = query.filter(Event.title.ilike(like) | Event.location.ilike(like))
    events = query.order_by(Event.date.asc()).all()
    return render_template("events/explore.html", events=events, q=q)


@bp.route("/dashboard")
@login_required
def dashboard():
    my_events = (Event.query.filter_by(created_by=current_user.id)
                 .order_by(Event.date.asc()).all())

    # overall numbers across everything I organise
    totals = {"events": len(my_events), "gifts": 0, "reserved": 0, "pending": 0, "raised": 0}
    for ev in my_events:
        s = ev.stats
        totals["gifts"] += s["total"]
        totals["reserved"] += s["reserved"]
        totals["pending"] += s["pending"]
        totals["raised"] += s["raised"]

    reserved_by_me = Gift.query.filter_by(reserved_by=current_user.id).all()
    my_contributions = (Contribution.query.filter_by(user_id=current_user.id)
                        .order_by(Contribution.created_at.desc()).all())

    return render_template("events/dashboard.html", events=my_events, totals=totals,
                           reserved_by_me=reserved_by_me, my_contributions=my_contributions)


@bp.route("/events/new", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        values, error = _read_event_form(request.form)
        if error:
            flash(error, "danger")
            return render_template("events/form.html", event=None, form=request.form), 400
        event = Event(created_by=current_user.id, **values)
        db.session.add(event)
        db.session.commit()
        flash("Event created. Now add the things you actually need.", "success")
        return redirect(url_for("events.detail", event_id=event.id))
    return render_template("events/form.html", event=None, form={})


@bp.route("/events/<int:event_id>")
def detail(event_id):
    event = get_event_or_404(event_id)
    is_owner = current_user.is_authenticated and event.created_by == current_user.id
    return render_template("events/detail.html", event=event, is_owner=is_owner)


@bp.route("/events/<int:event_id>/edit", methods=["GET", "POST"])
@login_required
def edit(event_id):
    event = get_event_or_404(event_id)
    owner_only(event)

    if request.method == "POST":
        values, error = _read_event_form(request.form)
        if error:
            flash(error, "danger")
            return render_template("events/form.html", event=event, form=request.form), 400
        for key, val in values.items():
            setattr(event, key, val)
        db.session.commit()
        flash("Event updated.", "success")
        return redirect(url_for("events.detail", event_id=event.id))

    return render_template("events/form.html", event=event, form={})


@bp.route("/events/<int:event_id>/delete", methods=["POST"])
@login_required
def delete(event_id):
    event = get_event_or_404(event_id)
    owner_only(event)
    db.session.delete(event)
    db.session.commit()
    flash("Event deleted.", "info")
    return redirect(url_for("events.dashboard"))
