# Finewisdom Automation Templates (Dify · n8n · Coze · Feishu)

Ready-to-import automation templates for **[Finewisdom API Hub](https://finewisdom.top/)** — **210 read-only social media & e-commerce endpoints across 23 platforms** (Douyin, Xiaohongshu/RedNote, Pugongying KOL, WeChat Channels & OA, Hongguo Short Drama, Weibo, Bilibili, Zhihu, TikTok & TikTok Shop, LinkedIn, Facebook, Taobao, JD.com, Pinduoduo, 1688) under a single token.

- **Pay per successful call** (¥0.1–0.3 CNY / ~$0.014–$0.042 USD); failed/empty calls auto-refunded.
- **20 free calls on signup**: https://finewisdom.top/console/
- **Progressive Remote MCP (`<3.5 KB` context)**: `https://finewisdom.top/mcp`
- **Python SDK & CLI**: `pip install finewisdom` ([PyPI](https://pypi.org/project/finewisdom/))

## Included Templates

| Platform | File | What It Automates |
|---|---|---|
| **Dify** | `dify/finewisdom-openapi.yaml` + `dify/README.md` | Custom Tool OpenAPI + Comment Pain-Point Analyzer prompt |
| **n8n** | `n8n/xhs-douyin-brand-monitor.json` | Daily 9AM Xiaohongshu + Douyin brand keyword digest |
| **n8n** | `n8n/tiktok-to-1688-sourcing.json` | TikTok Shop US hot products → 1688 reverse-image factory sourcing |
| **n8n** | `n8n/hongguo-short-drama-daily.json` | Hongguo Short Drama daily toplist → Feishu bot push |
| **Coze (扣子)** | `coze/finewisdom-coze-openapi.yaml` + `coze/README.md` | One-click OpenAPI plugin import for Coze workflows |
| **Feishu / Excel** | `feishu/pgy_kol_to_csv.py` | Zero-dependency Xiaohongshu Pugongying KOL vetting → UTF-8 CSV |
| **Feishu Bot** | `feishu/hongguo_daily_feishu_bot.py` | Zero-dependency Hongguo Short Drama daily toplist → Feishu webhook |

## License
MIT — free to copy, fork, and adapt for personal or commercial workflows.
