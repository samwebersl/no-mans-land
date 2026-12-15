# Copies the game into this site folder and adds the home-screen icon and manifest links.
src=open('/home/user/no-mans-land/index.html').read()
a='<meta name="theme-color" content="#1d1b14">'
assert src.count(a)==1
src=src.replace(a,a+'\n<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="icons/icon-180.png">\n<link rel="icon" type="image/png" href="icons/icon-192.png">')
open('/home/user/no-mans-land-site/index.html','w').write(src)
