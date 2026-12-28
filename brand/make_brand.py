# -*- coding: utf-8 -*-
"""Brand cases portfolio: coffee / lamps / fitness. PIL only, system fonts."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = r"C:\Users\user\portfolio\brand"
FONTS = r"C:\Windows\Fonts"

def F(name, size):
    p = os.path.join(FONTS, name)
    return ImageFont.truetype(p, size)

# font shortcuts
def georgia(s): return F("georgia.ttf", s)
def georgia_b(s): return F("georgiab.ttf", s)
def georgia_i(s): return F("georgiai.ttf", s)
def segoe(s): return F("segoeui.ttf", s)
def segoe_b(s): return F("segoeuib.ttf", s)
def segoe_l(s): return F("segoeuil.ttf", s)
def segoe_sb(s): return F("segoeuisl.ttf", s)
def arial(s): return F("arial.ttf", s)
def arial_b(s): return F("arialbd.ttf", s)

def text_w(draw, text, font):
    b = draw.textbbox((0,0), text, font=font)
    return b[2]-b[0]

def center_text(draw, cx, y, text, font, fill, spacing=0):
    if spacing == 0:
        w = text_w(draw, text, font)
        draw.text((cx-w/2, y), text, font=font, fill=fill)
        return w
    # letterspaced centered
    widths = []
    total = 0
    for ch in text:
        w = text_w(draw, ch, font)
        widths.append(w); total += w + spacing
    total -= spacing
    x = cx - total/2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + spacing
    return total

def left_text(draw, x, y, text, font, fill, spacing=0):
    if spacing == 0:
        draw.text((x, y), text, font=font, fill=fill); return
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=font, fill=fill)
        cx += text_w(draw, ch, font) + spacing

# ---------- icons ----------
def draw_mug(draw, cx, cy, s, body, coffee, steam):
    """Mug centered at cx,cy ; s = half-width scale factor (mug body width ~2*s)"""
    # handle first (body covers its ends)
    draw.arc([cx+0.45*s, cy-0.60*s, cx+1.85*s, cy+0.80*s], start=-75, end=115, fill=body, width=max(4,int(0.24*s)))
    # saucer
    draw.ellipse([cx-1.5*s, cy+1.35*s, cx+1.5*s, cy+1.65*s], fill=body)
    # body rounded rect
    draw.rounded_rectangle([cx-s, cy-0.9*s, cx+s, cy+1.2*s], radius=int(0.28*s), fill=body)
    # coffee top ellipse
    draw.ellipse([cx-0.82*s, cy-1.02*s, cx+0.82*s, cy-0.62*s], fill=coffee)
    draw.ellipse([cx-0.55*s, cy-0.92*s, cx+0.55*s, cy-0.70*s], fill=body)
    # heart / dot on mug (cream cutout circle)
    r = 0.22*s
    draw.ellipse([cx-r, cy+0.15*s-r, cx+r, cy+0.15*s+r], fill=coffee)
    # steam wavy lines
    for dx, phase in [(-0.45,0),(0.0,1.6),(0.45,3.0)]:
        pts=[]
        for i in range(21):
            t=i/20
            x = cx+dx*s + math.sin(t*5+phase)*0.16*s
            y = cy-1.35*s - t*1.0*s
            pts.append((x,y))
        draw.line(pts, fill=steam, width=max(3,int(0.11*s)), joint="curve")

def draw_pendant_lamp(draw, cx, top_y, shade_w, shade_h, drop, cord, shade, bulb, glow=False):
    # cord
    draw.line([(cx, top_y),(cx, top_y+drop)], fill=cord, width=6)
    draw.ellipse([cx-14, top_y-10, cx+14, top_y+18], fill=cord)
    y0 = top_y+drop
    # shade trapezoid
    draw.polygon([(cx-shade_w*0.28, y0),(cx+shade_w*0.28, y0),(cx+shade_w/2, y0+shade_h),(cx-shade_w/2, y0+shade_h)], fill=shade)
    # rim
    draw.line([(cx-shade_w/2, y0+shade_h),(cx+shade_w/2, y0+shade_h)], fill=bulb, width=8)
    # bulb
    r = shade_w*0.16
    by = y0+shade_h + r*0.9
    draw.ellipse([cx-r, by-r, cx+r, by+r], fill=bulb)
    # rays
    for ang in (-50,-25,0,25,50):
        a = math.radians(90+ang)
        x1 = cx+math.cos(a)*(r+14); y1 = by+math.sin(a)*(r+14)
        x2 = cx+math.cos(a)*(r+44); y2 = by+math.sin(a)*(r+44)
        draw.line([(x1,y1),(x2,y2)], fill=bulb, width=6)
    return by+r

def draw_dumbbell(draw, cx, cy, s, color, accent):
    # bar
    draw.rounded_rectangle([cx-2.2*s, cy-0.14*s, cx+2.2*s, cy+0.14*s], radius=int(0.12*s), fill=color)
    # plates
    for side in (-1,1):
        for off, h in [(1.55,1.15),(1.95,0.85)]:
            x = cx+side*off*s
            draw.rounded_rectangle([x-0.16*s, cy-h*s/2, x+0.16*s, cy+h*s/2], radius=int(0.10*s), fill=accent if off<1.7 else color)

def add_glow(img, cx, cy, radius, color, max_alpha=70):
    glow = Image.new("RGBA", img.size, (0,0,0,0))
    gd = ImageDraw.Draw(glow)
    for r in range(radius, 0, -10):
        a = int(max_alpha * (1 - r/radius))
        gd.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color+(a,))
    glow = glow.filter(ImageFilter.GaussianBlur(30))
    img.alpha_composite(glow) if img.mode=="RGBA" else None
    return img

def save(img, path):
    img.convert("RGB").save(path, "PNG")
    print(path, img.size)

# ================= COFFEE =================
C_CREAM = (247,239,230); C_BROWN=(75,46,31); C_CARAMEL=(182,125,78); C_LIGHT=(232,213,192); C_DARKBROWN=(58,36,23); C_WHITE=(255,252,248)

def coffee_logo1():
    img = Image.new("RGB",(1200,1200),C_CREAM); d=ImageDraw.Draw(img,"RGBA")
    # decorative dots border-ish
    for ang in range(0,360,30):
        a=math.radians(ang); x=600+math.cos(a)*470; y=600+math.sin(a)*470
        d.ellipse([x-5,y-5,x+5,y+5], fill=C_CARAMEL+(120,))
    draw_mug(d, 600, 430, 150, C_BROWN, C_CREAM, C_CARAMEL)
    center_text(d,600,720,"Тёплая кружка", georgia_b(96), C_BROWN)
    d.line([(420,860),(780,860)], fill=C_CARAMEL, width=4)
    center_text(d,600,890,"КОФЕЙНЯ  •  С 2019 ГОДА", segoe(34), C_CARAMEL, spacing=8)
    save(img, os.path.join(BASE,"coffee","logo-1.png"))

def coffee_logo2():
    img = Image.new("RGB",(1200,1200),(255,252,248)); d=ImageDraw.Draw(img)
    # thin frame
    d.rectangle([70,70,1130,1130], outline=C_CARAMEL, width=3)
    d.rectangle([90,90,1110,1110], outline=C_LIGHT, width=2)
    center_text(d,600,300,"кофейня", georgia_i(52), C_CARAMEL)
    center_text(d,600,400,"Тёплая", georgia_b(170), C_BROWN)
    center_text(d,600,580,"кружка", georgia_b(170), C_BROWN)
    # small mug glyph line ornament
    d.line([(340,800),(560,800)], fill=C_CARAMEL, width=3)
    d.line([(640,800),(860,800)], fill=C_CARAMEL, width=3)
    d.ellipse([585,785,615,815], fill=C_CARAMEL)
    center_text(d,600,850,"тепло в каждой чашке", georgia_i(44), C_DARKBROWN)
    save(img, os.path.join(BASE,"coffee","logo-2.png"))

def coffee_logo3():
    img = Image.new("RGB",(1200,1200),C_BROWN); d=ImageDraw.Draw(img,"RGBA")
    # badge circles
    d.ellipse([180,180,1020,1020], outline=C_CREAM, width=6)
    d.ellipse([215,215,985,985], outline=C_CARAMEL, width=3)
    # dots on circle
    for ang in range(0,360,15):
        a=math.radians(ang); x=600+math.cos(a)*403; y=600+math.sin(a)*403
        if ang%45==0: d.ellipse([x-7,y-7,x+7,y+7], fill=C_CARAMEL)
    draw_mug(d,600,520,120,C_CREAM,C_BROWN,C_CARAMEL)
    center_text(d,600,760,"ТЁПЛАЯ КРУЖКА", georgia_b(58), C_CREAM, spacing=4)
    center_text(d,600,845,"КОФЕЙНЯ • МОСКВА", segoe(30), C_CARAMEL, spacing=6)
    save(img, os.path.join(BASE,"coffee","logo-3.png"))

def coffee_visitka_front():
    img=Image.new("RGB",(1050,600),C_CREAM); d=ImageDraw.Draw(img,"RGBA")
    d.rectangle([0,0,1050,10], fill=C_CARAMEL)
    draw_mug(d,150,300,62,C_BROWN,C_CREAM,C_CARAMEL)
    d.line([(270,90),(270,510)], fill=C_LIGHT, width=3)
    left_text(d,320,110,"Тёплая кружка", georgia_b(62), C_BROWN)
    left_text(d,322,200,"кофейня  •  выпечка  •  с собой", segoe(30), C_CARAMEL, spacing=2)
    d.line([(322,280),(620,280)], fill=C_CARAMEL, width=3)
    left_text(d,322,340,"Анна Смирнова", georgia(40), C_DARKBROWN)
    left_text(d,322,395,"основатель и бариста", georgia_i(32), C_CARAMEL)
    rows=[("телефон","8 (___) ___-__-__"),("сайт","teplakruzhka.ru"),("адрес","ул. Ленина, 12")]
    y=460
    # single line contacts to fit 600 height - put compact
    left_text(d,55,520,"8 (___) ___-__-__      teplakruzhka.ru", segoe(28), C_BROWN)
    save(img, os.path.join(BASE,"coffee","visitka-front.png"))

def coffee_visitka_back():
    img=Image.new("RGB",(1050,600),C_BROWN); d=ImageDraw.Draw(img,"RGBA")
    for (x,y,r) in [(920,80,180),(80,540,220),(950,520,90)]:
        d.ellipse([x-r,y-r,x+r,y+r], outline=C_CARAMEL+(90,), width=3)
    draw_mug(d,525,240,90,C_CREAM,C_BROWN,C_CARAMEL)
    center_text(d,525,410,"тепло в каждой чашке", georgia_i(58), C_CREAM)
    center_text(d,525,495,"ТЁПЛАЯ КРУЖКА  •  КОФЕЙНЯ", segoe_b(28), C_CARAMEL, spacing=6)
    save(img, os.path.join(BASE,"coffee","visitka-back.png"))

def coffee_banner():
    img=Image.new("RGB",(1200,628),C_CREAM); d=ImageDraw.Draw(img,"RGBA")
    d.rectangle([820,0,1200,628], fill=C_BROWN)
    # circles deco on right
    for r in (260,190,120):
        d.ellipse([1010-r,314-r,1010+r,314+r], outline=C_CARAMEL+(160,), width=3)
    draw_mug(d,1010,314,110,C_CREAM,C_BROWN,C_CARAMEL)
    left_text(d,70,90,"КОФЕЙНЯ «ТЁПЛАЯ КРУЖКА»", segoe_b(30), C_CARAMEL, spacing=4)
    left_text(d,70,150,"Уют рядом.", georgia_b(84), C_BROWN)
    left_text(d,70,250,"Кофе с собой —", georgia_b(84), C_BROWN)
    left_text(d,70,350,"от 150 ₽", georgia_b(84), C_CARAMEL)
    left_text(d,72,470,"свежая выпечка  •  десерты  •  Wi-Fi", segoe(34), C_DARKBROWN)
    # button-like pill
    d.rounded_rectangle([70,530,430,585], radius=27, fill=C_BROWN)
    center_text(d,250,545,"зайти на кофе →", segoe_b(28), C_CREAM)
    save(img, os.path.join(BASE,"coffee","banner.png"))

# ================= LAMPS =================
L_GRAPHITE=(17,20,24); L_EMERALD=(18,160,122); L_EM_DARK=(11,122,95); L_GOLD=(201,168,106); L_CREAM=(242,239,233); L_GREY=(140,148,155)

def lamps_logo1():
    img=Image.new("RGBA",(1200,1200),L_GRAPHITE+(255,)); d=ImageDraw.Draw(img,"RGBA")
    add_glow(img,600,380,340,L_EMERALD,60); d=ImageDraw.Draw(img,"RGBA")
    draw_pendant_lamp(d,600,120,340,210,170,(90,98,105),L_EMERALD,L_GOLD)
    center_text(d,600,720,"лампы.ру", segoe_l(130), L_CREAM)
    # gold dot in ру - overlay small dot can't easily; add gold rule instead
    d.line([(430,890),(770,890)], fill=L_GOLD, width=4)
    center_text(d,600,920,"МАГАЗИН СВЕТА", segoe(32), L_GOLD, spacing=10)
    save(img, os.path.join(BASE,"lamps","logo-1.png"))

def lamps_logo2():
    img=Image.new("RGB",(1200,1200),L_CREAM); d=ImageDraw.Draw(img)
    d.rectangle([0,0,1200,14], fill=L_EMERALD)
    d.rectangle([0,1186,1200,1200], fill=L_GOLD)
    center_text(d,600,330,"лампы", segoe_l(190), L_GRAPHITE)
    # .ру in emerald - draw after measuring
    # second line gold small lamp glyph: simple bulb
    draw_pendant_lamp(d,600,640,200,110,40,(160,160,160),L_GRAPHITE,L_GOLD)
    center_text(d,600,880,".ру", georgia_b(80), L_EMERALD)
    center_text(d,600,1000,"свет как искусство", georgia_i(40), (90,90,90))
    save(img, os.path.join(BASE,"lamps","logo-2.png"))

def lamps_logo3():
    img=Image.new("RGBA",(1200,1200),L_EMERALD+(255,)); d=ImageDraw.Draw(img,"RGBA")
    d.ellipse([220,160,980,920], fill=L_GRAPHITE, outline=L_GOLD, width=6)
    d.ellipse([255,195,945,885], outline=(255,255,255,70), width=2)
    draw_pendant_lamp(d,600,260,300,180,150,(180,185,190),L_EMERALD,L_GOLD)
    center_text(d,600,940,"лампы.ру", segoe_b(72), (255,255,255))
    center_text(d,600,1030,"ПРЕМИАЛЬНЫЙ СВЕТ", segoe(28), L_GOLD, spacing=8)
    save(img, os.path.join(BASE,"lamps","logo-3.png"))

def lamps_visitka_front():
    img=Image.new("RGBA",(1050,600),L_GRAPHITE+(255,)); d=ImageDraw.Draw(img,"RGBA")
    d.rectangle([0,0,1050,8], fill=L_GOLD)
    d.rectangle([0,592,1050,600], fill=L_EMERALD)
    draw_pendant_lamp(d,180,90,210,130,110,(120,128,136),L_EMERALD,L_GOLD)
    d.line([(330,80),(330,520)], fill=(60,68,75), width=2)
    left_text(d,380,100,"лампы.ру", segoe_l(72), L_CREAM)
    left_text(d,382,195,"магазин света  •  дизайн-проекты", segoe(28), L_GOLD)
    left_text(d,382,300,"Игорь Власов", segoe_b(40), L_CREAM)
    left_text(d,382,355,"консультант по свету", segoe(30), L_GREY)
    left_text(d,60,510,"8 (___) ___-__-__    lamps.ru", segoe(28), L_CREAM)
    save(img, os.path.join(BASE,"lamps","visitka-front.png"))

def lamps_visitka_back():
    img=Image.new("RGBA",(1050,600),L_EM_DARK+(255,)); d=ImageDraw.Draw(img,"RGBA")
    # big lamp center-left
    draw_pendant_lamp(d,525,50,340,210,150,(200,210,205),L_GRAPHITE,L_GOLD)
    center_text(d,525,430,"свет как искусство", georgia_i(56), L_CREAM)
    center_text(d,525,510,"лампы.ру  •  скидка −30% по промокоду SVET", segoe(30), L_GOLD)
    save(img, os.path.join(BASE,"lamps","visitka-back.png"))

def lamps_banner():
    img=Image.new("RGBA",(1200,628),L_GRAPHITE+(255,)); d=ImageDraw.Draw(img,"RGBA")
    # emerald glow right
    add_glow(img,950,300,360,L_EMERALD,80); d=ImageDraw.Draw(img,"RGBA")
    for (x,y,r) in [(950,300,240),(950,300,170)]:
        d.ellipse([x-r,y-r,x+r,y+r], outline=L_GOLD+(140,), width=3)
    draw_pendant_lamp(d,950,90,280,180,130,(140,150,158),L_EMERALD,L_GOLD)
    left_text(d,70,85,"лампы.ру  •  премиум-свет", segoe_b(28), L_GOLD, spacing=2)
    left_text(d,70,140,"Свет, который", segoe_l(76), L_CREAM)
    left_text(d,70,230,"меняет комнату", segoe_b(76), L_CREAM)
    left_text(d,70,330,"скидка до −30%", segoe_b(84), L_GOLD)
    left_text(d,72,440,"подвесные  •  настольные  •  торшеры", segoe(32), L_GREY)
    d.rounded_rectangle([70,510,420,565], radius=8, fill=L_EMERALD)
    center_text(d,245,525,"выбрать лампу →", segoe_b(28), (255,255,255))
    save(img, os.path.join(BASE,"lamps","banner.png"))

# ================= FITNESS =================
F_BLACK=(10,10,10); F_LIME=(193,255,46); F_WHITE=(255,255,255); F_GREY=(138,138,138); F_DARK=(22,22,22)

def fitness_logo1():
    img=Image.new("RGB",(1200,1200),F_BLACK); d=ImageDraw.Draw(img,"RGBA")
    # diagonal stripes top-right corner
    for i in range(6):
        x=950+i*45
        d.polygon([(x,0),(x+22,0),(x-80,180),(x-102,180)], fill=F_LIME if i%2==0 else (40,40,40))
    draw_dumbbell(d,600,360,110,F_WHITE,F_LIME)
    center_text(d,600,580,"МАКСИМ СИЛА", arial_b(108), F_WHITE, spacing=2)
    d.rectangle([450,730,750,744], fill=F_LIME)
    center_text(d,600,780,"ПЕРСОНАЛЬНЫЙ ТРЕНЕР", segoe_b(34), F_LIME, spacing=8)
    center_text(d,600,850,"сила  •  выносливость  •  результат", segoe(34), F_GREY)
    save(img, os.path.join(BASE,"fitness","logo-1.png"))

def fitness_logo2():
    img=Image.new("RGB",(1200,1200),F_WHITE); d=ImageDraw.Draw(img)
    d.rectangle([0,0,1200,1200], outline=F_BLACK, width=18)
    left_text(d,120,180,"МАКСИМ", arial_b(190), F_BLACK)
    # lime slash + СИЛА
    d.polygon([(120,420),(340,420),(260,610),(120,610)], fill=F_LIME)
    left_text(d,380,405,"СИЛА", arial_b(190), F_BLACK)
    d.rectangle([120,660,1080,674], fill=F_BLACK)
    left_text(d,122,710,"ТРЕНЕР  •  ОНЛАЙН И В ЗАЛЕ", segoe_b(36), F_BLACK, spacing=3)
    left_text(d,122,790,"без воды. только работа.", segoe(36), (110,110,110))
    save(img, os.path.join(BASE,"fitness","logo-2.png"))

def fitness_logo3():
    img=Image.new("RGB",(1200,1200),F_LIME); d=ImageDraw.Draw(img)
    d.ellipse([200,180,1000,980], fill=F_BLACK, outline=F_BLACK, width=8)
    d.ellipse([235,215,965,915], outline=F_LIME, width=4)
    center_text(d,600,360,"МС", arial_b(260), F_WHITE)
    d.rectangle([480,640,720,656], fill=F_LIME)
    center_text(d,600,690,"МАКСИМ СИЛА", arial_b(54), F_LIME, spacing=3)
    center_text(d,600,770,"TRAINER  •  COACH", segoe_b(30), F_GREY, spacing=6)
    draw_dumbbell(d,600,870,45,F_WHITE,F_LIME)
    save(img, os.path.join(BASE,"fitness","logo-3.png"))

def fitness_visitka_front():
    img=Image.new("RGB",(1050,600),F_BLACK); d=ImageDraw.Draw(img,"RGBA")
    d.polygon([(0,600),(420,600),(180,0),(0,0)], fill=F_DARK)
    d.rectangle([0,0,1050,12], fill=F_LIME)
    draw_dumbbell(d,150,140,42,F_WHITE,F_LIME)
    left_text(d,60,240,"МАКСИМ СИЛА", arial_b(76), F_WHITE)
    left_text(d,62,335,"ПЕРСОНАЛЬНЫЙ ТРЕНЕР", segoe_b(32), F_LIME, spacing=3)
    left_text(d,62,400,"офлайн  •  онлайн  •  программы питания", segoe(30), F_GREY)
    left_text(d,60,500,"8 (___) ___-__-__    maxim-sila.ru", segoe_b(30), F_WHITE)
    # lime diagonal accent right
    d.polygon([(880,600),(1050,600),(1050,180),(950,180)], fill=F_LIME)
    save(img, os.path.join(BASE,"fitness","visitka-front.png"))

def fitness_visitka_back():
    img=Image.new("RGB",(1050,600),F_LIME); d=ImageDraw.Draw(img)
    left_text(d,60,70,"СИЛА", arial_b(190), F_BLACK)
    left_text(d,60,270,"— это привычка.", arial_b(64), F_BLACK)
    left_text(d,62,370,"Первая тренировка — 0 ₽. Запишись сегодня.", segoe(34), F_BLACK)
    draw_dumbbell(d,780,470,70,F_BLACK,F_WHITE)
    center_text(d,525,530,"МАКСИМ СИЛА  •  8 (___) ___-__-__", segoe_b(28), F_BLACK)
    save(img, os.path.join(BASE,"fitness","visitka-back.png"))

def fitness_banner():
    img=Image.new("RGB",(1200,628),F_BLACK); d=ImageDraw.Draw(img,"RGBA")
    # diagonal stripes
    for i in range(8):
        x=1020+i*40
        d.polygon([(x,0),(x+18,0),(x-120,628),(x-138,628)], fill=F_LIME if i%3==0 else (35,35,35))
    d.rectangle([60,55,88,210], fill=F_LIME)
    left_text(d,115,60,"МАКСИМ СИЛА  •  ТРЕНЕР", segoe_b(30), F_LIME, spacing=3)
    left_text(d,115,115,"ПЕРВАЯ", arial_b(108), F_WHITE)
    left_text(d,115,235,"ТРЕНИРОВКА", arial_b(108), F_WHITE)
    left_text(d,115,355,"0 ₽", arial_b(120), F_LIME)
    left_text(d,117,495,"запишись  •  без обязательств  •  онлайн и в зале", segoe(32), F_GREY)
    draw_dumbbell(d,920,520,60,F_WHITE,F_LIME)
    save(img, os.path.join(BASE,"fitness","banner.png"))

READMEs = {
"coffee": """# Тёплая кружка — кофейня

