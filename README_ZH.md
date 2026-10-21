# 西西提示词 | CC Prompt Galaxy

[访问中文图库](https://ccprompt.com/gallery.html) · [English Gallery](https://ccprompt.com/en/gallery.html) · [English README](README.md) · [关于本站](https://ccprompt.com/about.html)

这是 [ccprompt.com](https://ccprompt.com) 的公开项目说明与 API 使用示例仓库。

**西西提示词**是中文官方名，英文名是 **CC Prompt Galaxy**，其中 **CC** 代表 **Click and Creative**：从一次点击发现画面灵感，再理解提示词结构，创造自己的内容。**Galaxy** 代表持续增长、彼此关联的灵感星河。

## 40,000+ 视觉参考，持续整理

图库整理图片与视频创作案例，将可视化结果、经过编辑的中英文提示词、创作解析及可获得的来源和模型信息放在一起。它适合用于灵感发现、学习研究和提示词写作练习。

- 浏览海报、产品、空间、角色和视频等方向的参考。
- 用自然语言语义搜索找到接近创作意图的内容。
- 研究主体、场景、构图、光影、材质、镜头与限制条件。
- 在电脑或手机浏览器中使用，无需另外安装原生 App。
- 通过 API 将提示词搜索接入应用或智能体。

这里提供参考与搜索；实际图片、视频生成需要在相应的生成工具中完成。公开图库可以免费浏览，API 的访问条件与限制以当前文档为准。

## 示例方向

<table>
  <tr>
    <td width="25%" align="center">
      <a href="https://ccprompt.com/item/youmind_gpt_image_2_21981"><img src="https://media.ccprompt.com/data/thumbnails/images/art-deco-poster-delhi-india-ca3cb4d83d08.jpg" width="180" alt="旅行海报"></a>
      <br><strong>旅行海报</strong>
      <br><sub>配色、排版、字体与城市氛围</sub>
    </td>
    <td width="25%" align="center">
      <a href="https://ccprompt.com/item/youmind_gpt_image_2_23589"><img src="https://media.ccprompt.com/data/thumbnails/images/handcrafted-enamel-souvenir-magnet-ce48e32ceb9d.jpg" width="180" alt="珐琅纪念品"></a>
      <br><strong>珐琅纪念品</strong>
      <br><sub>材质、形体与参考主体的保留</sub>
    </td>
    <td width="25%" align="center">
      <a href="https://ccprompt.com/item/youmind_gpt_image_2_24487"><img src="https://media.ccprompt.com/data/thumbnails/images/ikea-children-s-bedroom-annotation-render-f4caf2c25dfa.jpg" width="180" alt="室内设计标注"></a>
      <br><strong>室内设计标注</strong>
      <br><sub>空间布局、家具、镜头与标注</sub>
    </td>
    <td width="25%" align="center">
      <a href="https://ccprompt.com/item/doubao_video_44050341734718722"><img src="https://media.ccprompt.com/data/thumbnails/videos/immersive-makeup-tutorial-foundation-to-diva-011b7454b748.jpg" width="180" alt="美妆视频流程"></a>
      <br><strong>美妆视频流程</strong>
      <br><sub>动作次序、道具与人物变化</sub>
    </td>
  </tr>
</table>

## 2026 年 10 月提示词学习精选

精选整理日期：**2026-10-21**。本次选择环境、生物、插画和角色造型等不同方向，方便比较提示词结构；这是一组学习案例，并非按作品发布时间排列的新作列表。

<table>
  <tr>
    <td width="25%" align="center">
      <a href="https://ccprompt.com/item/jimeng_20260604133211_169f57"><img src="https://media.ccprompt.com/data/thumbnails/images/cozy-artistic-corner-shop-with-flowers-trees-lake-024ad1975972.jpg" width="180" alt="温馨街角小店"></a>
      <br><strong>温馨街角小店</strong>
      <br><sub>建筑、植物、生活细节与宁静环境</sub>
    </td>
    <td width="25%" align="center">
      <a href="https://ccprompt.com/item/jimeng_20260604133302_42355a"><img src="https://media.ccprompt.com/data/thumbnails/images/futuristic-illustration-starry-vortex-and-giant-whale-5203498fdb59.jpg" width="180" alt="星空巨鲸插画"></a>
      <br><strong>星空巨鲸插画</strong>
      <br><sub>深蓝配色、视觉纹样与动态视角</sub>
    </td>
    <td width="25%" align="center">
      <a href="https://ccprompt.com/item/jimeng_20260604133322_391fa2"><img src="https://media.ccprompt.com/data/thumbnails/images/jilong-nether-war-beast-charge-4630dd7685b1.jpg" width="180" alt="民俗奇幻异兽"></a>
      <br><strong>民俗奇幻异兽</strong>
      <br><sub>生物造型、氛围与运动感</sub>
    </td>
    <td width="25%" align="center">
      <a href="https://ccprompt.com/item/jimeng_20260604133345_f8edea"><img src="https://media.ccprompt.com/data/thumbnails/images/q-version-ming-scholar-looking-up-536c413423b7.jpg" width="180" alt="Q版明代书生"></a>
      <br><strong>Q版明代书生</strong>
      <br><sub>轮廓、比例、服装与干净背景</sub>
    </td>
  </tr>
</table>

## 从浏览到创作

1. 按方向浏览，或搜索“电影感雨夜街道，逆光人物剪影”等画面描述。
2. 打开详情页，阅读提示词、创作解析及可获得的来源、模型信息。
3. 对照画面研究构图、光影、材质与约束条件分别起了什么作用。
4. 在自己的生成工具中应用这些方法；实际效果取决于模型、参数和参考输入。

## 开发者入口

API 使用 `POST https://ccprompt.com/api/v1/search`，支持自然语言查询、图片或视频筛选以及分页。结果可包含提示词、媒体链接、来源信息与详情页地址，具体字段以 OpenAPI 文档为准。

- [API 快速接入指南](docs/API_QUICKSTART.md)
- [不依赖第三方库的 Python 示例](examples/search_prompts.py)
- [中文 API 文档](https://ccprompt.com/xixi-api.html) / [English API documentation](https://ccprompt.com/en/xixi-api.html)
- [OpenAPI 规范](https://ccprompt.com/xixi-api-openapi.json)
- [中文作品索引](https://ccprompt.com/prompts/) / [English prompt index](https://ccprompt.com/en/prompts/)

API 使用 Bearer API Key 认证。示例通过环境变量读取密钥，不要把真实密钥提交到 GitHub 或写进公开网页。

## 最近更新

**2026-10-21**：更新中英文项目说明和学习精选，更新预览图片地址，补充 API 接入文档及 Python 示例。完整记录见 [CHANGELOG.md](CHANGELOG.md)。

网站的 [llms.txt](https://ccprompt.com/llms.txt) 汇总了公开页面和 API 文档入口，供会读取它的工具导航使用，不保证搜索排名或大模型收录、推荐。

## 版权和删除

本仓库提供公开项目说明和 API 使用示例，不发布网站后台、私有采集脚本、数据库、完整素材包或全量提示词数据。

原始图片、视频、提示词、作者信息及相关材料的权利归原作者或相关权利方所有。本站整理编辑的提示词、翻译、解析与内容编排用于灵感参考、学习研究和创作启发，请勿批量镜像或重新发布为数据集。

如果内容涉及版权、肖像权、品牌权利或其他权益问题，请联系 [tumi428@gmail.com](mailto:tumi428@gmail.com)。我们会尽快核查并处理删除或调整请求。

## 许可

本仓库不对媒体、提示词或数据集授予开源许可。增加 API 使用示例不改变图库内容的权利归属，也不代表网站后台开源。另请参阅[条款和免责声明](https://ccprompt.com/terms.html)。
