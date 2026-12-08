# Script cu: dung tuong bang cac hop ghep, tuong nhanh chay toi tim tuong chinh
model = Sketchup.active_model
model.start_operation('Dung tuong', true)
ents = model.active_entities
H = 3800
box = lambda do |e,x0,y0,z0,x1,y1,z1|
  next if x1-x0 < 1 || y1-y0 < 1 || z1-z0 < 1
  g = e.add_group
  f = g.entities.add_face([x0.mm,y0.mm,z0.mm],[x1.mm,y0.mm,z0.mm],[x1.mm,y1.mm,z0.mm],[x0.mm,y1.mm,z0.mm])
  f.reverse! if f.normal.z < 0
  f.pushpull((z1-z0).mm)
end
# tuong theo X tai y=c, tu a den b; ops = [[tam, rong, bau, cao], ...]
wall_h = lambda do |c,a,b,t,ops|
  g = ents.add_group; e = g.entities; cur = a
  ops.sort_by{|o| o[0]}.each do |o|
    s0 = o[0]-o[1]/2.0; s1 = o[0]+o[1]/2.0
    box.(e,cur,c-t/2.0,0,s0,c+t/2.0,H)
    box.(e,s0,c-t/2.0,0,s1,c+t/2.0,o[2]) if o[2] > 0
    box.(e,s0,c-t/2.0,o[2]+o[3],s1,c+t/2.0,H)
    cur = s1
  end
  box.(e,cur,c-t/2.0,0,b,c+t/2.0,H)
end
wall_v = lambda do |c,a,b,t|
  g = ents.add_group; box.(g.entities,c-t/2.0,a,0,c+t/2.0,b,H)
end
# Truc: X1=0 X2=3235 X3=6415 X5=9995 X6=13000 | Y3=5055 Y4=9000
wall_h.(9000,-110,13110,220,[[1617,1400,800,1400],[4825,1400,800,1400],[8205,1400,800,1400]])  # tuong sau
wall_h.(5055,0,13000,220,[[2715,800,0,2400],[3870,800,0,2400],[9475,800,0,2400]])               # tuong hanh lang
wall_v.(0,5055,9000,220)      # tuong trai
wall_v.(13000,5055,9000,220)  # tuong phai
wall_v.(3235,5055,9000,220)   # PN3 / PN2
wall_v.(6415,5055,9000,220)   # PN2 / PN1
wall_v.(9995,5055,9000,220)   # PN1 / WC
model.commit_operation
