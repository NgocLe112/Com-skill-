# COM Ruby API helper - independent implementation. SketchUp Desktop only.
# Paste together with an explicit COMRoof.make(...) call into eval_ruby.
module COMRoof
  def self.make(kind, rect, eave_z, overhang, pitch_deg, thick, name)
    model = Sketchup.active_model
    raise ArgumentError, 'No active SketchUp model' unless model
    x0,y0,x1,y1 = rect.map(&:to_f)
    eave_z,overhang,pitch_deg,thick = [eave_z,overhang,pitch_deg,thick].map(&:to_f)
    raise ArgumentError, 'Invalid rectangle' unless x1>x0 && y1>y0
    raise ArgumentError, 'Invalid roof inputs' unless overhang>=0 && pitch_deg>0 && pitch_deg<70 && thick>0
    raise ArgumentError, 'Unknown roof kind' unless [:hip,:gable].include?(kind)
    x0-=overhang; x1+=overhang; y0-=overhang; y1+=overhang
    w=x1-x0; d=y1-y0; run=[w,d].min/2.0; rise=run*Math.tan(pitch_deg*Math::PI/180.0)
    a=[x0,y0,eave_z]; b=[x1,y0,eave_z]; c=[x1,y1,eave_z]; dd=[x0,y1,eave_z]
    qz=eave_z+rise
    if w>=d
      if kind==:hip
        r=[x0+run,(y0+y1)/2.0,qz]; s=[x1-run,(y0+y1)/2.0,qz]
      else
        r=[x0,(y0+y1)/2.0,qz]; s=[x1,(y0+y1)/2.0,qz]
      end
      faces = [[a,b,s,r],[dd,r,s,c]]
      faces += [[a,r,dd],[b,c,s]] if kind==:hip
    else
      if kind==:hip
        r=[(x0+x1)/2.0,y0+run,qz]; s=[(x0+x1)/2.0,y1-run,qz]
      else
        r=[(x0+x1)/2.0,y0,qz]; s=[(x0+x1)/2.0,y1,qz]
      end
      faces = [[a,r,s,dd],[b,c,s,r]]
      faces += [[a,b,r],[dd,s,c]] if kind==:hip
    end
    # A square hip roof becomes a pyramid: remove duplicate ridge vertex.
    faces = faces.map { |p| p.uniq }
    point = ->(p,dz=0) { Geom::Point3d.new(p[0].mm,p[1].mm,(p[2]+dz).mm) }
    model.start_operation('COM roof concept', true)
    begin
      parent = model.active_entities
      g=parent.add_group; g.name=name
      ents=g.entities
      edges=Hash.new(0); directed={}
      faces.each do |poly|
        raise 'Degenerate facet' if poly.length<3
        f=ents.add_face(poly.map { |p| point.call(p) })
        raise 'Top face failed' unless f
        f.reverse! if f.normal.z<0
        f2=ents.add_face(poly.reverse.map { |p| point.call(p,-thick) })
        raise 'Bottom face failed' unless f2
        f2.reverse! if f2.normal.z>0
        poly.each_with_index do |p,i|
          q=poly[(i+1)%poly.length]
          k=[p,q].sort
          edges[k]+=1
          directed[k]=[p,q]
        end
      end
      edges.each do |k,n|
        next unless n==1
        p,q=directed[k]
        side=ents.add_face([point.call(p),point.call(q),point.call(q,-thick),point.call(p,-thick)])
        raise 'Fascia failed' unless side
      end
      raise 'Roof not solid' unless g.manifold?
      tag=model.layers['KT-Mai'] || model.layers.add('KT-Mai')
      g.layer=tag
      mat=model.materials['COM_Ngoi_Mai'] || model.materials.add('COM_Ngoi_Mai')
      mat.color=Sketchup::Color.new(96,103,111)
      g.material=mat
      model.commit_operation
      {name:g.name, kind:kind.to_s, pitch:pitch_deg, ridge_z_mm:qz, rise_mm:rise,
       width_mm:w, depth_mm:d, manifold:g.manifold?}.inspect
    rescue StandardError => err
      model.abort_operation
      raise err
    end
  end
end
