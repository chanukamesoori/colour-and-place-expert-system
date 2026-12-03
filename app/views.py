"""Reusable local HTML/SVG components. No expert decisions or remote assets."""
from html import escape
from hashlib import sha256
from .colour_math import validate_hex
from .data import ROOT

CSS='<style>'+(ROOT/'app/assets/studio.css').read_text()+'</style>'
ROOM_TYPES=('living_room','bedroom','kitchen','office','bathroom')
STUDIO_COLORS={'wall':'#E5E5D4','ceiling':'#F3EEE4','floor':'#BA9879','accent':'#70806A'}

def swatches(colors):
    items=[]
    for role,color in colors.items():
        color=validate_hex(color);name=escape(str(role).replace('_',' ').title())
        rgb=', '.join(str(int(color[i:i+2],16)) for i in (1,3,5))
        items.append(f'<details class="colour-chip"><summary aria-label="Inspect {name} {color}"><span class="pigment" style="background:{color}"></span><span class="chip-label"><b>{name}</b><br>{color}</span></summary><div class="chip-detail">sRGB: {rgb}<br>Digital reference only.</div></details>')
    return '<div class="palette-strip">'+''.join(items)+'</div>'

def room_svg(colors, label='Room concept', room_type='living_room', selected_surface=None, instance='', accent_wall=False):
    """Five schematic templates; changing template never changes consultation facts."""
    if room_type not in ROOM_TYPES:raise ValueError('Unsupported visual room template')
    c={k:validate_hex(colors[k]) for k in ('wall','ceiling','floor','accent')}
    if selected_surface not in (None,*c):raise ValueError('Unsupported surface')
    uid=sha256((label+room_type+str(c)+instance).encode()).hexdigest()[:10]
    def surface(sid,role,path):
        stroke='#A9573C' if role==selected_surface else '#687469'
        width=4 if role==selected_surface else 1
        return f'<path id="{sid}" data-surface="{role}" fill="{c[role]}" d="{path}" stroke="{stroke}" stroke-width="{width}" tabindex="0" role="img" aria-label="{sid.replace("-"," ")} {c[role]}"><title>{sid.replace("-"," ").title()} · {c[role]}</title></path>'
    furniture={
      'living_room':f'''<ellipse cx="418" cy="365" rx="147" ry="36" fill="#ece7d9" stroke="none"/>
      <g fill="{c['accent']}"><rect x="307" y="260" width="210" height="77" rx="10"/><path d="M297 295Q287 295 287 308V342H537V309Q537 295 527 295H517V321H307V295Z"/><path d="M304 342V354M519 342V354"/><path d="M375 265V318M447 265V318" stroke-opacity=".35"/></g>
      <ellipse cx="412" cy="365" rx="55" ry="17" fill="#cfb493"/><path d="M373 368V387M451 368V387"/><ellipse cx="418" cy="360" rx="12" ry="5" fill="#e9e1d1"/>
      <rect x="338" y="173" width="100" height="59" fill="#f4efdf"/><path d="M349 221L371 187L392 207L419 185L428 221Z" fill="{c['accent']}" stroke="none"/>''',
      'bedroom':f'''<ellipse cx="415" cy="374" rx="148" ry="35" fill="#ebe5d5" stroke="none"/>
      <rect x="322" y="236" width="178" height="83" rx="8" fill="{c['accent']}"/><path d="M329 278H493L537 377H286Z" fill="#eee7d9"/><path d="M305 328H516L537 377H286Z" fill="{c['accent']}"/><path d="M286 377V392H537V377" fill="#b49a7e"/><rect x="339" y="265" width="66" height="27" rx="9" fill="#fcf6e9"/><rect x="416" y="265" width="66" height="27" rx="9" fill="#fcf6e9"/>
      <rect x="253" y="283" width="50" height="52" fill="#ba9878"/><path d="M279 283V255M260 255H298L290 235H267Z" fill="#eee2c7"/>''',
      'kitchen':f'''<path d="M253 255H549V330H253Z" fill="{c['accent']}"/><path d="M245 249H557V261H245Z" fill="#e7e3d8"/><path d="M323 263V329M397 263V329M471 263V329"/><rect x="261" y="170" width="113" height="61" fill="{c['accent']}"/><rect x="430" y="170" width="113" height="61" fill="{c['accent']}"/><path d="M317 170V230M486 170V230"/><ellipse cx="303" cy="254" rx="25" ry="4" fill="#a6b7b3"/><path d="M310 253V235Q310 223 298 230" fill="none"/>
      <path d="M338 324H508L536 349H319Z" fill="#ebe8dc"/><path d="M319 349H536V405H319Z" fill="{c['accent']}"/><path d="M389 351V403M464 351V403"/>''',
      'office':f'''<path d="M281 279H519L548 303H257Z" fill="#c4a17b"/><path d="M275 303V368M530 303V368" stroke-width="5"/><rect x="349" y="218" width="94" height="57" rx="3" fill="#354f49"/><rect x="356" y="225" width="80" height="42" fill="#becbc0"/><path d="M394 275V285M379 285H409"/><path d="M331 294H451"/>
      <rect x="364" y="307" width="72" height="65" rx="13" fill="{c['accent']}"/><path d="M353 366H448V382H353Z" fill="{c['accent']}"/><path d="M400 382V407M374 407H426"/>
      <rect x="534" y="200" width="44" height="114" fill="#c4a17b"/><path d="M538 233H574M538 269H574"/>''',
      'bathroom':f'''<path d="M265 301H443Q463 301 461 319L452 350Q448 362 434 362H282Q269 362 266 347L258 319Q254 301 265 301Z" fill="#f8f5eb"/><ellipse cx="359" cy="302" rx="98" ry="15" fill="#d6e2dc"/><path d="M266 300V275Q266 262 278 270" fill="none"/>
      <rect x="477" y="267" width="76" height="81" fill="{c['accent']}"/><ellipse cx="515" cy="266" rx="42" ry="9" fill="#f4f1e8"/><path d="M520 264V247"/><rect x="485" y="175" width="60" height="70" rx="24" fill="#c5d8d3"/>
      <path d="M223 345H576M241 368H606" stroke-opacity=".2"/><rect x="357" y="388" width="102" height="22" rx="8" fill="{c['accent']}"/>'''}[room_type]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 470" role="img" aria-labelledby="room-title-{uid} room-desc-{uid}">
