import base64
from pathlib import Path
w=Path('.work')
png=Path('Split.png')
img=('data:image/png;base64,'+base64.b64encode(png.read_bytes()).decode()) if png.exists() else ''
body=(w/'layout.html').read_text().replace("STILL_DATA",img).replace('MODEL_DATA',Path('Geometry.json').read_text()).replace('VIEWER_CODE','/*\n'+(w/'Three-LICENSE.txt').read_text()+'\n*/\n'+(w/'scene.bundle.js').read_text().replace('</script','<\\/script'))
Path('Observatory.html').write_text(body)
