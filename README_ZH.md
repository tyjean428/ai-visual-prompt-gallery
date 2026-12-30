# 西西提示词 · CC Prompt

[发现](https://ccprompt.com/) · [精选](https://ccprompt.com/featured/) · [提示词教学](https://ccprompt.com/learn/) · [笔记](https://ccprompt.com/articles.html) · [API](https://ccprompt.com/xixi-api.html) · [English](README.md)

**看懂一张图，写出自己的提示词。**

[西西提示词](https://ccprompt.com/) 收录了 **5 万多件 AI 图片和视频作品**。用一句话找到想要的画面，读一读这幅作品好在哪里，再跟着图上的三个标记，把观察到的细节写成提示词。

## 想画出玻璃的透明感，为什么要写桌面？

<a href="https://ccprompt.com/learn/jimeng_7630074390868167987/">
  <picture>
    <source media="(max-width: 650px)" srcset="docs/images/glass-lesson-zh-mobile.png">
    <img src="docs/images/glass-lesson-zh.png" alt="三步图解。看杯沿后方的水花、隔着杯壁弯曲的西瓜条纹，以及落在桌面暗影里的金光。">
  </picture>
</a>

试着把「玻璃杯晶莹剔透」写得更具体一点。

> 阳光从杯后穿过厚玻璃，在木桌上投下一片椭圆的暗影。影子正中，留着一道窄窄的琥珀色亮纹。

再把杯子换成香水瓶，保留木桌和逆光。生成后，看看那道亮纹还在不在，形状有没有跟着瓶底改变。

[打开这节课，查看完整提示词和检查方法 →](https://ccprompt.com/learn/jimeng_7630074390868167987/) · [对照两种玻璃杯的写法](https://ccprompt.com/articles/light-through-glass/)

## 再选一道题试试

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <a href="https://ccprompt.com/item/jimeng_7624319188508691758?view=featured"><img src="https://media.ccprompt.com/data/thumbnails/images/fine-brush-chinese-painting-cat-chasing-butterflies-c05d68ed4c83.jpg" height="152" alt="猫与蝴蝶之间的留白"><br><strong>猫在看哪里？</strong></a>
      <br><sub>看一小片留白怎样把视线引向蝴蝶。</sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://ccprompt.com/learn/ccp_2bedc0f0da9f2e98cd170af6dba43d1d/"><img src="https://media.ccprompt.com/data/thumbnails/images/brand-x-sneakers-prod-matchmaker-e4a72ab9ed49.jpg" height="152" alt="四色球鞋设计板"><br><strong>哪一格该放大？</strong></a>
      <br><sub>三格看鞋型，最后一格看鞋跟的拼色。</sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://ccprompt.com/articles/plan-camera-movement/"><img src="https://media.ccprompt.com/data/thumbnails/videos/girl-rides-paper-lantern-fish-over-ancient-town-5889601ed0d8.jpg" height="152" alt="骑着锦鲤灯飞越古镇"><br><strong>如何分镜？</strong></a>
      <br><sub>用 15 秒飞过古镇，跟着锦鲤灯转场。</sub>
    </td>
  </tr>
</table>

## 在西西可以做什么？

- **[发现](https://ccprompt.com/)** · 输入「雨后的街道，路灯倒映在积水里」这样的描述，通过语义搜索找图片和视频。点开作品可以查看原始提示词和已有的作者、来源信息，登录后可以收藏。
- **[西西精选](https://ccprompt.com/featured/)** · 每幅作品配一段赏析，解释留白、色彩或视线方向怎样影响画面。展开「完整提示词」，看看这些选择怎样落到文字里。
- **[西西提示词教学](https://ccprompt.com/learn/)** · 对照图上 ① ② ③ 三个位置，逐步写出完整提示词，再看为什么这样写、生成后怎么检查。
- **[西西笔记](https://ccprompt.com/articles.html)** · 从人像布光到短视频封面，跟着文章做练习。也可以从[一组萤火虫案例](https://ccprompt.com/articles/paint-firefly-trails/)开始，试试只改一句话，让光点从悬停变成穿林而过。

网站支持中英文、手机和电脑浏览，公开作品可免费查看。你可以把提示词带到自己使用的图片或视频生成工具里继续创作。

## 把搜索接入应用或智能体

用 `POST https://ccprompt.com/api/v1/search` 按画面描述检索作品，支持图片或视频筛选和分页。密钥放在服务端环境变量 `CCPROMPT_API_KEY` 中，额度及限流规则见[西西 API 文档](https://ccprompt.com/xixi-api.html)。

```sh
python examples/search_prompts.py "雨夜街道，积水里的霓虹倒影" --media-type image --limit 6
```

展示非空结果时，请保留每件作品的详情链接和已有作者署名，并在整批结果末尾单列[检索来源](https://ccprompt.com/xixi-api.html#api-doc-attribution)，让站名和完整网址可以点击。

[快速接入](docs/API_QUICKSTART.md) · [Python 示例](examples/search_prompts.py) · [OpenAPI](https://ccprompt.com/xixi-api-openapi.json) · [图库索引](https://ccprompt.com/prompts/) · [llms.txt](https://ccprompt.com/llms.txt)

## 关于与联系

本仓库提供项目介绍、教学页面截图与 API 示例。网站后台、采集脚本、数据库和完整素材库未公开。原作品与提示词的权利归各自创作者或权利人所有，本仓库不对素材、提示词或数据集授予开源许可。请勿批量镜像或打包分发。

如需更正署名或申请移除内容，请将作品链接和相关说明发至 [support@ccprompt.com](mailto:support@ccprompt.com)。

[关于西西](https://ccprompt.com/about.html) · [联系支持](https://ccprompt.com/contact.html) · [服务条款与免责声明](https://ccprompt.com/terms.html) · [更新记录](CHANGELOG.md)
