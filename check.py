"""The released Keel, on the macOS this runs on: an empty first start, then a made-up ledger on every page."""
import glob, json, os, re, time
from common import *
import ledger

URL = "https://github.com/realAllenSong/keel-releases/releases/download/v1.0.5/Keel-macOS.zip"
app = install(URL, "Keel"); X = app + "/Contents/MacOS/Keel"; E = app + "/Contents/Resources/engine/keel-engine/keel-engine"
HOME = os.path.abspath("home"); ENV = {"PF_APP_HOME": HOME, "PF_NOTIFY": "0"}; os.makedirs(HOME, exist_ok=True)


def agent(*args):
    code, o, e = run(E, "agent", *args, "--json", env=ENV, timeout=300)
    try: return code, json.loads(o)
    except ValueError: say("engine:", code, o[-300:], e[-600:]); return code, {}


def person():
    """an empty first start, the way a person has it"""
    open_close_quit(app, "Keel"); check(wait(lambda: run("pgrep", "-f", "keel-engine")[0] != 0, 15), "the engine stops with the app")


def books():
    """statements in, numbers out"""
    ledger.write("statements"); files = sorted(glob.glob("statements/*")); t = time.time(); new = 0
    for bank, account in (("Chase", "Assets:Chase:Checking-0001"), ("amex", "Liabilities:Amex:Card-1001")):
        code, got = agent("import", *[f for f in files if bank in f], "--account", account); new += sum(f.get("new", 0) for f in got.get("files", []))
    check(new > 700, "the statements are read", f"{new} lines from {len(files)} files in {time.time() - t:.0f} s")
    for page in (["status"], ["summary"], ["assets"], ["bills"]): code, got = agent(*page); check(code == 0 and got, " ".join(page), json.dumps(got, ensure_ascii=False)[:260])


def tour():
    """every page opened and scrolled twice, with the longest time the window did not answer"""
    d = OUT + "/tour"; os.makedirs(d, exist_ok=True); code, o, e = run(X, env={**ENV, "KEEL_SNAPSHOT_DIR": d, "KEEL_SNAPSHOT_TOUR": "1"}, timeout=420); check(code == 0, "the tour ends", (code, e[-300:]))
    text = open(d + "/tour.txt").read() if os.path.exists(d + "/tour.txt") else ""; rows = sorted(((int(a), b) for a, b in re.findall(r"(\d+) ms  (.*)", text)), reverse=True)
    if not text: return say("   this version has no page tour yet; it took", len(glob.glob(d + "/*.png")), "pictures instead")
    say("   slowest:", rows[:8]); check(len(rows) > 20, "every page was measured", len(rows)); check("FROZEN" not in text, "no page freezes")
    check(rows and rows[0][0] < 3000, "no page keeps the window waiting for 3 s", rows[:1])


def pictures():
    """pictures of the main pages, light and dark, in both languages"""
    for lang, only in (("zh", "now,assets,transactions,bills,settings"), ("en", "now,spending,plan,settings")):
        d = f"{OUT}/{lang}"; code, o, e = run(X, env={**ENV, "KEEL_SNAPSHOT_DIR": d, "KEEL_SNAPSHOT_ONLY": only, "KEEL_SNAPSHOT_LANG": lang}, timeout=300)
        n = len(glob.glob(d + "/*.png")); check(code == 0 and n == 2 * len(only.split(",")), f"pictures in {lang}", (code, n))


steps(person, books, tour, pictures); finish("keel")
