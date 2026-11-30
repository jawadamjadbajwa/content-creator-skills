"""Reusable phone-UI scenes and the house CSS for talking-head-reel (built from the botvee.ai reel, approved 2026-11-30).

Every function takes the CleanOS reel R and lands its state change on spoken words (edit seconds from R.t()). Text
inside the UI (sender names, order numbers, chat lines) is décor: it may add colour, never a claim the speaker did not
make. Scenes are full screen, so each must stay <= 2.5 s and leave >= 1.5 s of face before the next one (the builder
fails the build otherwise).

    import phone_scenes as PS
    PS.lock_notifications(R, R.t("order"), [("shop", "#95BF47", "MY STORE", "New order #1043", "Cash on Delivery · Rs 3,450", R.t("order") + .05), ...])
    PS.incoming_call(R, R.t("call"), R.t("^uthate") + .35, no_answer_at=R.t("nahi", after=R.t("call")))
    PS.app_card(R, R.t("botvee.ai"), "assets/brand/logo.png", "Botvee", "AI Agent for WhatsApp,<br>Shopify &amp; WooCommerce")
    PS.chat(R, "wa", a, b, "My Store · botvee", "assets/brand/logo.png", [("in", "Aap ka order ... confirm karein?", a, ["✅ Confirm", "❌ Cancel"]), ...])
    PS.toggles(R, R.t("courier") + .05, "botvee", "Automations", [("Courier tracking", "box", "#FF9F0A", "courier"), ...])
    PS.comment_outro(R, R.t("comment"), "DEMO", R.t("DEMO"))
    R.build(special={...}, css=PS.CSS, music=None)
"""
import kit as K

# The house CSS. Two rules came from the user's corrections:
#  - word cards sit on the collar (y 1380, still inside Instagram's safe area) with a shadow, because in a close-up the
#    builder's chest line (y 1236) lands on the beard / chin;
#  - phone UI is scaled up 20-35 % (kit sizes are real-iPhone sizes, too small when the phone fills a reel).
CSS = """
.card{top:1380px !important;text-shadow:0 4px 20px rgba(0,0,0,.6),0 1px 3px rgba(0,0,0,.5)}
.card.xl .sub,.card .sub{opacity:1}
.scn .grp{zoom:1.22}
.scn .big{zoom:1.25}
.lk-time{position:absolute;top:250px;width:100%;text-align:center;color:#fff;font:200 230px/1 Inter;letter-spacing:-.04em}
.lk-date{position:absolute;top:220px;width:100%;text-align:center;color:#fff;font:500 46px Inter;opacity:.9}
.lk-stack{position:absolute;top:640px;left:40px;right:40px;zoom:1.32}
.cl-who{position:absolute;top:330px;width:100%;text-align:center;color:#fff;font:600 96px Inter}
.cl-num{position:absolute;top:460px;width:100%;text-align:center;color:#fff;opacity:.7;font:400 44px Inter}
.cl-st,.cl-no{position:absolute;top:540px;width:100%;text-align:center;color:#fff;font:500 50px Inter}
.cl-no{color:#FF453A;font-weight:700}
.cl-btns{position:absolute;bottom:300px;left:0;right:0;display:flex;justify-content:space-around}
.cl-b{width:190px;height:190px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.cl-b.red{background:#FF3B30;transform:rotate(135deg)}.cl-b.green{background:#34C759}
.ap-card{position:absolute;top:330px;left:60px;right:60px;background:#fff;border-radius:48px;padding:70px 60px;box-shadow:0 30px 80px rgba(0,0,0,.12);text-align:center}
.ap-logo{width:300px;height:300px;border-radius:66px}
.ap-name{font:800 92px Inter;color:#111;margin-top:30px;letter-spacing:-.03em}
.ap-sub{font:500 44px/1.3 Inter;color:#8E8E93;margin-top:16px}
.ap-get{position:relative;margin:50px auto 0;width:330px;height:110px;border-radius:60px;background:#0A84FF;color:#fff;font:800 50px/110px Inter}
.ap-get span{position:absolute;inset:0}
.wa-head{position:absolute;top:110px;left:0;right:0;height:180px;background:#075E54;display:flex;align-items:center;gap:28px;padding:0 40px;color:#fff;font:700 56px Inter}
.wa-head small{display:block;font:400 32px Inter;opacity:.8}
.wa-av{width:120px;height:120px;border-radius:50%;background:#fff}
.wa-body{position:absolute;top:340px;left:36px;right:36px;display:flex;flex-direction:column;gap:26px}
.bb{max-width:900px;padding:30px 38px;border-radius:34px;font:500 56px/1.32 Inter;color:#111;box-shadow:0 2px 3px rgba(0,0,0,.12)}
.bb.in{background:#fff;align-self:flex-start;border-top-left-radius:6px}
.bb.out{background:#DCF8C6;align-self:flex-end;border-top-right-radius:6px}
.wa-btns{display:flex;gap:18px;margin-top:20px}.wa-btns span{flex:1;text-align:center;padding:18px;border-radius:20px;background:#F0F2F5;color:#0A7CFF;font-weight:700}
.dots{display:flex;gap:12px;padding:34px}.dots i{width:20px;height:20px;border-radius:50%;background:#9AA0A6;display:block}
.ig-sheet{position:absolute;top:360px;left:0;right:0;bottom:0;background:#fff;border-radius:44px 44px 0 0;box-shadow:0 -20px 60px rgba(0,0,0,.12)}
.ig-h{text-align:center;font:700 60px Inter;padding:40px 0;border-bottom:1px solid #eee}
.ig-row{zoom:1.35;display:flex;align-items:center;gap:24px;padding:40px}
.ig-av{width:96px;height:96px;border-radius:50%;background:#C7C7CC;display:flex;align-items:center;justify-content:center}
.ig-in{flex:1;height:100px;border:2px solid #ddd;border-radius:50px;display:flex;align-items:center;padding:0 36px;font:600 50px Inter;color:#111}
.ig-send{font:700 46px Inter;color:#0095F6}
.ig-sent{margin:30px 54px;font:400 64px Inter;color:#111}
"""

