from pathlib import Path
import json
cards=[s.split('|') for s in Path('film/chapters.tsv').read_text().splitlines()]
titles=[c[0] for c in cards]
sections={0:'W7-X magnetic geometry',6:'Fusion kinematics and neutron transport',13:'Molecular dynamics of tungsten cascades',20:'Defect production and survival',26:'Displacement dosimetry',32:'Transport in the baffle assembly',40:'Uncertainty and mechanical response',43:'Displacement dosimetry in tungsten'}
def section_id(k):
    i=max(q for q in sections if q<=k)
    return list(sections).index(i)+1,sections[i]
timing=json.loads(Path('film/timeline.json').read_text())
