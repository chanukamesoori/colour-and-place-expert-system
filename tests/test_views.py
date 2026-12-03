from xml.etree import ElementTree as ET
from app.views import room_svg,swatches
import pytest

def test_svg_surfaces_and_accessibility(candidates):
 svg=room_svg(candidates[0].colors,'<script>Preview</script>');root=ET.fromstring(svg)
 ids={n.get('id'):n for n in root.iter() if n.get('id')}
 assert {'ceiling','left-wall','right-wall','back-wall','floor','window','furniture'}<=ids.keys()
 assert ids['back-wall'].get('fill')==candidates[0].colors['wall']
 assert '<script>' not in svg and 'Conceptual' in svg

def test_invalid_colour_never_enters_html():
 with pytest.raises(ValueError):swatches({'wall':'red; background:url(https://example.com)'})
