import pygame, random, array, json, os

pygame.init()
try: screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
except: screen = pygame.display.set_mode((720, 1280))
W, H = screen.get_size()
clock = pygame.time.Clock()
font = pygame.font.SysFont('sans', max(24, int(W * 0.075)), bold=True)
s_font = pygame.font.SysFont('sans', max(16, int(W * 0.038)), bold=True)
tiny_font = pygame.font.Font(None, 24)

def make_snd(f1, f2, dur, noise=False, vol=0.2):
    try:
        n, buf, ph = int(22050 * dur), array.array("h"), 0.0
        for i in range(n):
            t = i / n
            ph += (f1 + (f2 - f1) * t) / 22050
            v = random.uniform(-1, 1) if noise else (1.0 if (ph % 1) < 0.5 else -1.0)
            buf.append(int(v * (1 - t) * vol * 32767))
        return pygame.mixer.Sound(buffer=buf)
    except:
        return None

s_thw = make_snd(650, 220, 0.06, False, 0.12)
s_hit = make_snd(280, 60, 0.09, True, 0.25)
s_ult = make_snd(300, 900, 0.25)
s_bss = make_snd(140, 55, 0.45)
s_los = make_snd(320, 75, 0.45)

def play(s):
    if s: s.play()

SAVE_F = os.path.join(os.environ.get("ANDROID_PRIVATE", os.path.expanduser("~")), "save.json")

pts, dmg, cost, bonus, bcost, frate, fcost, has_skill = 0, 1, 10, 1, 100, 18, 35, False
try:
    with open(SAVE_F) as f:
        d = json.load(f)
        pts, dmg, cost = d.get("p", 0), d.get("d", 1), d.get("c", 10)
        bonus, bcost = d.get("b", 1), max(100, d.get("bc", 100))
        frate, fcost, has_skill = d.get("fr", 18), max(35, d.get("fc", 35)), d.get("s", False)
except:
    pass

def save_g():
    try:
        with open(SAVE_F, "w") as f:
            json.dump({"p": pts, "d": dmg, "c": cost, "b": bonus, "bc": bcost, "fr": frate, "fc": fcost, "s": has_skill}, f)
    except:
        pass

pw, ph = int(W * 0.11), int(W * 0.22)
es, kw, kh = int(W * 0.13), max(12, int(W * 0.03)), int(H * 0.045)
bs, ps, boss_s = int(W * 0.2), int(W * 0.13), int(W * 0.36)