RISE = ({"autoAlpha": 0, "y": 30}, {"autoAlpha": 1, "y": 0, "duration": .22, "ease": "back.out(1.6)"})


def lock_notifications(R, a, banners, b=None, date="Monday", time="9:41", sid="lock"):
    """a lock screen; banners land one by one and stack. banners: [(glyph, colour, APP, title, line, at), ...]
    (glyphs: kit.GLY names such as shop, box, bell, cash, chart, mail, phone). K.stack takes ids WITHOUT '#'."""
    ids = [f"{sid}b{i}" for i in range(len(banners))]
    html = "".join(K.banner(i, K.icon(g, c, size=86), app, t, line, when="now") for i, (g, c, app, t, line, _) in zip(ids, banners))
    R.scene(sid, a, b or a + 2.45, bg="linear-gradient(160deg,#1b2a4a,#3a2350)", enter="island", exit="fade", what="lockscreen notifications",
            inner=K.status(dark=True) + f'<div class="lk-time">{time}</div><div class="lk-date">{date}</div><div class="lk-stack">{html}</div>')
    K.stack(R, ids, [x[-1] for x in banners])


def incoming_call(R, a, b, no_answer_at, who="Customer", number="+92 300 *** **47", sid="call"):
    """an incoming call that rings, then 'No answer' lands and shakes (the customer who never picks up)"""
    R.scene(sid, a, b, bg="linear-gradient(180deg,#2c3e50,#0f1622)", enter="slide", exit="fade", what="incoming call, no answer",
            inner=f'<div class="cl-who">{who}</div><div class="cl-num">{number}</div><div class="cl-st" id="{sid}st">calling…</div>'
            f'<div class="cl-no" id="{sid}no">No answer</div><div class="cl-btns"><div class="cl-b red">{K.gly("phone", 70)}</div>'
            f'<div class="cl-b green" id="{sid}g">{K.gly("phone", 70)}</div></div>')
    R.ft(f"#{sid}g", {"scale": 1}, {"scale": 1.12, "duration": .35, "yoyo": True, "repeat": 3, "ease": "sine.inOut"}, a + .1)
    R.ft(f"#{sid}st", {"autoAlpha": 1}, {"autoAlpha": 0, "duration": .15}, no_answer_at)
    R.ft(f"#{sid}no", {"autoAlpha": 0, "y": 20}, {"autoAlpha": 1, "y": 0, "duration": .25, "ease": "back.out(2)"}, no_answer_at + .16)
    K.shake(R, f"#{sid}no", min(b - .3, no_answer_at + .5))


