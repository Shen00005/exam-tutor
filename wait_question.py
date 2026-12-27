# Waits until a question number >= argv[1] is asked on the page, prints it, and stops.
import sys, time, json, urllib.request
n = int(sys.argv[1])
while True:
    try: q = json.load(urllib.request.urlopen(f"http://localhost:8791/asks?from={n}", timeout=5))
    except Exception: q = []
    if q: print(json.dumps(q, ensure_ascii=True)); break
    time.sleep(.7)
