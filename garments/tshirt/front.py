from engine.curves import bezier
from engine.geometry import length

def body(m, d, neck_d, scoop):
    nw, sx, drop = d["neck_w"], d["shoulder_x"], d["shoulder_drop"]
    ah, q, end = d["armhole_depth"], d["chest_q"], m["body_length"]
    neck = bezier((0, neck_d), (nw*.6, neck_d), (nw, neck_d*.5), (nw, 0))
    arm = bezier((sx, drop), (sx-scoop, drop+(ah-drop)*.6), (sx-scoop, ah), (q, ah))
    return {"sew": neck + arm + [(q, end), (0, end)], "armhole": arm,
            "neck_len": length(neck), "arm_len": length(arm)}

def front(m, d):
    return body(m, d, d["front_neck_d"], 1.8)
