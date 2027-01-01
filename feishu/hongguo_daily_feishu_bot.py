#!/usr/bin/env python3
"""红果短剧每日热播榜 -> 推送飞书 / 企业微信群机器人（零第三方依赖）。
获取 Token：https://finewisdom.top/console/（注册赠 20 次免费额度）
"""
import json, os, sys, urllib.parse, urllib.request

TOKEN = os.environ.get("FINEWISDOM_TOKEN", "").strip()
WEBHOOK = os.environ.get("FEISHU_WEBHOOK_URL", "").strip()

def main():
    if not TOKEN:
        sys.exit("请先设置 FINEWISDOM_TOKEN（https://finewisdom.top/console/ 注册赠 20 次）")
    url = "https://finewisdom.top/api?" + urllib.parse.urlencode({"token": TOKEN, "method": "hongguo_toplist", "board": "hot"})
    with urllib.request.urlopen(url, timeout=60) as r:
        res = json.loads(r.read().decode("utf-8"))
    if res.get("status") != "success":
        sys.exit(f"查询失败（不扣费）: {res}")
    data = res.get("data") or {}
    items = data if isinstance(data, list) else (data.get("list") or data.get("items") or data.get("series") or [])
    lines = ["【红果短剧每日热播榜 · Finewisdom API】"]
    for idx, it in enumerate(items[:10], 1):
        title = it.get("title") or it.get("series_name") or it.get("name") or str(it)[:40]
        score = it.get("hot_value") or it.get("score") or it.get("heat") or ""
        lines.append(f"{idx}. {title} {('· ' + str(score)) if score else ''}".strip())
    text = "\n".join(lines)
    print(text)
    if WEBHOOK:
        payload = json.dumps({"msg_type": "text", "content": {"text": text}}).encode("utf-8")
        req = urllib.request.Request(WEBHOOK, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=15) as r:
            print("飞书推送状态:", r.status)

if __name__ == "__main__":
    main()
