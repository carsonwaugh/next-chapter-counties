"""Original code-drawn Christmas village, with no external asset dependencies."""
import math

def village_scene(lights=True):
    stars=''.join(f'<circle cx="{(i*137+31)%1400}" cy="{15+(i*53)%165}" r="{.7+i%3*.45}" fill="#e9e1c2" opacity="{.35+i%4*.16}"/>' for i in range(65))
    windows='';houses=''
    shops=[(65,180,130,110,'#783c45','THE BAKERY'),(235,166,140,124,'#365764','TOY SHOP'),(420,193,105,97,'#9a573c','COCOA'),(825,178,135,112,'#783c45','BOOKS'),(1005,162,150,128,'#365764','THE LODGE'),(1205,192,115,98,'#9a573c','POST OFFICE')]
    for x,y,w,h,c,label in shops:
        houses+=f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/><path d="M{x-12} {y+3}L{x+w/2} {y-57}L{x+w+12} {y+3}Z" fill="#dbe8e6"/><path d="M{x-3} {y+3}L{x+w/2} {y-45}L{x+w+3} {y+3}Z" fill="#243b43"/><rect x="{x+w*.72}" y="{y-47}" width="13" height="28" fill="{c}"/><rect x="{x+w/2-11}" y="{y+h-42}" width="22" height="42" rx="10" fill="#1a2d36"/><rect x="{x+8}" y="{y+9}" width="{w-16}" height="19" rx="3" fill="#192e36"/><text x="{x+w/2}" y="{y+22}" text-anchor="middle" fill="#f2dca4" font-family="Georgia,serif" font-size="10" letter-spacing="1">{label}</text></g>'
        for wx in [x+15,x+w-38]:
            windows+=f'<g class="glow"><rect x="{wx}" y="{y+42}" width="24" height="31" rx="9" fill="#f4c774"/><path d="M{wx+12} {y+42}v31M{wx} {y+57}h24" stroke="#634738" stroke-width="2"/></g>'
        if lights:
            houses+=''.join(f'<circle class="twinkle" cx="{x+9+i*(w-18)/8}" cy="{y+3}" r="2.4" fill="{["#ecb952","#d14c5c","#84b6a1"][i%3]}" style="animation-delay:-{i*.4}s"/>' for i in range(9))
    trees=''.join(f'<use href="#pine" transform="translate({x} {y}) scale({sc})"/>' for x,y,sc in [(18,210,.8),(370,216,.75),(770,205,.9),(1345,207,1),(1180,230,.65),(550,237,.55)])
    ornaments=''.join(f'<circle class="twinkle" cx="{650+math.sin(i*2.4)*(14+i*2.3)}" cy="{133+i*9}" r="4" fill="{["#f1c66c","#d74659","#83c5b2"][i%3]}" style="animation-delay:-{i*.3}s"/>' for i in range(17)) if lights else ''
    return f'''<div class="village-scene" role="img" aria-label="A Christmas village at night: glowing bakery, toy shop, cocoa stand, bookshop, lodge, post office, and a decorated tree in the town square."><svg viewBox="0 0 1400 355" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="night" x2="0" y2="1"><stop stop-color="#071829"/><stop offset="1" stop-color="#234958"/></linearGradient><radialGradient id="halo"><stop stop-color="#f5c76e" stop-opacity=".3"/><stop offset="1" stop-color="#f5c76e" stop-opacity="0"/></radialGradient><g id="pine"><path d="M0 0L-26 49H-18L-38 77H-26L-46 103H46L26 77H38L18 49H26Z" fill="#17473b"/><path d="M0 0L-20 40H20ZM-25 61L-36 76H36L25 61L0 67ZM-31 88L-44 102H44L31 88L0 94Z" fill="#cadddc"/><rect x="-4" y="103" width="8" height="18" fill="#665449"/></g></defs>
<rect width="1400" height="355" fill="url(#night)"/>{stars}<circle cx="1180" cy="49" r="24" fill="#f5e6be"/><circle cx="1189" cy="42" r="22" fill="#0c2333"/>
<path d="M0 215L170 74L295 183L400 102L555 213L720 112L870 195L1040 90L1250 218L1400 160V355H0Z" fill="#294757"/><path d="M130 111L170 74L213 112L181 104L171 92L156 110ZM360 137L400 102L445 137L411 129L400 119L385 135ZM990 128L1040 90L1085 126L1054 119L1040 104L1027 126Z" fill="#7794a0"/>
<path d="M0 284Q180 250 400 280T850 273T1400 280V355H0Z" fill="#cddedc"/>{trees}{houses}{windows}
<ellipse cx="650" cy="291" rx="123" ry="64" fill="url(#halo)"/><rect x="643" y="242" width="14" height="50" fill="#76533c"/><path d="M650 95L605 172H622L587 222H605L568 276H732L695 222H713L678 172H695Z" fill="#1b5c42"/><path d="M650 95L614 159H686ZM610 188L592 217H708L690 188L650 204ZM593 240L573 272H727L707 240L650 261Z" fill="#d3e6de"/>{ornaments}<path class="starshine" d="M650 75l5 13 14 1-11 9 3 14-11-8-12 8 4-14-12-9 15-1Z" fill="#f5d16f"/>
<g fill="#a7354c"><rect x="600" y="277" width="27" height="22" rx="2"/><rect x="671" y="275" width="29" height="24" rx="2"/></g><g fill="#d4ab55"><rect x="610" y="277" width="5" height="22"/><rect x="682" y="275" width="5" height="24"/></g><rect x="635" y="281" width="28" height="19" fill="#477b83"/><rect x="647" y="281" width="4" height="19" fill="#e7d4a3"/>
<path d="M0 333Q230 303 440 327T900 324T1400 330V355H0Z" fill="#f1f1e6"/>
<g transform="translate(315 280)"><circle cy="20" r="17" fill="#f3f1e7"/><circle cy="-1" r="12" fill="#fff8e8"/><rect x="-10" y="-20" width="20" height="13" fill="#1c333e"/><rect x="-15" y="-9" width="30" height="4" fill="#1c333e"/><path d="M3 -2l15 3-15 3" fill="#d17c3e"/><path d="M-11 8h22" stroke="#a7354c" stroke-width="6"/><circle cy="17" r="2" fill="#233d46"/><circle cy="25" r="2" fill="#233d46"/></g>
<g class="sleigh" fill="#dcb668"><path d="M0 3q18 18 40 0l-3 11H7Z"/><path d="M-2 20H44q8 0 8-8" fill="none" stroke="#dcb668" stroke-width="3"/><circle cx="65" cy="3" r="5"/><path d="M65 6l10 9m-10-9l-8 10m8-12l14-6m-2 0l2-8m-1 8l8-3" stroke="#dcb668" stroke-width="3" fill="none"/><path d="M37 8L60 3" fill="none" stroke="#dcb668"/></g>
</svg><div class="village-sign">THE NORTH STAR VILLAGE <span>Five wishes. One next chapter.</span></div></div>'''

