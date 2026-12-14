import json
import math

def generating_hexagons(x0, y0, s, h):
    base_left = [x0, y0]
    base_right = [x0 + s, y0]
    middle_right = [x0 + 1.5 * s, y0 + h]
    middle_left = [x0 - 0.5 * s, y0 + h]
    top_right = [x0 + s, y0 + 2 * h]
    top_left = [x0, y0 + 2 * h]
    vertices = [base_left, base_right, middle_left, middle_right, top_left, top_right]

    center = [x0 + 0.5 * s, y0 + h]
    return center, vertices

def hex_intersects_rect(center, vertices, side, H, rect):
    cx,cy=center
    rx,ry,rw,rh = rect
    rx2,ry2 = rx+rw,ry+rh

    if (cx+side) <= rx+1e-9 or (cx-side)>=rx2-1e-9 or (cy+H)<= ry + 1e-9 or (cy - H) >= ry2 - 1e-9:
        return False

    # 2. Check if hexagon center is inside rectangle
    if rx <= cx <= rx2 and ry <= cy <= ry2:
        return True

    # 3. Check if any hexagon vertex is inside rectangle
    for vx, vy in vertices:
        if rx < vx < rx2 and ry < vy < ry2:
            return True

    # 4. Check if any rectangle corner is inside the hexagon
    for px, py in [(rx, ry), (rx2, ry), (rx2, ry2), (rx, ry2)]:
        dx = abs(px - cx)
        dy = abs(py - cy)
        if dx < side and dy < H and (H * dx + 0.5 * side * dy < side * H):
            return True

    # 5. Check edge-to-edge cross intersection (flat top/bottom passing through rect)
    if (cx-0.5* side<rx2 and cx+0.5*side > rx) and (cy - H < ry2 and cy+H>ry):
        return True

    return False

def generate_grid_for_offset(care_areas, side, H, offset_x, offset_y):
    del_x = 1.5 * side
    del_y = H * 2

    min_x = min(a[0] for a in care_areas)
    min_y = min(a[1] for a in care_areas)
    max_x = max(a[0] + a[2] for a in care_areas)
    max_y = max(a[1] + a[3] for a in care_areas)

    # Start column aligned to offset_x before min_x
    start_col = math.floor((min_x - 1.5 * side - offset_x) / del_x)
    col = start_col
    hexagons = []

    while True:
        x0 = offset_x + col * del_x
        if (x0 - 0.5 * side) >= max_x - 1e-9:
            break

        col_shift_y = -H if (col % 2 != 0) else 0
        start_row = math.floor((min_y - 2 * H - (offset_y + col_shift_y)) / del_y)
        row = start_row

        while True:
            y0 = offset_y + col_shift_y + row * del_y
            if y0 >= max_y - 1e-9:
                break

            center, v = generating_hexagons(x0, y0, side, H)
            if any(hex_intersects_rect(center, v, side, H, area) for area in care_areas):
                hexagons.append(center)
            row += 1
        col += 1

    return hexagons

def process_care_areas(care_areas, side):
    H = math.sqrt(3) * side / 2
    del_x = 1.5 * side
    del_y = H * 2

    # Generate candidate grid shifts to find the minimum hexagon count
    steps = 30
    x_candidates = {(i * del_x) / steps for i in range(steps)}
    y_candidates = {(j * del_y) / steps for j in range(steps)}

    for rx, ry, rw, rh in care_areas:
        for edge_x in (rx, rx + rw, rx + 0.5 * side, rx - 0.5 * side):
            x_candidates.add(edge_x % del_x)
        for edge_y in (ry, ry + rh, ry + H, ry - H, ry + H / 3, ry - H / 3):
            y_candidates.add(edge_y % del_y)

    best_hexagons = None
    for x in sorted(x_candidates):
        for y in sorted(y_candidates):
            candidate=generate_grid_for_offset(care_areas, side, H, x, y)
            if best_hexagons is None or len(candidate)<len(best_hexagons):
                best_hexagons=candidate

    return best_hexagons

with open("Milestone1_input.json", "r") as f:
    data = json.load(f)

final = []
for test in data:
    a = test["side"]
    hexa = process_care_areas(test["care_areas"], a)
    formatted = [[f"{val:.6f}" for val in row] for row in hexa]
    final.append(formatted)

print(final)

with open("output.json", "w") as file:
    json.dump(final, file, indent=2)