def app_card(R, a, logo, name, sub, b=None, sid="app"):
    """an App Store style card with the product's REAL logo; GET is tapped and turns to OPEN"""
    R.scene(sid, a, b or a + 2.3, enter="rise", exit="swipe", what=f"app card {name}",
            inner=K.status() + f'<div class="ap-card"><img class="ap-logo" src="{logo}"><div class="ap-name">{name}</div>'
            f'<div class="ap-sub">{sub}</div><div class="ap-get" id="{sid}get"><span id="{sid}g1">GET</span><span id="{sid}g2">OPEN</span></div></div>')
    K.tap(R, f"#{sid}get", a + .9)
    R.ft(f"#{sid}g1", {"autoAlpha": 1}, {"autoAlpha": 0, "duration": .12}, a + 1.0)
    R.ft(f"#{sid}g2", {"autoAlpha": 0}, {"autoAlpha": 1, "duration": .15}, a + 1.05)


def chat(R, sid, a, b, head, avatar, msgs, typing=None):
    """a WhatsApp thread. msgs: [(side "in"|"out", html, at, buttons or None, tap index or None), ...]; the first message
    shows from `a`. typing=(t0, t1): three dots before the next "in" message. Buttons get ids <sid>m<i>b<j>."""
    body = []
    for i, m in enumerate(msgs):
        side, html, at, btns = m[0], m[1], m[2], (m[3] if len(m) > 3 else None)
        bt = "" if not btns else '<div class="wa-btns">' + "".join(f'<span id="{sid}m{i}b{j}">{x}</span>' for j, x in enumerate(btns)) + "</div>"
        if typing and side == "in" and i and not any(x[0] == "in" for x in msgs[1:i]):
            body.append(f'<div class="bb in dots" id="{sid}dots"><i></i><i></i><i></i></div>')
        body.append(f'<div class="bb {side}" id="{sid}m{i}">{html}{bt}</div>')
    R.scene(sid, a, b, bg="#ECE5DD", enter="rise", exit="drop", what=f"chat {head}",
            inner=K.status() + f'<div class="wa-head"><img class="wa-av" src="{avatar}"><div><b>{head}</b><small>online</small></div></div>'
            f'<div class="wa-body">{"".join(body)}</div>')
    for i, m in enumerate(msgs):
        if i:
            R.ft(f"#{sid}m{i}", RISE[0], RISE[1], m[2])
            R.sound("tech-notification-2" if m[0] == "in" else "pop-1", m[2], "chat message")
        if len(m) > 4 and m[4] is not None:
            K.tap(R, f"#{sid}m{i}b{m[4]}", m[2] + .3)
    if typing:
        R.ft(f"#{sid}dots", {"autoAlpha": 0}, {"autoAlpha": 1, "duration": .12}, typing[0])
        R.ft(f"#{sid}dots", {"autoAlpha": 1}, {"autoAlpha": 0, "duration": .1}, typing[1])


def toggles(R, a, title, small, items, b=None, sid="feat"):
    """a settings list whose switches flip on as each feature is named. items: [(name, glyph, colour, spoken word), ...]"""
    R.scene(sid, a, b or a + 2.45, enter="slide", exit="swipe", what="feature toggles on",
            inner=K.status() + K.title(title, small) + K.rows(
                [{"name": n, "icon": K.ricon(g, c), "right": K.toggle(False, f"{sid}t{i}")} for i, (n, g, c, _) in enumerate(items)], top=430))
    for i, (_, _, _, w) in enumerate(items):
        K.flip(R, f"#{sid}t{i}", max(a + .1, R.t(w, after=a - .3) - .05), on=True)


def comment_outro(R, a, word, word_at, sid="cmt"):
    """the Instagram comment box types the CTA word and posts it, held to the last frame"""
    R.scene(sid, a, R.T, bg="#FFFFFF", enter="rise", exit="fade", what=f"comment {word} sent",
            inner=K.status() + '<div class="ig-sheet"><div class="ig-h">Comments</div>'
            f'<div class="ig-row"><div class="ig-av">{K.gly("user", 44)}</div><div class="ig-in"><span id="{sid}t"></span>{K.caret(sid + "c")}</div>'
            f'<div class="ig-send" id="{sid}s">Post</div></div><div class="ig-sent" id="{sid}d"><b>you</b> {word}</div></div>')
    end = word_at + .45
    K.typing(R, f"#{sid}t", word, a + .3, word_at + .25)
    K.blink(R, f"#{sid}c", a, R.T)
    K.tap(R, f"#{sid}s", end)
    R.ft(f"#{sid}d", {"autoAlpha": 0, "y": -20}, {"autoAlpha": 1, "y": 0, "duration": .25, "ease": "back.out(2)"}, end + .1)
