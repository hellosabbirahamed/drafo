def neckband(neckline_len):
    w, h = neckline_len * .85, 4.0  # 2 cm finished, folded
    return [(0, 0), (w, 0), (w, h), (0, h)]
