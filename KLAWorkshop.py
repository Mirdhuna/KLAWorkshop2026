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
    hexagons=[]
    total_area=h*w
    # Hexagon dimensions and grid spacing
    H=math.sqrt(3) * side
    W=2 *side
    del_x= 1.5* side
    del_y= (math.sqrt(3)*side)  # vertical center-to-center spacing for flat-topped hexagons

    #generting the hexagons and the center
    x0=x_l
    y0=y_l    
    center,vertices=generating_hexagons(x0,y0,side,h)
    col=0
    vertices
    while (x0 - 0.5 * side) < x_h:
        y_offset=h if col%2==1 else 0
        y0=y_l-y_offset
        while y0<y_l:
            center, v = generating_hexagons(x0, y0, side, h)
            vertices.append(v)
            hexagons.append(center)
            y0 += del_y

        x0 += del_x
        col += 1    
    num_of_hexa=len(hexagons)

    return hexagons


with open("Milestone1_input.json", "r") as f:
  data = json.load(f)

new_arr=[]
for test in data:
  a=test["side"]
  for area in test["care_areas"]:
    hexa=process_care_area(area, a)
    new_arr.append(hexa)
print(new_arr)


with open("output.json","w") as file:
   file.write(new_arr)


