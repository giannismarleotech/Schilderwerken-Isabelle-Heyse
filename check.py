from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
from xml.etree import ElementTree as ET
root=Path("dist")
links=[]
keys={}
class TestPage(HTMLParser):
 def __init__(self,file):
  super().__init__()
  self.count=0
  self.file=file
  keys[file]=set()
 def handle_starttag(self,tag,attrs):
  attr=dict(attrs)
  if tag=='h1': self.count+=1
  if tag=='img':assert 'alt' in attr, self.file
  if 'id' in attr:
   assert attr['id'] not in keys[self.file],(self.file,attr['id'])
   keys[self.file].add(attr['id'])
  for key in ['href','src','srcset']:
   if attr.get(key):
    for item in attr[key].split(',') if key=='srcset' else [attr[key]]:
     link=urlsplit(item.strip().split()[0])
     if link.scheme:continue
     target=root/link.path.lstrip('/') if link.path else self.file
     if target.is_dir():target=target/'index.html'
     links.append((self.file,target,link.fragment))
for f in root.rglob('*.html'):
 p=TestPage(f)
 html=f.read_text()
 p.feed(html)
 assert html.count("Dit is een voorbeeldwebsite van Marleo Tech.")==1,f
 assert p.count==1, f
 assert 'href="/favicon.ico"' in html and 'href="/apple-touch-icon.png"' in html, f
 assert 'rel="manifest"' in html and 'type="image/svg+xml"' in html, f
 assert '<title>' in html and 'name="description"' in html,f
 json.loads(html.split('<script type="application/ld+json">')[1].split('</script>')[0])
for icon in json.loads((root/'site.webmanifest').read_text())['icons']:
 data=(root/icon['src'].lstrip('/')).read_bytes()
 assert data[:8]==b'\x89PNG\r\n\x1a\n'
 assert (int.from_bytes(data[16:20],'big'),int.from_bytes(data[20:24],'big'))==tuple(map(int,icon['sizes'].split('x')))
for f,t,frag in links:
 assert t.is_file(),(f,t)
 if frag:assert frag in keys[t],(f,t,frag)
assert len(ET.parse(root/'sitemap.xml').getroot())==len(keys)-1
print(f'{len(keys)} documenten, {len(links)} interne verwijzingen en sitemap gecontroleerd.')

