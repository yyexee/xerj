import sys, pathlib
def main():
    a=sys.argv[1:]; q=a[0] if a else ""; root=pathlib.Path(a[1] if len(a)>1 else ".")
    if not root.exists(): print("path not found"); return
    n=0
    for f in ([root] if root.is_file() else root.rglob("*")):
        if not f.is_file() or f.stat().st_size>2_000_000: continue
        try: t=f.read_text(errors="ignore")
        except Exception: continue
        for i,l in enumerate(t.splitlines(),1):
            if q and q.lower() in l.lower(): print(f"{f}:{i}: {l.strip()[:200]}"); n+=1
    print(f"{n} hits for {q!r}")
