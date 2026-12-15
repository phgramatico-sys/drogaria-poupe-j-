import base64, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # roda de qualquer pasta
def b64(p,m): return f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
h=open('src.html').read()
J='image/jpeg'
rep={'{{LOGO}}':b64('img/logo.png','image/png'),'{{IMG99}}':b64('img/pede-na-99.jpg',J),'{{IMGDEL}}':b64('img/delivery.jpg',J),'{{IMGHOR}}':b64('img/horarios.jpg',J),
'{{BFEVT}}':b64('img/bf-evento.jpg',J),'{{BFBATOM}}':b64('img/bf-batom.jpg',J),'{{BFSORRISO}}':b64('img/bf-sorriso.jpg',J),'{{BFDIPIRONA}}':b64('img/bf-dipirona.jpg',J),
'{{BFPOSTER}}':b64('img/bf-poster.jpg',J),'{{BFVID}}':b64('img/bf-video.mp4','video/mp4'),
'{{FAV64}}':b64('img/favicon-64.png','image/png'),'{{FAV180}}':b64('img/apple-touch-icon.png','image/png'),
'{{DEZLAR}}':b64('img/dez-laranja.jpg','image/jpeg'),
'{{ILLCUIDAR}}':b64('img/cuidar.svg','image/svg+xml'),'{{ILLECON}}':b64('img/economizar.svg','image/svg+xml'),'{{ILLENTR}}':b64('img/entregar.svg','image/svg+xml'),'{{ILLPONT}}':b64('img/pontuar.svg','image/svg+xml'),
'{{GMAPS}}':'https://www.google.com/maps/place/DROGARIA+POUPE+J%C3%81+SBC/@-23.7781394,-46.5301241,17z/data=!4m6!3m5!1s0x94ce400a3d319e21:0xb7d9f89821b7cde6!8m2!3d-23.7781394!4d-46.5301241'}
for k,v in rep.items(): h=h.replace(k,v)
assert '{{' not in h
open('../index.html','w').write(h); print(len(h)//1024,'KB')
