import json,sys,re
folder,date=sys.argv[1:3]
d=open(f'/home/user/videos-instagram/youtube-historia/videos/{folder}/descripcion.txt').read()
title=d.split('TÍTULO\n',1)[1].split('\n',1)[0].strip()
t=d.split('DESCRIPCIÓN\n',1)[1].split('\nETIQUETAS')[0].rstrip()
tags=[x.strip() for x in d.split('ETIQUETAS\n',1)[1].strip().split(',')] if 'ETIQUETAS\n' in d else []
base=f"https://raw.githubusercontent.com/raulpallaresjaime-droid/videos-instagram/main/youtube-historia/videos/{folder}/"
info={"autoPublish":True,"draft":True,"descendants":[],"firstCommentText":"","hasNotReadNotes":False,
"media":[base+"youtube.mp4"],"videoThumbnailUrl":base+"miniatura.jpg","providers":[{"network":"youtube"}],
"publicationDate":{"dateTime":f"{date}T16:00:00","timezone":"Europe/Madrid"},"shortener":False,"smartLinkData":{"ids":[]},"text":t,
"youtubeData":{"title":title,"type":"video","privacy":"public","tags":tags,"category":"EDUCATION","madeForKids":False,"isAiGeneratedContent":False}}
print(len(t),title,file=sys.stderr)
print(json.dumps(info,ensure_ascii=False))
