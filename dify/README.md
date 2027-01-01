# Dify 一键接入指南（社媒评论痛点分析 / 达人背调助手）

## 方式 A：直接作为 Custom Tool 导入（推荐，1 分钟跑通）
1. 打开 Dify → **工具 (Tools)** → **自定义 (Custom)** → **创建自定义工具**；
2. 粘贴同目录下的 `finewisdom-openapi.yaml`；
3. 鉴权方式选择 **无**（在工具参数 `token` 传入你的 `fw_xxx`），或在 Header 填 `X-FW-Token`；
4. 在你的 Agent / Chatflow 中勾选 `finewisdom_call` 工具即可直接对话取数！

## 方式 B：直接通过远程 MCP 插件接入（推荐，零维护）
- MCP 地址：`https://finewisdom.top/mcp`（3 工具渐进发现，仅 3.1 KB 上下文）
- 或按垂直场景挂子端点：
  - 小红书专用：`https://finewisdom.top/mcp/xhs`
  - 蒲公英达人专用：`https://finewisdom.top/mcp/pgy`
  - 电商选品专用：`https://finewisdom.top/mcp/ecommerce`
- 请求头：`X-FW-Token: fw_your_token`（https://finewisdom.top/console/ 注册赠 20 次免费调用）

## 推荐系统提示词（直接复制进 Dify Agent）
```text
你是一位品牌消费洞察与电商选品分析师。你可以调用 finewisdom_call 工具获取小红书、抖音、蒲公英、1688、TikTok Shop 等平台的公开数据。
1. 当用户提供小红书笔记ID或关键词时，先调用 xhs_note_search 或 xhs_note_comments 获取真实评论；
2. 将评论按「核心赞点 / 高频差评痛点 / 价格与替代品提及 / 潜在改进建议」四类汇总，附带原句摘录与占比；
3. 如用户要找源头工厂，先提取商品主图 URL 再调用 item_search_img_1688 比对阶梯价。
```