<title id="room-title-{uid}">{escape(label)} · {room_type.replace('_',' ')}</title><desc id="room-desc-{uid}">Conceptual room illustration, not a physically accurate lighting simulation. Wall {c['wall']}, ceiling {c['ceiling']}, floor {c['floor']}, furniture and door accent {c['accent']}.</desc>
<style>path[data-surface]:focus{{outline:none;stroke:#a9573c;stroke-width:5}}path[data-surface]:hover{{stroke:#a9573c;stroke-width:3}}</style>
<rect width="800" height="470" rx="16" fill="#e9ecdf"/>
<g stroke-linejoin="round" stroke-linecap="round">
{surface('ceiling','ceiling','M42 38H758L590 134H210Z')}
{surface('left-wall','wall','M42 38L210 134V331L42 434Z')}
{surface('right-wall','wall','M758 38L590 134V331L758 434Z')}
{surface('back-wall','accent' if accent_wall else 'wall','M210 134H590V331H210Z')}
{surface('floor','floor','M42 434L210 331H590L758 434Z')}
<path d="M210 134L42 38V434L210 331Z" fill="#233b2f" opacity=".035"/>
<g id="window" stroke="#617b70" stroke-width="1.5"><path d="M78 151L174 190V290L78 307Z" fill="#d7e5de"/><path d="M88 293L112 257L133 278L164 240V288Z" fill="#94aa87" stroke="none"/><path d="M126 172V298M78 232L174 239"/><path d="M72 145L180 187" stroke="#eee9dc" stroke-width="6"/></g>
<g id="door" stroke="#586e61"><path data-surface="accent" d="M639 190L700 166V377L639 342Z" fill="{c['accent']}"/><path d="M647 195L691 179V355L647 333Z" fill="none" stroke-opacity=".4"/><circle cx="650" cy="279" r="3" fill="#e9d5b2"/><title>Door / accent · {c['accent']}</title></g>
<g id="furniture" stroke="#687469" stroke-width="1.3">{furniture}</g>
<g stroke="#62775d" stroke-width="2.3" fill="#8ba17c"><path d="M220 363V290M220 321Q192 315 199 292Q223 295 220 321M221 337Q249 327 241 307Q222 311 221 337"/><path d="M204 350H238L232 377H211Z" fill="#bc8668" stroke="#8b6950"/></g>
</g><text x="400" y="457" text-anchor="middle" font-family="Arial,sans-serif" font-size="10" fill="#3d584a">Conceptual illustration · no physical lighting simulation</text></svg>'''