Вымышленный бренд кофейни. Тёплый, уютный образ: кремовый фон, коричневая «кофейная» графика, карамельный акцент, serif-заголовки с мягким характером.

## Палитра
- Кремовый фон `#F7EFE6`
- Коричневый основной `#4B2E1F`
- Тёмно-коричневый `#3A2417`
- Карамель `#B67D4E`
- Светлый беж `#E8D5C0`
- Тёплый белый `#FFFCF8`

## Шрифты
- Заголовки: Georgia Bold / Georgia Italic (serif)
- Текст и подписи: Segoe UI / Segoe UI Bold

## Файлы
- `logo-1.png` — значок (кружка с паром) + название
- `logo-2.png` — текстовый логотип в рамке
- `logo-3.png` — круглый знак на коричневом фоне
- `visitka-front.png` / `visitka-back.png` — визитка 90×50 мм (1050×600, 300 dpi)
- `banner.png` — баннер 1200×628 для соцсетей

## Цена-аналог (рынок)
- Логотип: 3 000–5 000 ₽
- Визитки (макет): 1 500 ₽
- Баннеры: по 500 ₽
""",
"lamps": """# лампы.ру — магазин ламп

Вымышленный бренд премиального магазина света. Тёмный графит, изумруд и золото: спокойная премиальная подача без крика.

