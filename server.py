import os, sys, json, hashlib, threading, time, importlib, re
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
if os.path.isdir(os.path.expanduser("~/.cache/huggingface/hub/models--hexgrad--Kokoro-82M")): os.environ.setdefault("HF_HUB_OFFLINE", "1")
import lesson, marks
HERE = os.path.dirname(os.path.abspath(__file__)); AUDIO = os.path.join(HERE, "audio"); os.makedirs(AUDIO, exist_ok=True)
PORT = 8791
VOICES = {"am_michael": "Michael", "am_adam": "Adam", "am_eric": "Eric", "am_fenrir": "Fenrir", "am_liam": "Liam", "am_puck": "Puck"}
SAMPLE = "Hi, I'm {}. The p value is zero point zero one seven. That's smaller than zero point zero five, so we reject H zero."
PICK = os.path.join(HERE, "voice.txt"); now = [open(PICK).read().strip() if os.path.exists(PICK) else "am_michael"]
texts, asks, replies = {}, [], []          # spoken lines by id, questions from the page, answers from Claude
lock, cv, urgent, pipe = threading.Lock(), threading.Condition(), [0], []
def key(t, v=None): v = v or now[0]; k = hashlib.md5((v + t).encode()).hexdigest()[:14]; texts[k] = (v, t); return k
def with_ids(steps, m={}): return [dict(s, a=key(s["say"]), marks=marks.resolve(s["say"], m.get(i, s.get("marks", [])))) for i, s in enumerate(steps)]
pdf_lock = threading.Lock()
def get_lesson():
    with pdf_lock: importlib.reload(lesson); importlib.reload(marks); return [dict(q, pos=marks.question(q["id"]), steps=with_ids(q["steps"], marks.MARKS.get(q["id"], {}))) for q in lesson.LESSON]
def voice(k):
    f = os.path.join(AUDIO, k + ".wav")
    if os.path.exists(f): return f
    with lock:
        if not os.path.exists(f):
            import numpy as np, soundfile as sf
            if not pipe:
                from kokoro import KPipeline; pipe.append(KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M"))
            x = np.concatenate([np.asarray(r.audio) for r in pipe[0](texts[k][1], voice=texts[k][0])])
            sf.write(f + ".tmp", x, 24000, format="WAV", subtype="PCM_16"); os.replace(f + ".tmp", f)
    return f
def samples(): return [dict(id=v, name=n, a=key(SAMPLE.format(n), v), on=v == now[0]) for v, n in VOICES.items()]
def prepare():                             # make the voice in advance, but let a line that is needed now go first
    v = now[0]
    for k in [x["a"] for x in samples()] + [s["a"] for q in get_lesson() for s in q["steps"]]:
        while urgent[0]: time.sleep(.05)
        if now[0] != v: return             # another voice was picked, its own run takes over
        voice(k)
    print("all voice lines ready", flush=True)
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send(self, body, type="application/json", code=200):
        if not isinstance(body, bytes): body = (body if isinstance(body, str) else json.dumps(body)).encode()
        self.send_response(code); self.send_header("Content-Type", type); self.send_header("Content-Length", str(len(body))); self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(body)
    def ok(self):                          # only this computer's own page may talk to it
        o = self.headers.get("Origin"); return self.headers.get("Host") in (f"localhost:{PORT}", f"127.0.0.1:{PORT}") and o in (None, f"http://localhost:{PORT}", f"http://127.0.0.1:{PORT}")
    def do_GET(self):
        if not self.ok(): return self.send({}, code=403)
        u = urlparse(self.path); a = parse_qs(u.query)
        if u.path == "/": return self.send(open(os.path.join(HERE, "index.html"), "rb").read(), "text/html; charset=utf-8")
        if u.path == "/lesson": return self.send({"qs": get_lesson(), "replies": len(replies)})
        if u.path == "/voices": return self.send(samples())
        if u.path == "/replies": return self.send(replies[int(a["from"][0]):])
        if u.path == "/asks": return self.send(asks[int(a["from"][0]):])
        m = re.fullmatch(r"/page/([1-6])", u.path)
        if m: return self.send(open(os.path.join(HERE, "pages", m[1] + ".png"), "rb").read(), "image/png")
        m = re.fullmatch(r"/audio/(\w+)", u.path)
        if m and m[1] in texts:
            urgent[0] += 1
            try: f = voice(m[1])
            finally: urgent[0] -= 1
            return self.send(open(f, "rb").read(), "audio/wav")
        self.send({}, code=404)
    def do_POST(self):
        if not self.ok(): return self.send({}, code=403)
        d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
        if self.path == "/ask": asks.append({"n": len(asks), "at": str(d["at"])[:20], "text": str(d["text"])[:2000]}); return self.send({"n": len(asks) - 1})
        if self.path == "/voice" and d.get("id") in VOICES:
            if d["id"] != now[0]: now[0] = d["id"]; open(PICK, "w").write(now[0]); threading.Thread(target=prepare, daemon=True).start()
            return self.send({"ok": 1})
        if self.path == "/reply": 
            try:
                with pdf_lock: replies.append(dict(d, steps=with_ids(d["steps"])))
            except ValueError as e: return self.send({"error": str(e)}, code=400)
            return self.send({"ok": 1})
        self.send({}, code=404)
def render():                              # the exam pages as pictures, made once
    os.makedirs(os.path.join(HERE, "pages"), exist_ok=True)
    import pymupdf
    for i, p in enumerate(marks.doc()):
        f = os.path.join(HERE, "pages", f"{i + 1}.png")
        if not os.path.exists(f): p.get_pixmap(matrix=pymupdf.Matrix(3, 3)).save(f)
if __name__ == "__main__":
    render()
    get_lesson(); threading.Thread(target=prepare, daemon=True).start()
    print(f"http://localhost:{PORT}", flush=True); ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
