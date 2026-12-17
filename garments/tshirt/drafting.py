from engine.calculations import derive
from engine.seam_allowance import add_allowance
from engine.markings import notch, grainline
from .front import front
from .back import back
from .sleeve import sleeve
from .neckband import neckband

def piece(name, sew, sa, qty=1, fold=False, notches=()):
    return {"name": name, "qty": qty, "fold": fold, "sew": sew + [sew[0]],
            "cut": add_allowance(sew, sa, fold),
            "lines": grainline(sew) + list(notches)}

def draft(m, sa=1.0):
    d = derive(m)
    f, b = front(m, d), back(m, d)
    s = sleeve(m, (f["arm_len"] + b["arm_len"]) / 2)
    fa, ba = f["armhole"][::-1], b["armhole"][::-1]  # underarm to shoulder
    band = neckband(2 * (f["neck_len"] + b["neck_len"]))
    return [
        piece("Front", f["sew"], sa, fold=True, notches=[notch(fa, 8, sa)]),
        piece("Back", b["sew"], sa, fold=True,
              notches=[notch(ba, 8, sa), notch(ba, 9, sa)]),
        piece("Sleeve", s["sew"], sa, qty=2,
              notches=[notch(s["from_right"], 8, sa), notch(s["from_left"], 8, sa),
                       notch(s["from_left"], 9, sa)]),
        piece("Neckband", band, sa),
    ]
