"""Conservative furniture bounds versus entry/aisle volumes, all cabin types."""
import bpy,json,pathlib
R=pathlib.Path(__file__).resolve().parents[1]
scene=bpy.context.scene
kind=scene.get('c919_cabin_type','cea164')

def bounds(o):
 pts=[o.matrix_world@v.co for v in o.data.vertices]
 return ([min(p[i] for p in pts) for i in range(3)], [max(p[i] for p in pts) for i in range(3)])

def overlaps(a,b):
 return all(a[0][i]<b[1][i]-1e-5 and b[0][i]<a[1][i]-1e-5 for i in range(3))

def furniture(o):
 return o.type=='MESH' and o.get('mtr_group') in ['interior','cabin_lights'] and not o.name.startswith(('Cabin sidewalls','Cabin window reveal','Fuselage opening rims','Segmented cabin floor','Cockpit bulkhead'))

def volume(x0,x1,s0,s1):return ([x0,s0-19.45,3.451],[x1,s1-19.45,5.25])

# Full lateral vestibules, plus their connections into the central aisle.
# Aisle already follows the 0.4826 m source layout; no seats are relocated.
zones={'front_vestibule':volume(-1.6,1.6,4.65,5.65),
       'rear_vestibule':volume(-1.6,1.6,31.05,32.05),
       'front_aisle_link':volume(-.24,.24,5.15,6.25),
       'rear_aisle_link':volume(-.24,.24,29.8,31.55)}
obstacles=[(o,bounds(o)) for o in scene.objects if furniture(o)]
collisions={name:[o.name for o,box in obstacles if overlaps(box,zone)] for name,zone in zones.items()}
seat_boxes=[(o,b) for o,b in obstacles if o.name.startswith(('Economy','Business'))]
lavatory_seat_intersections=[(o.name,seat.name) for o,b in obstacles if o.name.startswith('Rear lavatory') for seat,sb in seat_boxes if overlaps(b,sb)]
assert not lavatory_seat_intersections,lavatory_seat_intersections
seats=sum(o.type=='MESH' and ' backrest' in o.name for o in scene.objects)
assert seats==(0 if kind=='test' else 158 if kind=='cca158' else 164),(kind,seats)
report={'status':'PASS' if not any(collisions.values()) else 'FAIL','cabin':kind,
 'scope':'Conservative furniture AABB check; not a game boarding test',
 'furniture_obstacles':len(obstacles),'seats':seats,'blocked_zones':collisions,
 'rear_lavatory_seat_intersections':len(lavatory_seat_intersections),
 'rear_lavatory_clearance_to_door_m':min((31.05-(b[1][1]+19.45) for o,b in obstacles if o.name.startswith('Rear lavatory')),default=None)}
(R/('source/entry_clearance_'+kind+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,ensure_ascii=False))
assert not any(collisions.values()),collisions
