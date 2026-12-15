"""Build the offline viewer from V4 with the model and its license notices."""
import base64
from pathlib import Path

viewer = Path('.work')
root = Path('..')
notices = [
    root / 'LICENSE.md',
    root / 'LICENSES/CERN-OHL-P-2.0.txt',
    root / 'LICENSES/MIT.txt',
    viewer / 'Three-LICENSE.txt',
]
credits = '\n\n'.join(file.read_text() for file in notices)
code = (viewer / 'scene.bundle.js').read_text()
still = base64.b64encode(Path('Split.png').read_bytes()).decode()
page = (viewer / 'layout.html').read_text()
page = page.replace('STILL_DATA', 'data:image/png;base64,' + still)
page = page.replace('MODEL_DATA', Path('Geometry.json').read_text())
page = page.replace('VIEWER_CODE', f'/*\n{credits}\n*/\n' + code.replace('</script', r'<\/script'))
Path('Observatory.html').write_text(page)
