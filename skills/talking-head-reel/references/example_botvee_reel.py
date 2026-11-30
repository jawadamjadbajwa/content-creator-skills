# Worked example: botvee.ai · "COD ka masla" (Urdu talking head, 43.9 s, approved 2026-11-30).
# Read it for the pattern; a new reel writes its own scenes from its own script (never paste these where the script
# does not say them). Lines from new_project.py's skeleton set sys.path to this skill's engine before these imports.
from cleanos import *  # noqa: F401,F403
import kit as K  # noqa: F401
import phone_scenes as PS

R = CleanOS(".", accent="#0A84FF")

# "ke log order kar dete hain, baad mein receive nahi karte": an order lands, then the courier says it failed
a = R.t("order")
PS.lock_notifications(R, a, [("shop", "#95BF47", "MY STORE", "New order #1043", "Cash on Delivery · Rs 3,450", a + .05),
                             ("box", "#FF3B30", "COURIER", "Delivery failed", "Customer ne parcel receive nahi kiya", R.t("baad"))],
                      date="Monday, 30 November")

# "aur call nahi uthate hain": the call nobody picks up
a = R.t("call")
PS.incoming_call(R, a, R.t("^uthate") + .35, no_answer_at=R.t("nahi", after=a))

# "to aap ke liye botvee.ai sab se behtareen fit hai": the product's real logo on an App Store card
PS.app_card(R, R.t("botvee.ai"), "assets/brand/logo.png", "Botvee", "AI Agent for WhatsApp,<br>Shopify &amp; WooCommerce")

# "COD confirmation ke saath saath advance payment ka bhi option hai": the bot confirms, then offers advance pay
a = R.t("confirmation")
PS.chat(R, "wa", a, R.t("advance") + .55, "My Store · botvee", "assets/brand/logo.png", [
    ("in", "Assalam o Alaikum! Aap ka order <b>#1043</b><br>Rs 3,450 · <b>Cash on Delivery</b><br>Confirm karein?", a, ["✅ Confirm", "❌ Cancel"], 0),
    ("out", "✅ Confirm", a + .55),
    ("in", "Shukriya! Advance payment ka option bhi hai:", R.t("advance"), ["💳 Pay advance"]),
])

# "courier tracking, abandoned cart, sales recovery, stock alert": each switch flips on its word
PS.toggles(R, R.t("courier") + .05, "botvee", "Automations", [
    ("Courier tracking", "box", "#FF9F0A", "courier"), ("Abandoned cart", "shop", "#FF3B30", "abandoned"),
    ("Sales recovery", "chart", "#34C759", "sales"), ("Stock alert", "bell", "#5E5CE6", "stock")])

# "sab se bara feature customer support": a question, typing dots, an instant answer
a = R.t("customer", after=R.t("feature"))
PS.chat(R, "sup", a, a + 2.0, "My Store · botvee", "assets/brand/logo.png", [
    ("out", "Mera order kab tak aaye ga? 🤔", a),
    ("in", "Aap ka parcel courier ke paas hai 🚚<br>Tracking: <b>TCS-88214</b>", a + 1.15),
], typing=(a + .45, a + 1.1))

# "comment kar dein DEMO": the comment box types the CTA word and posts it, held to the end
PS.comment_outro(R, R.t("comment"), "DEMO", R.t("DEMO"))

# the 2-3 key words as big hero cards on the collar
R.build(special={R.key("COD"): {"kind": "xl", "text": "COD", "sub": "sab se bara masla"},
                 R.key("band"): {"kind": "xl", "sub": "ho chuke hain"},
                 R.key("14"): {"kind": "xl", "sub": "din free trial"}}, css=PS.CSS, music=None)
