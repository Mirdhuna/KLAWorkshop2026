import json
import math

def generating_hexagons(x0,y0,s,h):
    base_left=[x0,y0]
    base_right=[x0+s,y0]
    middle_right=[x0+1.5*s,y0+h]
    middle_left=[x0-0.5*s,y0+h]
    top_right=[x0+s,y0+2*h]
    top_left=[x0,y0+2*h]
    vertices=[base_left,base_right,middle_left,middle_right,top_left,top_right]
    x_vl = (base_left[0]+base_right[0]+middle_left[0]+middle_right[0]+top_left[0]+top_right[0])/6
    y_vl = (base_left[1]+base_right[1]+middle_left[1]+middle_right[1]+top_left[1]+top_right[1])/6

    center=[x_vl,y_vl]
    return center,vertices

def process_care_area(area, side):
    x_l,y_l,w,h = area
    x_h= x_l + w
    y_h= y_l + h
    hexagons=[]
    # Hexagon dimensions and grid spacing
    H=math.sqrt(3) * side/2
    W=2 *side
    del_x= 1.5* side
    del_y= H*2  # vertical center-to-center spacing for flat-topped hexagons

    #generting the hexagons and the center
    x0=x_l
    #center,vertices=generating_hexagons(x0,y0,side,h)
    col=0
    vertices=[]

    x0=0

    while (x0 - 0.5 * side) < x_h:
        y_offset=y_l-H if col%2==1 else y_l
        y0=y_offset
        while y0<y_h:
            center, v = generating_hexagons(x0, y0, side, H)
            vertices.append(v)
            hexagons.append(center)
            y0 += del_y
        x0 += del_x
        col += 1
    return hexagons

with open("Milestone1_input.json", "r") as f:
  data = json.load(f)
final=[]
new_arr=[]
for test in data:
  a=test["side"]
  for area in test["care_areas"]:
    hexa=process_care_area(area, a)
    formatted = [[f"{val:.6f}" for val in row] for row in hexa]
    new_arr.append(formatted)
  final.append(new_arr)
print(final)


with open("output.json","w") as file:
   json.dump(new_arr,file)


