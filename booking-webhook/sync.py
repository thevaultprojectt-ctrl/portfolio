"""Apply booking events to a contact store. Safe to receive the same event twice."""


def apply_event(event, contacts, seen):
    """Return True if the event changed the store, False if it was a repeat."""
    missing = [k for k in ("id", "email", "name", "starts_at") if not event.get(k)]
    if missing:
        raise ValueError("missing fields: " + ", ".join(missing))
    if event["id"] in seen:
        return False
    email = event["email"].strip().lower()
    contact = contacts.setdefault(email, {"name": event["name"], "appointments": []})
    contact["appointments"].append(event["starts_at"])
    seen.add(event["id"])
    return True
