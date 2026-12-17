from .measurements import FIELDS
from .calculations import derive

def validate(m):
    errors = [f"{k} must be {lo} to {hi} cm" for k, (_, lo, hi) in FIELDS.items()
              if not lo <= m[k] <= hi]
    d = derive(m)
    if d["shoulder_x"] >= d["chest_q"]:
        errors.append("Shoulder is too wide for this chest and ease.")
    if m["body_length"] < d["armhole_depth"] + 10:
        errors.append("Body length is too short for the armhole.")
    return errors
