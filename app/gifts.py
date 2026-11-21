from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from . import db
from .models import FUNDED, PENDING, PRIORITIES, RESERVED, Contribution, Event, Gift

bp = Blueprint("gifts", __name__)


def get_gift_or_404(gift_id):
    gift = db.session.get(Gift, gift_id)
    if gift is None:
        abort(404)
    return gift


def owner_only(event):
    if event.created_by != current_user.id:
        abort(403)


def _back(gift):
    return redirect(url_for("events.detail", event_id=gift.event_id) + f"#gift-{gift.id}")


def _read_gift_form(form):
    name = form.get("gift_name", "").strip()
    priority = form.get("priority", "Medium")
    try:
        price = float(form.get("estimated_price", ""))
    except ValueError:
        return None, "Enter the price as a number."

    if not name:
        return None, "Gift name can't be empty."
    if price <= 0:
        return None, "Price must be more than zero."
    if priority not in PRIORITIES:
        return None, "Pick a valid priority."
    return {"gift_name": name, "estimated_price": price, "priority": priority}, None


# ---------- organiser actions ----------

@bp.route("/events/<int:event_id>/gifts/new", methods=["GET", "POST"])
@login_required
def add(event_id):
    event = db.session.get(Event, event_id) or abort(404)
    owner_only(event)

    if request.method == "POST":
        values, error = _read_gift_form(request.form)
        if error:
            flash(error, "danger")
            return render_template("gifts/form.html", event=event, gift=None,
                                   form=request.form), 400
        db.session.add(Gift(event_id=event.id, **values))
        db.session.commit()
        flash("Gift added to the wishlist.", "success")
        return redirect(url_for("events.detail", event_id=event.id))

    return render_template("gifts/form.html", event=event, gift=None, form={})


@bp.route("/gifts/<int:gift_id>/edit", methods=["GET", "POST"])
@login_required
def edit(gift_id):
    gift = get_gift_or_404(gift_id)
    owner_only(gift.event)

    if request.method == "POST":
        values, error = _read_gift_form(request.form)
        if error:
            flash(error, "danger")
            return render_template("gifts/form.html", event=gift.event, gift=gift,
                                   form=request.form), 400
        # lowering the price below what's already raised would break progress
        if values["estimated_price"] < gift.raised:
            flash("Price can't go below the amount already contributed.", "danger")
            return render_template("gifts/form.html", event=gift.event, gift=gift,
                                   form=request.form), 400
        for key, val in values.items():
            setattr(gift, key, val)
        _refresh_funding(gift)
        db.session.commit()
        flash("Gift updated.", "success")
        return redirect(url_for("events.detail", event_id=gift.event_id))

    return render_template("gifts/form.html", event=gift.event, gift=gift, form={})


@bp.route("/gifts/<int:gift_id>/delete", methods=["POST"])
@login_required
def delete(gift_id):
    gift = get_gift_or_404(gift_id)
    owner_only(gift.event)
    event_id = gift.event_id
    db.session.delete(gift)
    db.session.commit()
    flash("Gift removed.", "info")
    return redirect(url_for("events.detail", event_id=event_id))


@bp.route("/gifts/<int:gift_id>/priority", methods=["POST"])
@login_required
def set_priority(gift_id):
    gift = get_gift_or_404(gift_id)
    owner_only(gift.event)
    value = request.form.get("priority", "")
    if value not in PRIORITIES:
        abort(400)
    gift.priority = value
    db.session.commit()
    return _back(gift)


@bp.route("/gifts/<int:gift_id>/mark-reserved", methods=["POST"])
@login_required
def mark_reserved(gift_id):
    """Organiser marks a gift as taken (e.g. a relative promised it offline)."""
    gift = get_gift_or_404(gift_id)
    owner_only(gift.event)
    if gift.status == PENDING and not gift.contributions:
        gift.status = RESERVED
        gift.reserved_by = None
        db.session.commit()
        flash("Marked as reserved.", "success")
    else:
        flash("This gift is already reserved or has contributions.", "danger")
    return _back(gift)


# ---------- guest actions ----------

@bp.route("/gifts/<int:gift_id>/reserve", methods=["POST"])
@login_required
def reserve(gift_id):
    gift = get_gift_or_404(gift_id)
    if gift.event.created_by == current_user.id:
        flash("Use 'Mark reserved' on your own wishlist.", "info")
    elif gift.status != PENDING:
        flash("Someone got there first - this gift is no longer available.", "danger")
    elif gift.contributions:
        flash("People have already started contributing to this one.", "danger")
    else:
        gift.status = RESERVED
        gift.reserved_by = current_user.id
        db.session.commit()
        flash(f"You reserved '{gift.gift_name}'. Thank you!", "success")
    return _back(gift)


@bp.route("/gifts/<int:gift_id>/unreserve", methods=["POST"])
@login_required
def unreserve(gift_id):
    gift = get_gift_or_404(gift_id)
    allowed = gift.reserved_by == current_user.id or gift.event.created_by == current_user.id
    if gift.status == RESERVED and allowed:
        gift.status = PENDING
        gift.reserved_by = None
        db.session.commit()
        flash("Reservation released.", "info")
    else:
        flash("You can't release this reservation.", "danger")
    return _back(gift)


@bp.route("/gifts/<int:gift_id>/contribute", methods=["POST"])
@login_required
def contribute(gift_id):
    gift = get_gift_or_404(gift_id)

    if gift.event.created_by == current_user.id:
        flash("Organisers can't contribute to their own wishlist.", "info")
        return _back(gift)
    if gift.status != PENDING:
        flash("This gift is already taken care of.", "danger")
        return _back(gift)

    try:
        amount = float(request.form.get("amount", ""))
    except ValueError:
        flash("Enter the amount as a number.", "danger")
        return _back(gift)

    if amount <= 0:
        flash("Amount must be more than zero.", "danger")
    elif amount > gift.remaining + 0.001:
        flash(f"Only ₹{gift.remaining:,.0f} is left for this gift.", "danger")
    else:
        db.session.add(Contribution(gift_id=gift.id, user_id=current_user.id, amount=amount))
        db.session.flush()
        db.session.refresh(gift)
        _refresh_funding(gift)
        db.session.commit()
        flash(f"₹{amount:,.0f} added. Thank you!", "success")
    return _back(gift)


def _refresh_funding(gift):
    """Gift becomes 'funded' once contributions cover the price."""
    if gift.contributions and gift.remaining <= 0.001:
        gift.status = FUNDED
    elif gift.status == FUNDED:
        gift.status = PENDING
