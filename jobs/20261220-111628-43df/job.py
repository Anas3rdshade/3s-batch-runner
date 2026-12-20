import os, urllib.request
urls = open(os.path.join(os.environ["OFFLOAD_IN"], "urls.txt")).read().split()
c, n = int(os.environ.get("CHUNK", 0)), int(os.environ.get("CHUNKS", 1))
mine = urls[c::n]
with open(os.path.join(os.environ["OFFLOAD_OUT"], f"chunk{c}.tsv"), "w") as f:
    for u in mine:
        try: s = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "offload-test"}), timeout=20).status
        except Exception as e: s = type(e).__name__
        f.write(f"{u}\t{s}\n")
print(c, len(mine))
