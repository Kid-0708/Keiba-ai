"""robots.txt の状態だけを確認する（他のページには触れない）"""
import requests, os
from common import UA
os.makedirs("probe", exist_ok=True)
out = []
for ua in [UA, "Mozilla/5.0"]:
    try:
        r = requests.get("https://www.jra.go.jp/robots.txt", headers={"User-Agent": ua}, timeout=20)
        out.append(f"UA={ua!r} status={r.status_code} type={r.headers.get('content-type')}\n{r.text[:3000]}\n")
    except Exception as e:
        out.append(f"UA={ua!r} error={e!r}\n")
open("probe/robots.txt.log", "w").write("\n".join(out)); print("\n".join(out))
