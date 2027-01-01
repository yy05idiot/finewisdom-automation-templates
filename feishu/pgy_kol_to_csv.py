#!/usr/bin/env python3
"""小红书蒲公英达人批量背调 -> 导出 UTF-8 CSV（可直接导入飞书多维表格 / Excel）。
依赖：仅 Python 标准库（零第三方包）。
获取 Token：https://finewisdom.top/console/（注册赠 20 次免费额度，成功才计费）
"""
import csv, json, os, sys, urllib.parse, urllib.request

TOKEN = os.environ.get("FINEWISDOM_TOKEN", "").strip()
BASE = "https://finewisdom.top/api"

def fw(method, **params):
    q = {"token": TOKEN, "method": method, **params}
    url = BASE + "?" + urllib.parse.urlencode(q)
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))

def main():
    if not TOKEN:
        sys.exit("请先设置环境变量 FINEWISDOM_TOKEN（在 https://finewisdom.top/console/ 注册赠 20 次）")
    user_ids = sys.argv[1:]
    if not user_ids:
        sys.exit("用法: python pgy_kol_to_csv.py <蒲公英user_id_1> <user_id_2> ...")
    rows = []
    for uid in user_ids:
        info = fw("pgy_author_info", user_id=uid)
        cost = fw("pgy_promotion_cost", user_id=uid)
        fans = fw("pgy_fans_tags", user_id=uid)
        d_info = info.get("data") or {}
        d_cost = cost.get("data") or {}
        rows.append({
            "user_id": uid,
            "status_info": info.get("status"),
            "nickname": d_info.get("name") or d_info.get("nickname") or "",
            "fans_count": d_info.get("fansCount") or d_info.get("fans_num") or "",
            "pic_price": d_cost.get("picturePrice") or d_cost.get("picture_price") or "",
            "video_price": d_cost.get("videoPrice") or d_cost.get("video_price") or "",
            "fans_tags_json": json.dumps(fans.get("data") or {}, ensure_ascii=False)[:300],
        })
    out = "pgy_kol_vetting.csv"
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"已写入 {len(rows)} 位达人背调数据 -> {out}（可直接导入飞书多维表格）")

if __name__ == "__main__":
    main()