## Палитра
- Графит `#111418`
- Изумруд `#12A07A`
- Тёмный изумруд `#0B7A5F`
- Золото `#C9A86A`
- Светлый фон `#F2EFE9`
- Серый текст `#8C949B`

## Шрифты
- Логотип / заголовки: Segoe UI Light / Bold (минимализм, строчные)
- Акценты и цитаты: Georgia Italic

## Файлы
- `logo-1.png` — подвесная лампа + название (тёмный фон)
- `logo-2.png` — текстовый логотип (светлый фон)
- `logo-3.png` — круглый знак (изумруд + графит)
- `visitka-front.png` / `visitka-back.png` — визитка 90×50 мм (1050×600, 300 dpi)
- `banner.png` — баннер 1200×628 для соцсетей

## Цена-аналог (рынок)
- Логотип: 3 000–5 000 ₽
- Визитки (макет): 1 500 ₽
- Баннеры: по 500 ₽
""",
"fitness": """# Максим Сила — фитнес-тренер

Вымышленный бренд персонального тренера. Тёмный фон, лаймовый акцент, жирный гротеск капсом — энергия и прямой призыв к действию.

## Палитра
- Чёрный фон `#0A0A0A`
- Лайм `#C1FF2E`
- Белый `#FFFFFF`
- Серый текст `#8A8A8A`
- Тёмная панель `#161616`

