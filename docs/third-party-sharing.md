# E宝第三方个人信息共享清单

更新日期：2026 年 12 月 13 日

E宝 不含广告 SDK 和第三方统计 SDK，不出售、不出租你的个人信息。与第三方的数据往来仅限下表所列情形。

| 第三方名称 | 共享信息 | 目的 | 共享方式 |
| --- | --- | --- | --- |
| Epic Games（epicgames.com 等官方域名） | 登录凭据（授权 token）、登录态 cookie、账号标识 | 登录授权、商店浏览与手动领取、领取状态与游戏库查询 | 在各账号独立 WebView 空间及官方接口中直接与 Epic 通信，凭据不出 Epic 官方域名 |
| GitHub（github.com、api.github.com、raw.githubusercontent.com） | 无账号信息，仅网络请求本身（含 IP 地址等连接信息） | 检查更新、下载更新包、拉取隐私政策等文档最新版；用户主动点击「帮助与反馈」入口时跳转 GitHub Issues 反馈页面 | 应用直接发起 HTTPS 请求 |
| jsDelivr（cdn.jsdelivr.net） | 无账号信息，仅网络请求本身（含 IP 地址等连接信息） | GitHub 文档拉取的备用通道，仅在 GitHub 直连失败时使用 | 应用直接发起 HTTPS 请求 |
| Cloudflare（ebao-stats.ebao-app.workers.dev） | 匿名统计随机编号、App 版本号 | 统计装机量和版本分布 | 每天最多上报一次，可在设置中关闭 |
| Telegram（t.me） | 无，E宝 不向 Telegram 发送你的信息 | 打开发布频道与交流群（「关于」页及「帮助与反馈」入口） | 仅在你主动点击「关于」页或「帮助与反馈」中的链接时跳转到 Telegram 应用或浏览器 |
| 你自行填写的代理服务器（可选） | 经代理转发的请求去向（目标域名等连接信息） | 按你的设置转发网络请求 | 仅在你在设置中开启并填写代理后生效，请只填写可信的代理 |

补充说明：

- 上表之外，E宝 不向任何其他第三方共享你的个人信息。
- Epic Games、GitHub、Cloudflare、Telegram 对其收到数据的处理，分别适用各方的隐私政策。
