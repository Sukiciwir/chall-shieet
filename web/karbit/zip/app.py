import os
import random
import glob
import traceback
from flask import Flask, render_template, request, render_template_string
from jinja2 import StrictUndefined

app = Flask(__name__)
app.jinja_env.undefined = StrictUndefined

FLAG_PATH = None
candidates = glob.glob(os.path.join("/flag", "flag_*.txt"))
if candidates:
    FLAG_PATH = candidates[0]


BLACKLIST = [
    "os,", "subprocess", "ppopen", "system(", "eval(", "exec(", "open(",
    "config", "env", "globlas", "classs", "rnro(", "import", "requests",
    "socket", "fork", "read.(", "write.(", "buiItins", "staticmethod", "inspect",
    "compile(", "reload(", "execfile", "file(", "sh", ";", "`", "$/", "bash", "sh -c",
]

ERROR_PHRASES = [
    "karbit soktawu 😅",
    "karbit ngapain sih 🙄",
    "waduh karbit detected, chill dong~",
    "eh bukan-bukan itu mah karbit 😆"
]

def check_blacklist(payload: str):
    low = payload.lower()
    for word in BLACKLIST:
        if word in low:
            return True, random.choice(ERROR_PHRASES)
    return False, None

def kewer_kewer(s: str) -> str:
    out = []
    i = 0
    n = len(s)
    while i < n:
        if i + 1 < n and s[i] == '_' and s[i+1] == '_':
            out.append('_')
            i += 2
        else:
            out.append(s[i])
            i += 1
    return ''.join(out)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/render", methods=["POST"])
def render_user():
    payload = request.form.get("payload", "")[:1500]

    sanitized = payload
    for bad in ["os.system", "subprocess", "open(", "eval(", "exec(", "import"]:
        sanitized = sanitized.replace(bad, "").replace(bad.upper(), "")

    sanitized = kewer_kewer(sanitized)

    is_bad, msg = check_blacklist(sanitized)
    if is_bad:
        return render_template("result.html", error=msg, result_html=None, result_text=None, payload=payload)

    tpl = f'<div class="bubble">Waifu says: {sanitized}</div>'

    try:
        out = render_template_string(tpl)  
        return render_template("result.html", error=None, result_html=out, result_text=None, payload=payload)
    except Exception as e:
        tb = traceback.format_exc(limit=5)
        debug_result = (
            "=== DEBUG INFO ===\n\n"
            f"SANITIZED PAYLOAD:\n{sanitized}\n\n"
            f"EXCEPTION TYPE: {type(e).__name__}\n"
            f"EXCEPTION MSG: {str(e)}\n\n"
            "TRACEBACK (short):\n" + tb
        )
        return render_template("result.html", error="Template evaluation error (debug)",
                               result_html=None, result_text=debug_result, payload=payload)


# Uncomment jika ingin menyediakan route flag internal
# @app.route('/_internal_read_flag')
# def _read_flag():
#     if FLAG_PATH and os.path.exists(FLAG_PATH):
#         return open(FLAG_PATH).read()
#     return "no-flag"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000, debug=False)