## Шрифты
- Заголовки: Arial Bold, капс
- Подписи: Segoe UI Bold / Segoe UI

## Файлы
- `logo-1.png` — штанга + имя капсом (тёмный фон)
- `logo-2.png` — текстовый логотип (светлый фон)
- `logo-3.png` — круглый знак «МС» (лайм + чёрный)
- `visitka-front.png` / `visitka-back.png` — визитка 90×50 мм (1050×600, 300 dpi)
- `banner.png` — баннер 1200×628 для соцсетей

## Цена-аналог (рынок)
- Логотип: 3 000–5 000 ₽
- Визитки (макет): 1 500 ₽
- Баннеры: по 500 ₽
""",
}

def main():
    for sub in ("coffee","lamps","fitness"):
        os.makedirs(os.path.join(BASE,sub), exist_ok=True)
    coffee_logo1(); coffee_logo2(); coffee_logo3(); coffee_visitka_front(); coffee_visitka_back(); coffee_banner()
    lamps_logo1(); lamps_logo2(); lamps_logo3(); lamps_visitka_front(); lamps_visitka_back(); lamps_banner()
    fitness_logo1(); fitness_logo2(); fitness_logo3(); fitness_visitka_front(); fitness_visitka_back(); fitness_banner()
    for sub, text in READMEs.items():
        p=os.path.join(BASE,sub,"README.md")
        with open(p,"w",encoding="utf-8") as f: f.write(text)
        print(p)
    # verify
    print("--- VERIFY ---")
    for sub in ("coffee","lamps","fitness"):
        d=os.path.join(BASE,sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".png"):
                p=os.path.join(d,fn)
                im=Image.open(p); sz=os.path.getsize(p)
                print(f"{sub}/{fn} {im.size[0]}x{im.size[1]} {sz} bytes {'OK' if sz>10240 else 'TOO SMALL'}")

if __name__=="__main__":
    main()