skill_btn = pygame.Rect(W - bs - int(W * 0.04), H - bs - int(H * 0.04), bs, bs)
pause_btn = pygame.Rect(W - ps - int(W * 0.04), int(H * 0.05), ps, ps)
play_btn = pygame.Rect(W // 2 - int(W * 0.3), H // 2 - int(H * 0.02), int(W * 0.6), int(H * 0.09))
upg_btn = pygame.Rect(W // 2 - int(W * 0.28), H // 2 + int(H * 0.09), int(W * 0.56), int(H * 0.075))

upg_win = pygame.Rect(int(W * 0.06), int(H * 0.14), int(W * 0.88), int(H * 0.72))
gap = int(W * 0.04)
cw = (upg_win.w - gap * 3) // 2
ch = int(H * 0.21)
gx0, gy0 = upg_win.x + gap, upg_win.y + int(H * 0.11)
dmg_btn = pygame.Rect(gx0, gy0, cw, ch)
bon_btn = pygame.Rect(gx0 + cw + gap, gy0, cw, ch)
spd_btn = pygame.Rect(gx0, gy0 + ch + gap, cw, ch)
skl_btn = pygame.Rect(gx0 + cw + gap, gy0 + ch + gap, cw, ch)
close_btn = pygame.Rect(gx0, upg_win.bottom - int(H * 0.09), cw, int(H * 0.065))
rst_btn = pygame.Rect(gx0 + cw + gap, upg_win.bottom - int(H * 0.09), cw, int(H * 0.065))
def make_board():
    t = pygame.Surface((32, 56))
    t.fill((185, 128, 68))
    pygame.draw.rect(t, (115, 72, 38), (0, 0, 32, 56), 1)
    pygame.draw.rect(t, (150, 98, 48), (2, 2, 28, 52), 1)
    for x in (5, 11, 16, 21, 27): pygame.draw.line(t, (168, 112, 56), (x, 3), (x, 53), 1)
    pygame.draw.line(t, (135, 85, 40), (6, 16), (17, 17), 1)
    pygame.draw.line(t, (135, 85, 40), (13, 35), (26, 34), 1)
    return pygame.transform.scale(t, (W, H))

def make_cucumber():
    t = pygame.Surface((8, 16), pygame.SRCALPHA)
    pygame.draw.ellipse(t, (35, 130, 35), (1, 1, 6, 14))
    pygame.draw.ellipse(t, (75, 190, 55), (2, 2, 3, 11))
    for p in ((2, 4), (3, 10)): t.set_at(p, (160, 240, 100))
    return pygame.transform.scale(t, (pw, ph))

def make_tomato():
    t = pygame.Surface((12, 12), pygame.SRCALPHA)
    pygame.draw.circle(t, (200, 25, 25), (6, 6), 5)
    pygame.draw.circle(t, (245, 75, 55), (4, 5), 2)
    pygame.draw.line(t, (30, 160, 30), (4, 1), (8, 1), 1)
    return pygame.transform.scale(t, (es, es))

def make_mayo():
    t = pygame.Surface((12, 16), pygame.SRCALPHA)
    pygame.draw.rect(t, (245, 245, 235), (2, 3, 8, 12))
    pygame.draw.rect(t, (35, 95, 200), (3, 6, 6, 5))
    pygame.draw.rect(t, (220, 40, 40), (5, 1, 2, 2))
    return pygame.transform.scale(t, (int(es * 0.9), int(es * 1.25)))

def make_oil():
    t = pygame.Surface((10, 18), pygame.SRCALPHA)
    pygame.draw.rect(t, (245, 195, 30), (2, 5, 6, 12))
    pygame.draw.rect(t, (255, 235, 110), (3, 6, 2, 9))
    pygame.draw.rect(t, (230, 95, 25), (4, 1, 2, 4))
    return pygame.transform.scale(t, (int(es * 0.8), int(es * 1.4)))

def make_boss():
    t = pygame.Surface((20, 20), pygame.SRCALPHA)
    pygame.draw.circle(t, (25, 115, 35), (10, 10), 9)
    for sx in (6, 10, 14): pygame.draw.line(t, (15, 65, 20), (sx, 3), (sx, 17), 1)
    pygame.draw.circle(t, (85, 185, 75), (7, 7), 2)
    return pygame.transform.scale(t, (boss_s, boss_s))

def make_knife():
    t = pygame.Surface((6, 14), pygame.SRCALPHA)
    pygame.draw.rect(t, (200, 210, 220), (2, 1, 2, 8))
    pygame.draw.line(t, (90, 90, 100), (1, 9), (4, 9), 1)
    pygame.draw.rect(t, (110, 60, 30), (2, 10, 2, 4))
    return pygame.transform.scale(t, (kw, kh))

def make_upg_icons():
    sz = int(min(cw, ch) * 0.42)
    res = []
    t = pygame.Surface((12, 12), pygame.SRCALPHA)
    pygame.draw.rect(t, (220, 230, 240), (5, 1, 2, 7))
    pygame.draw.rect(t, (90, 90, 100), (3, 7, 6, 1))
    pygame.draw.rect(t, (110, 60, 30), (5, 8, 2, 3))
    res.append(pygame.transform.scale(t, (sz, sz)))
    t = pygame.Surface((12, 12), pygame.SRCALPHA)
    pygame.draw.circle(t, (240, 180, 30), (6, 6), 5)
    pygame.draw.circle(t, (255, 230, 90), (6, 6), 3)
    res.append(pygame.transform.scale(t, (sz, sz)))
    t = pygame.Surface((12, 12), pygame.SRCALPHA)
    pygame.draw.polygon(t, (80, 200, 255), [(7, 1), (3, 6), (6, 6), (5, 11), (9, 6), (6, 6)])
    res.append(pygame.transform.scale(t, (sz, sz)))
    t = pygame.Surface((12, 12), pygame.SRCALPHA)
    for kx in (2, 5, 8):
        pygame.draw.rect(t, (230, 240, 250), (kx, 2, 2, 6))
        pygame.draw.rect(t, (230, 95, 30), (kx, 8, 2, 3))
    res.append(pygame.transform.scale(t, (sz, sz)))
    return res
def make_icon(ready):
    t = pygame.Surface((16, 16), pygame.SRCALPHA)
    pygame.draw.rect(t, (255, 235, 110) if ready else (40, 40, 48), (1, 2, 14, 13))
    pygame.draw.rect(t, (230, 95, 30) if ready else (65, 65, 75), (2, 3, 12, 11))
    if ready:
        for kx in (4, 7, 10):
            pygame.draw.rect(t, (230, 240, 250), (kx, 4, 2, 5))
            pygame.draw.rect(t, (70, 35, 20), (kx, 10, 2, 3))
    return pygame.transform.scale(t, (bs, bs))

def make_pause_icon(p):
    t = pygame.Surface((14, 14), pygame.SRCALPHA)
    pygame.draw.rect(t, (115, 72, 38), (1, 1, 12, 12))
    pygame.draw.rect(t, (220, 175, 110), (2, 2, 10, 10))
    if not p:
        pygame.draw.rect(t, (90, 50, 20), (4, 4, 2, 6))
        pygame.draw.rect(t, (90, 50, 20), (8, 4, 2, 6))
    else:
        pygame.draw.polygon(t, (90, 50, 20), [(5, 4), (5, 10), (10, 7)])
    return pygame.transform.scale(t, (ps, ps))

def make_score_surf(val):
    raw = tiny_font.render(str(val), False, (125, 80, 40))
    scale = max(6, int(W * 0.015))
    big = pygame.transform.scale(raw, (raw.get_width() * scale, raw.get_height() * scale))
    return big, big.get_rect(center=(W // 2, H // 2))

def draw_btn(rect, color, text, tcol=(90, 50, 20), big_f=False):
    pygame.draw.rect(screen, (115, 72, 38), rect)
    pygame.draw.rect(screen, color, rect.inflate(-8, -8))
    lbl = (font if big_f else s_font).render(text, True, tcol)
    screen.blit(lbl, lbl.get_rect(center=rect.center))

def draw_card(rect, color, title, sub, icon):
    pygame.draw.rect(screen, (115, 72, 38), rect)
    pygame.draw.rect(screen, color, rect.inflate(-8, -8))
    t1 = s_font.render(title, True, (90, 50, 20))
    screen.blit(t1, t1.get_rect(center=(rect.centerx, rect.y + int(rect.h * 0.18))))
    screen.blit(icon, icon.get_rect(center=(rect.centerx, rect.centery)))
    tag = pygame.Rect(rect.x + 10, rect.bottom - int(rect.h * 0.26), rect.w - 20, int(rect.h * 0.21))
    pygame.draw.rect(screen, (115, 72, 38), tag)
    t2 = s_font.render(sub, True, (255, 235, 110))
    screen.blit(t2, t2.get_rect(center=tag.center))

bg_img, cuc_img, boss_img, knf_img = make_board(), make_cucumber(), make_boss(), make_knife()
en_imgs = [make_tomato(), make_mayo(), make_oil()]
en_cols = [[(220,20,20),(255,210,80)], [(250,250,240),(210,220,245)], [(250,205,35),(255,235,110)]]
upg_icons = make_upg_icons()
ico_ok, ico_cd = make_icon(True), make_icon(False)
ico_p0, ico_p1 = make_pause_icon(False), make_pause_icon(True)
ov_pause = pygame.Surface((W, H), pygame.SRCALPHA); ov_pause.fill((20, 10, 5, 140))
ov_over = pygame.Surface((W, H), pygame.SRCALPHA); ov_over.fill((20, 10, 5, 160))

tp_surf = font.render("PAUSED", True, (255, 235, 110))
tp_rect = tp_surf.get_rect(center=(W // 2, H // 2))
ttl_surf = font.render("ОГУРЕЦ VS ПОМИДОР", True, (255, 235, 110))
ttl_rect = ttl_surf.get_rect(center=(W // 2, H // 2 - int(H * 0.14)))
t_lose = font.render("ОПУСТИЛИ В ТАРЕЛКУ", True, (240, 60, 60))
t_lose_r = t_lose.get_rect(center=(W // 2, H // 2 - int(H * 0.06)))
t_tap = s_font.render("Нажми мимо для рестарта", True, (255, 255, 255))
t_tap_r = t_tap.get_rect(center=(W // 2, H // 2 + int(H * 0.01)))

def reset():
    p = pygame.Rect(W // 2 - pw // 2, H - int(H * 0.25), pw, ph)
    return p, [], [], [], 0, 0, 0, False, False, float(p.centerx), float(p.centerx), None, 0, 0, 3

player, knives, enemies, splatters, score, e_timer, cd, over, show_upg, tx, cx, boss, b_kills, b_lvl, tom_hp = reset()
s_timer, touching, paused, started, run = 0, False, False, False, True
cached_score, score_img = -1, make_score_surf(0)
while run:
    clock.tick(60)
    screen.blit(bg_img, (0, 0))
    if started:
        if score != cached_score:
            cached_score = score
            score_img = make_score_surf(score)
        screen.blit(score_img[0], score_img[1])

    for e in pygame.event.get():
        if e.type == pygame.QUIT: run = False
        if e.type == pygame.MOUSEBUTTONDOWN:
            if not started:
                if show_upg:
                    if close_btn.collidepoint(e.pos): show_upg = False
                    elif rst_btn.collidepoint(e.pos):
                        pts, dmg, cost, bonus, bcost, frate, fcost, has_skill = 0, 1, 10, 1, 100, 18, 35, False
                        save_g(); play(s_los)
                    elif dmg_btn.collidepoint(e.pos) and pts >= cost:
                        pts -= cost; dmg += 1; cost = int(cost * 2.2); play(s_ult); save_g()
                    elif bon_btn.collidepoint(e.pos) and pts >= bcost:
                        pts -= bcost; bonus += 1; bcost = int(bcost * 2.0); play(s_ult); save_g()
                    elif spd_btn.collidepoint(e.pos) and frate > 4 and pts >= fcost:
                        pts -= fcost; frate -= 2; fcost = int(fcost * 2.1); play(s_ult); save_g()
                    elif skl_btn.collidepoint(e.pos) and not has_skill and pts >= 1000:
                        pts -= 1000; has_skill = True; play(s_ult); save_g()
                elif play_btn.collidepoint(e.pos):
                    started = True; touching = True; tx, _ = e.pos; play(s_ult)
                elif upg_btn.collidepoint(e.pos): show_upg = True
            elif over:
                if show_upg:
                    if close_btn.collidepoint(e.pos): show_upg = False
                    elif rst_btn.collidepoint(e.pos):
                        pts, dmg, cost, bonus, bcost, frate, fcost, has_skill = 0, 1, 10, 1, 100, 18, 35, False
                        save_g(); play(s_los)
                        player, knives, enemies, splatters, score, e_timer, cd, over, show_upg, tx, cx, boss, b_kills, b_lvl, tom_hp = reset()
                    elif dmg_btn.collidepoint(e.pos) and pts >= cost:
                        pts -= cost; dmg += 1; cost = int(cost * 2.2); play(s_ult); save_g()
                    elif bon_btn.collidepoint(e.pos) and pts >= bcost:
                        pts -= bcost; bonus += 1; bcost = int(bcost * 2.0); play(s_ult); save_g()
                    elif spd_btn.collidepoint(e.pos) and frate > 4 and pts >= fcost:
                        pts -= fcost; frate -= 2; fcost = int(fcost * 2.1); play(s_ult); save_g()
                    elif skl_btn.collidepoint(e.pos) and not has_skill and pts >= 1000:
                        pts -= 1000; has_skill = True; play(s_ult); save_g()
                elif upg_btn.collidepoint(e.pos): show_upg = True
                else: player, knives, enemies, splatters, score, e_timer, cd, over, show_upg, tx, cx, boss, b_kills, b_lvl, tom_hp = reset()
            elif pause_btn.collidepoint(e.pos):
                paused = not paused; touching = False
            elif not paused:
                if has_skill and skill_btn.collidepoint(e.pos) and cd == 0:
                    for i in range(15): knives.append(pygame.Rect(i*(W//15)+(W//30)-kw//2, H-int(H*.12), kw, kh))
                    cd = 1800; play(s_ult)
                else:
                    touching = True; tx, _ = e.pos
        elif e.type == pygame.MOUSEMOTION and touching and not paused and started: tx, _ = e.pos
        elif e.type == pygame.MOUSEBUTTONUP: touching = False
    if started and not over and not paused:
        if cd > 0: cd -= 1
        cx += (tx - cx) * 0.48
        player.centerx = round(cx); player.clamp_ip(screen.get_rect()); cx = float(player.centerx)
        if touching:
            s_timer += 1
            if s_timer >= frate:
                knives.append(pygame.Rect(player.centerx - kw // 2, player.top - kh, kw, kh))
                s_timer = 0; play(s_thw)
        if b_kills >= 50 and boss is None:
            b_kills = 0; b_max = 28 + b_lvl * 15
            boss = [pygame.Rect(W // 2 - boss_s // 2, -boss_s, boss_s, boss_s), b_max, b_max]
            play(s_bss)
        if boss is None:
            e_timer += 1
            if e_timer >= max(18, 35 - b_lvl * 3):
                et = 0 if (b_lvl == 0 and b_kills < 15) else (random.choices([0, 1], weights=[70, 30])[0] if b_lvl == 0 else random.choices([0, 1, 2], weights=[55, 25, 20])[0])
                img = en_imgs[et]
                ehp = tom_hp if et == 0 else (int(tom_hp * 1.5) if et == 1 else max(1, tom_hp // 2))
                esp = 1.0 if et == 0 else (0.75 if et == 1 else 1.45)
                enemies.append([pygame.Rect(random.randint(0, max(1, W - img.get_width())), -img.get_height(), img.get_width(), img.get_height()), ehp, et, esp])
                e_timer = 0
        for k in knives[:]:
            k.y -= max(10, int(H * 0.018))
            if k.bottom < 0: knives.remove(k)
        if boss is not None:
            br, bh, bm = boss
            br.y += max(1, int(H * 0.0018))
            if br.colliderect(player) or br.top > H: over = True; play(s_los); save_g()
            for k in knives[:]:
                if br.colliderect(k):
                    knives.remove(k); bh -= dmg; boss[1] = bh; play(s_hit)
                    for _ in range(6): splatters.append({"x": float(k.centerx), "y": float(br.bottom-10), "vx": random.uniform(-6,6), "vy": random.uniform(-4,5), "s": random.randint(6,11), "l": 18, "c": random.choice([(225,35,55),(40,150,45)])})
                    if bh <= 0:
                        for _ in range(25): splatters.append({"x": float(br.centerx), "y": float(br.centery), "vx": random.uniform(-10,10), "vy": random.uniform(-10,8), "s": random.randint(8,16), "l": 26, "c": (225,35,55)})
                        score += bonus; pts += bonus; b_lvl += 1; tom_hp += 2; boss = None; break
        base_v = max(4, int(H * 0.007)) + min(6, b_lvl)
        for en in enemies[:]:
            er, ehp, et, esp = en
            er.y += max(2, int(base_v * esp))
            if (er.colliderect(player) or er.top > H) and not over: over = True; play(s_los); save_g()
            for k in knives[:]:
                if er.colliderect(k):
                    knives.remove(k); ehp -= dmg; en[1] = ehp; play(s_hit)
                    if ehp <= 0:
                        for _ in range(10): splatters.append({"x": float(er.centerx), "y": float(er.centery), "vx": random.uniform(-6,6), "vy": random.uniform(-7,4), "s": random.randint(6,12), "l": 20, "c": random.choice(en_cols[et])})
                        enemies.remove(en); score += bonus; pts += bonus; b_kills += 1; cd = max(0, cd - 15)
                    else:
                        for _ in range(3): splatters.append({"x": float(k.centerx), "y": float(er.bottom), "vx": random.uniform(-4,4), "vy": random.uniform(-2,4), "s": random.randint(4,8), "l": 12, "c": en_cols[et][0]})
                    break

    for p in splatters[:]:
        if not paused: p["x"] += p["vx"]; p["y"] += p["vy"]; p["vy"] += 0.35; p["l"] -= 1
        if p["l"] <= 0: splatters.remove(p)
        else: pygame.draw.rect(screen, p["c"], (int(p["x"]), int(p["y"]), p["s"], p["s"]))

    screen.blit(cuc_img, player)
    for k in knives: screen.blit(knf_img, k)
    for er, _, et, _ in enemies: screen.blit(en_imgs[et], er)
    if boss is not None:
        br, bh, bm = boss
        screen.blit(boss_img, br)
        bw = int(boss_s * 0.8); bx, by = br.centerx - bw // 2, max(int(H * 0.02), br.top - 16)
        pygame.draw.rect(screen, (60, 20, 20), (bx, by, bw, 10))
        pygame.draw.rect(screen, (235, 45, 65), (bx, by, int(bw * max(0, bh) / bm), 10))

    if not started:
        screen.blit(ov_pause, (0, 0))
        if not show_upg:
            screen.blit(ttl_surf, ttl_rect)
            draw_btn(play_btn, (100, 195, 90), "ИГРАТЬ", (40, 75, 30), True)
            draw_btn(upg_btn, (220, 175, 110), "ПРОКАЧКА")
        else:
            pygame.draw.rect(screen, (115, 72, 38), upg_win); pygame.draw.rect(screen, (185, 128, 68), upg_win.inflate(-10, -10))
            tp_txt = font.render(f"ОЧКИ: {pts}", True, (255, 235, 110)); screen.blit(tp_txt, tp_txt.get_rect(center=(W//2, upg_win.y + int(H*0.055))))
            c_on, c_off, c_max = (220, 175, 110), (140, 115, 85), (100, 190, 90)
            draw_card(dmg_btn, c_on if pts >= cost else c_off, f"УРОН ({dmg})", f"{cost}", upg_icons[0])
            draw_card(bon_btn, c_on if pts >= bcost else c_off, f"БОНУС (x{bonus})", f"{bcost}", upg_icons[1])
            draw_card(spd_btn, c_max if frate <= 4 else (c_on if pts >= fcost else c_off), f"ТЕМП ({round(60/frate,1)}/с)", "MAX" if frate <= 4 else f"{fcost}", upg_icons[2])
            draw_card(skl_btn, c_max if has_skill else (c_on if pts >= 1000 else c_off), "СКИЛЛ", "КУПЛЕНО" if has_skill else "1000", upg_icons[3])
            draw_btn(close_btn, (220, 175, 110), "НАЗАД"); draw_btn(rst_btn, (215, 65, 65), "СБРОС", (255, 255, 255))
    elif not over:
        if has_skill:
            screen.blit(ico_ok if cd == 0 else ico_cd, skill_btn)
            if cd > 0:
                lbl = font.render(f"{cd // 60 + 1}", True, (230, 230, 230))
                screen.blit(lbl, lbl.get_rect(center=skill_btn.center))
        if paused:
            screen.blit(ov_pause, (0, 0))
            screen.blit(tp_surf, tp_rect)
        screen.blit(ico_p1 if paused else ico_p0, pause_btn)
    else:
        screen.blit(ov_over, (0, 0))
        if not show_upg:
            screen.blit(t_lose, t_lose_r)
            screen.blit(t_tap, t_tap_r)
            draw_btn(upg_btn, (220, 175, 110), "ПРОКАЧКА")
        else:
            pygame.draw.rect(screen, (115, 72, 38), upg_win); pygame.draw.rect(screen, (185, 128, 68), upg_win.inflate(-10, -10))
            tp_txt = font.render(f"ОЧКИ: {pts}", True, (255, 235, 110)); screen.blit(tp_txt, tp_txt.get_rect(center=(W//2, upg_win.y + int(H*0.055))))
            c_on, c_off, c_max = (220, 175, 110), (140, 115, 85), (100, 190, 90)
            draw_card(dmg_btn, c_on if pts >= cost else c_off, f"УРОН ({dmg})", f"{cost}", upg_icons[0])
            draw_card(bon_btn, c_on if pts >= bcost else c_off, f"БОНУС (x{bonus})", f"{bcost}", upg_icons[1])
            draw_card(spd_btn, c_max if frate <= 4 else (c_on if pts >= fcost else c_off), f"ТЕМП ({round(60/frate,1)}/с)", "MAX" if frate <= 4 else f"{fcost}", upg_icons[2])
            draw_card(skl_btn, c_max if has_skill else (c_on if pts >= 1000 else c_off), "СКИЛЛ", "КУПЛЕНО" if has_skill else "1000", upg_icons[3])
            draw_btn(close_btn, (220, 175, 110), "НАЗАД"); draw_btn(rst_btn, (215, 65, 65), "СБРОС", (255, 255, 255))

    pygame.display.flip()
save_g()
pygame.quit()
