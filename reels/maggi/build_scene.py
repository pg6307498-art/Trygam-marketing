import json
D=13.25
def c(t,az,el,d): return dict(target=t,az=az,el=el,dist=d,fov=40)
def cam(a,b): return {'from':a,'to':b}
actors=[
 {'id':'m','x':-2.4,'y':0,'face':180,'outfit':'#FACC15','raise':[[6.4,7.6]]},
 {'id':'s','x':-0.8,'y':0,'face':180,'outfit':'#FB923C','raise':[[6.5,7.7]]},
 {'id':'v','x':0.8,'y':0,'face':180,'outfit':'#10B981','raise':[[6.6,7.8]]},
 {'id':'n','x':2.4,'y':0,'face':180,'outfit':'#8B5CF6','t0':9.6,'raise':[[10.5,13.25]]}]
props=[
 dict(type='box',x=-2.4,y=-1.2,w=0.9,d=0.9,h=0.6,color='#FACC15'),
 dict(type='box',x=-0.8,y=-1.2,w=0.9,d=0.9,h=0.6,color='#FB923C'),
 dict(type='box',x=0.8,y=-1.2,w=0.9,d=0.9,h=0.6,color='#C08457'),
 dict(type='box',x=2.4,y=-1.2,w=0.9,d=0.9,h=0.6,color='#8B5CF6',t0=9.6),
 dict(type='tree',x=-4,y=2),dict(type='tree',x=4.5,y=2.4)]
tiles=[dict(poly=[[-4.5,-3],[4.5,-3],[4.5,3],[-4.5,3]],h=0.2,color='#2546C8',t0=1.7,rise=[1.7,2.4])]
shots=[
 dict(t0=0,t1=1.7,type='3d',theme='dark',cam=cam(c([0,0,0.5],0,50,20),c([0,0,0.7],8,38,15))),
 dict(t0=1.7,t1=3.85,type='3d',theme='light',cam=cam(c([0,0,0.5],-12,48,20),c([0,-0.3,0.7],8,38,15.5))),
 dict(t0=3.85,t1=6.3,type='3d',theme='light',cam=cam(c([-2.4,-0.4,0.9],-8,28,10),c([0.8,-0.4,0.9],8,28,10))),
 dict(t0=6.3,t1=7.75,type='3d',theme='dark',cam=cam(c([0,0,0.8],0,34,16),c([0,0,0.9],-10,36,14.5))),
 dict(t0=7.75,t1=11.8,type='3d',theme='light',cam=cam(c([0,0,0.7],10,44,19),c([1.6,-0.3,0.8],-8,32,12))),
 dict(t0=11.8,t1=13.25,type='3d',theme='light',cam=cam(c([2.4,0,1.0],-10,24,9),c([2.4,0,1.1],14,26,7.5)))]
ov=[
 {'type':'label','style':'title','text':'Maggi ya Samosa?','sub':'(Canteen poll)','t0':0.1,'t1':1.65,'at':[540,330],'size':70,'in':'cut'},
 {'type':'question','at':[540,760],'size':300,'t0':0.7,'t1':1.7},
 {'type':'label','style':'chip','text':'Canteen','color':'#FFD23F','fg':'#111111','at':[540,300],'t0':1.8,'t1':3.8,'size':64},
 {'type':'label','style':'neon','text':'MAGGI','color':'#FFD23F','at':[540,420],'t0':3.88,'t1':4.5,'size':110},
 {'type':'arrow','at':'actor:m','t0':3.88,'t1':4.5,'size':140,'color':'#FFD23F'},
 {'type':'label','style':'neon','text':'SAMOSA','color':'#FF9F43','at':[540,420],'t0':4.57,'t1':5.25,'size':110},
 {'type':'arrow','at':'actor:s','t0':4.57,'t1':5.25,'size':140,'color':'#FFD23F'},
 {'type':'label','style':'neon','text':'VADA PAV','color':'#34D399','at':[540,420],'t0':5.32,'t1':6.3,'size':110},
 {'type':'arrow','at':'actor:v','t0':5.32,'t1':6.3,'size':140,'color':'#FFD23F'},
 {'type':'label','style':'neon','text':'COMMENT YOUR VOTE','color':'#FF2D3D','at':[540,420],'t0':6.4,'t1':7.7,'size':80},
 {'type':'question','at':[540,780],'size':280,'t0':7.85,'t1':9.4},
 {'type':'label','style':'neon','text':'+ Apna option','color':'#FFD23F','at':[540,420],'t0':9.7,'t1':11.7,'size':100},
 {'type':'arrow','at':'actor:n','t0':10.0,'t1':11.7,'size':140,'color':'#FFD23F'},
 {'type':'label','style':'title','text':'Trygam','sub':'Free. No ads.','t0':11.9,'t1':13.25,'at':[540,330],'size':80,'in':'cut'},
 {'type':'label','style':'chip','text':'Link in bio','color':'#FFD23F','fg':'#111111','at':[540,1480],'t0':12.1,'t1':13.25,'size':58}]
cap=[(0,1.7,'*Maggi* ya *samosa*?'),(1.7,3.85,'Canteen mein sabse *best* kya?'),(3.85,4.55,'*Maggi*'),(4.55,5.3,'*Samosa*'),(5.3,6.3,'ya *vada pav*?'),
 (6.3,7.75,'*Comment* mein vote do'),(7.75,9.6,'Tumhara option nahi hai?'),(9.6,11.8,'Trygam par *add* karo'),(11.8,13.25,'Trygam. *Link in bio*')]
sc=dict(out='trygam_maggi_voice.mp4',W=1080,H=1920,fps=30,duration=D,handle='@trygam',accent='#E8142C',caption_y=0.66,
 audio=dict(vo='voice2.mp3',speed=1.0,sfx_volume=0.3),
 world=dict(grid=14,tiles=tiles,actors=actors,props=props,arcs=[]),shots=shots,overlays=ov,
 captions=[dict(t0=a,t1=b,text=t) for a,b,t in cap])
json.dump(sc,open('scene3.json','w'),indent=1,ensure_ascii=False)
