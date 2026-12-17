def derive(m):
    return {
        "chest_q": (m["chest"] + m["ease"]) / 4,
        "neck_w": m["neck"] / 6 + 1,
        "front_neck_d": m["neck"] / 6 + 2,
        "back_neck_d": 2.5,
        "shoulder_x": m["shoulder"] / 2,
        "shoulder_drop": 4.0,
        "armhole_depth": m["chest"] / 6 + 8,
    }