CSS='''<style>
.stApp{background:#081c29;color:#f4ecd9;background-image:radial-gradient(#dce7e512 .8px,transparent .8px);background-size:26px 26px;}
[data-testid="stHeader"]{background:#081c29d9;}
[data-testid="stSidebar"]{background:#102c35;border-right:1px solid #d2ad5d55;}
h1,h2,h3{color:#f6ecd6!important;letter-spacing:-.025em;}h1{font-family:Georgia,serif!important;font-size:3.5rem!important;font-weight:500!important;line-height:1.12!important;}
.eyebrow{color:#dfba6c;font-size:14px;font-weight:700;letter-spacing:.17em;margin:14px 0 9px;}.hero-note{color:#c3d3d0;font-size:18px;max-width:850px;line-height:1.65;margin:10px 0 20px;}
.village-scene{border:1px solid #d0ab5a66;border-radius:18px;overflow:hidden;margin:20px 0;box-shadow:0 18px 60px #0004;}.village-scene svg{display:block;width:100%;height:auto;}.village-sign{text-align:center;padding:10px;background:#122d36;color:#e6c97f;font-size:14px;letter-spacing:.13em;}.village-sign span{color:#bfd0ca;letter-spacing:0;margin-left:20px;}
[data-testid="stMetric"]{background:#13323b;border:1px solid #d2ad5d44;border-top:3px solid #d2ad5d;border-radius:12px;padding:17px;}[data-testid="stMetricValue"]{color:#efd18b;}
.gift-row{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin:18px 0 22px;}.gift{position:relative;padding:18px 12px 14px;border-radius:10px;background:linear-gradient(110deg,#702c3b,#4a2835);border:1px solid #e6c48266;text-align:center;}.gift:nth-child(even){background:linear-gradient(110deg,#1e5147,#173d3b);}.gift:before{content:'';position:absolute;top:0;left:47%;width:6%;height:9px;background:#e7c77c;}.gift b{display:block;color:#f7e8c3;font-size:16px;margin-bottom:6px;}.gift small{color:#e1d7c5;font-size:13px;}
.twinkle{animation:twinkle 3s ease-in-out infinite;}.starshine{filter:drop-shadow(0 0 9px #f5d16f);animation:twinkle 4s ease-in-out infinite;}.glow{filter:drop-shadow(0 0 5px #f3bc6360);}.sleigh{animation:sleigh 32s linear infinite;transform:translate(250px,65px);}@keyframes twinkle{50%{opacity:.35;}}@keyframes sleigh{from{transform:translate(-100px,75px);}to{transform:translate(1450px,24px);}}
.snowfall{position:fixed;inset:0;pointer-events:none;z-index:2;overflow:hidden;}.snowfall span{position:absolute;top:-30px;color:#dce8e5;opacity:.35;animation:fall 20s linear infinite;}@keyframes fall{to{transform:translate(45px,105vh);}}
@media(prefers-reduced-motion:reduce){.snowfall{display:none;}.twinkle,.starshine,.sleigh{animation:none;}.sleigh{transform:translate(840px,58px);}}
@media(max-width:760px){h1{font-size:2.3rem!important;}.gift-row{grid-template-columns:repeat(2,1fr);}.gift:last-child{grid-column:span 2;}.village-sign span{display:block;margin:4px 0 0;}.village-scene svg{min-height:130px;}.hero-note{font-size:16px;}}
</style>'''
