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
    x_l,y_l,h,w = area
    x_h= x_l + w
    y_h= y_l + h

    # Hexagon dimensions and grid spacing
    H=math.sqrt(3) * side
    W=2 *side
    del_x= 1.5* side
    del_y= (math.sqrt(3)*side)  # vertical center-to-center spacing for flat-topped hexagons

    #generting the hexagons and the center
    x0=x_l
    y0=y_l    
    center,vertices=generating_hexagons(x0,y0,side,h)
    




with open("Milestone1_input.json", "r") as f:
  data = json.load(f)

for test in data:
  a=test["side"]
  for area in test["care_areas"]:
    process_care_area(area, a)
