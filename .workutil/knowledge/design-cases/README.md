# UI设计案例库 V1.0｜真实图片、审美标准与可复用工艺

2026-12-25 由UI000建立，面向001～004及未来所有获授权设计员工，不限制平台、模型或推理档位。目标是将用户认可的 GPT 即时模式生成作品逐批纳入正向案例，同时吸收其他经用户认可的优秀作品，用实际图像、设计分析、可重复制作和验收形成长期学习材料。以[项目私有公约](../../WORKUTIL_PRIVATE_CONTEXT.md)、[迁移学习卡](../README.md)、[实战手册](../2026-12-25-UI设计与语义切图实战手册V1.0.md)、[全员实训计划](../DESIGN_EMPLOYEE_TRAINING.md)为依据。案例不是新的SKILL、固定模板或对用户本轮要求的替代。

## 一、案例状态：不能混淆

| 状态 | 收录条件 | 学习用途 |
|---|---|---|
| GOLD 正式正向案例 | 可访问真实图、版本/编号、用户明确认可证据、允许学习与归档的范围、来源和图像身份已核验 | 作为该认可维度的视觉学习标准；只有任务明确绑定为1:1金样才要求严格还原 |
| PENDING 待收录 | 有认可线索但缺原图、图文对应、认可范围、来源或权限证据中的任一项 | 只跟踪待办，不能充当已验证正例 |
| CANDIDATE 历史候选 | 原图存在但没有明确正式认可，或仅允许参考其中局部 | 对比设计方法，不作为用户审美标准 |
| NEGATIVE 失败反例 | 有真实反馈和失败特征；原图若不可访问需注明 | 诊断与避免失败，不作为生成正向输入 |
| RETIRED 已替代 | 用户明确撤回或新基线取代旧版 | 保留历史引用，不作为当前任务基线 |

用户选定预览分区只锁定选中方向，不自动认可整张总图、未选方案或高清重建结果。用户认可某个组件只确认该组件，不默认整页获认可。记录认可范围：全图 / 指定维度 / ROI。不得把“看起来不错”“已上传”“已切图”“用户要求继续修改”自动等同正式全图认可。

## 二、初始真实收录清单

**当前用户认可原图：9张已实际核验（本轮上传附件）；共享GOLD：0张。** [首批九张认可案例及逐页学习卡](APPROVED_BATCH_20261225.md)记录真实文件身份、学习方法及适用范围，用户已获得独立原图学习包。原图尚未上传Git，其他员工需从获准渠道取得实际图片，不能把读到知识卡算作看到原图；生成档位仍未核验。历史候选PNG 18张仍保持固定归档引用，不复制二进制、不改归档分支；6条待收录线索单独保留，未证明与本批历史线索一一对应。

### 2.1 已存历史候选（18张，非正式定版）

真实归档提交 `d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc`；[归档索引](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/设计归档清单_V2-V4-V5_20261109.md)明确为历史候选稿而非用户正式定版，且来源模型/推理档位未核验。V2现代轻立体、V4全新视觉、V5编辑式数字工作空间是原归档名称。下表每格引用原有PNG及Git Blob，文件存在已按固定Git树核验；本轮未逐张解码审图、未重新计算原图SHA256、未认定任何视觉品质通过。仅在需要候选对比时实际打开对应图，不沿整库全量扫描。

| 页面 | V2 | V4 | V5 |
|---|---|---|---|
| 统一登录页 | [V2图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V2/preview/统一登录页_V2_20261109.png) · `a876f5bb5193d02648a044d798b9f14f6801cc43` | [V4图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V4/preview/统一登录页_V4_20261109.png) · `df2ee49f61815b5728ba8aadb186f4e786ed76c9` | [V5图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V5/preview/统一登录页_V5_20261109.png) · `cb8a85a0d2758569c9efb2dc7fbeef2367fcca77` |
| 子系统工作台首页 | [V2图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V2/preview/子系统工作台首页_V2_20261109.png) · `056a7ede7f0e2ba83dbaab5f87711d6b61234998` | [V4图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V4/preview/子系统工作台首页_V4_20261109.png) · `7337dff40a5746819566c7fbc6a78fc4242cfe35` | [V5图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V5/preview/子系统工作台首页_V5_20261109.png) · `f2babf027aec44c5d6361f4a3342fbbce05002ae` |
| 子系统数据查询页 | [V2图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V2/preview/子系统数据查询页_V2_20261109.png) · `af81f0a5a4c2333eec4410fb77f94ca03a338775` | [V4图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V4/preview/子系统数据查询页_V4_20261109.png) · `c451366f9102dc06bb525aa182e4812e44768ffe` | [V5图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V5/preview/子系统数据查询页_V5_20261109.png) · `3478fd2771d7c719d4d672ffac4cb53a7afda9ab` |
| 蜂窝导航 | [V2图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V2/preview/蜂窝导航_V2_20261109.png) · `fb60067ebff800d633993a969bfe72fe2f8620d5` | [V4图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V4/preview/蜂窝导航_V4_20261109.png) · `fb1c285276dcbc9846e28c04081dac940ba0801f` | [V5图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V5/preview/蜂窝导航_V5_20261109.png) · `bcee560c4912944e25ea53098dbe654f58e24869` |
| 星图导航 | [V2图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V2/preview/星图导航_V2_20261109.png) · `9594aef184ebeb37edcfc37f3cbfc5411441f6a5` | [V4图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V4/preview/星图导航_V4_20261109.png) · `c9e78f79a7011dd93be2385152a9566fc02590c1` | [V5图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V5/preview/星图导航_V5_20261109.png) · `43f476b6b2ba8e6c3f4273311f123b01f1333637` |
| 画廊导航 | [V2图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V2/preview/画廊导航_V2_20261109.png) · `ae4173db12aa410223c5fa2d9cbfefb7170835a1` | [V4图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V4/preview/画廊导航_V4_20261109.png) · `b82ddda8aee121583d2dad46cf0e196f0d812d96` | [V5图](https://github.com/764052243/UI/blob/d6c7b59b2f18b29eec7d4752fed9fb5f1c0455dc/projects/统一业务管理平台/V5/preview/画廊导航_V5_20261109.png) · `19537904813c6556be1243ea0c811aa69fa28334` |

### 2.2 待收录线索（不计为已入库正向图）

| 线索ID | 需要核对的案例 | 当前证据 | 待补 |
|---|---|---|---|
| P-001 | 001登录页原定版D1 | [Issue #36](https://github.com/764052243/UI/issues/36)报告用户重新提供01_统一登录页_定版D1_20261111.png | 独立原生文件、原确认记录、确切生成方式、允许公开/私有共享范围 |
| P-002 | 001业务首页07浅色微拟物商务方向 | [Issue #38](https://github.com/764052243/UI/issues/38)报告用户指定方向 | 真实07分区及认可范围、最终独立原图、来源、归档授权适用范围；不能把五个返工图算认可 |
| P-003 | 002黑色科技风大屏 | [Issue #8](https://github.com/764052243/UI/issues/8)报告已确认大屏，切图失败 | 认可原始整图、原始确认、生成方式及授权；大屏不能直接当黑色业务首页 |
| P-004 | 003工作台/收缩按钮基线 | [Issue #28](https://github.com/764052243/UI/issues/28)及当前会话恢复线索 | 区分最后整图认可、局部认可、失败候选；获取真正认可版本的原文件与原话 |
| P-005 | 003登录05号丝绸流线 | [Issue #44](https://github.com/764052243/UI/issues/44)反馈后续切图/复合未达标 | 选中设计、正式原图、认可范围、来源；不把失败切图当认可稿 |
| P-006 | 004黑色业务首页专项对标 | 本轮用户报告004效果差于GPT即时模式 | 取得用户认可的GPT黑色首页原图与004实际候选、同一业务需求及能力日志；不得猜造图、不得用登录页/大屏替代同题 |

### 2.3 已有负例证据

[001首页构图与图表 #38](https://github.com/764052243/UI/issues/38)、[001冻结与背景 #36](https://github.com/764052243/UI/issues/36)、[002切图 #8](https://github.com/764052243/UI/issues/8)、[003几何 #28](https://github.com/764052243/UI/issues/28)、[003柔光 #34](https://github.com/764052243/UI/issues/34)、[003材质 #44](https://github.com/764052243/UI/issues/44)、[004材质表现 #49](https://github.com/764052243/UI/issues/49)。这些是反馈与整改记录，并非已完整收集的反例图片库；引用具体缺陷时保留原任务限制，不全局禁止合法色彩/材质/造型。失败图若可访问也只放反例对照，不作为正向参考。

- N-004-02：黑色业务系统首页被误做成实体终端产品渲染。用户于2026-12-25上传并明确否定1920×1080候选，观察到厚重金属外壳、物理按键、外部环境/倒影挤占业务界面。学习要点：目标是软件界面本身，页面身份和业务结构优先于材质表现；先验证实际页面骨架，再做界面内的设计语言，禁止未经请求的样机展示。原图仅在获准任务环境使用，未上传公开仓库；同题认可原稿、生成工具及完整执行过程仍未核验。

- N-004-03：2026-12-25用户反馈004把多张认可图的图标及元素照搬拼接、缺少自身创意，明确禁止。未取得此次实际成稿、源及工具日志。失败特征为案例学习变成素材搬运；独立实训和真实自主任务必须隔离，学习原理与工艺，禁止拼贴。保留授权复现、基线冻结和合法通用组件例外。

## 三、以后每个员工如何收录所有认可作品

1. **触发**：用户明确认可一张图/一个区域、选定方案后认可正式图或批准归档一批历史图时，实际执行者在当前会话识别对象和版本，保存可访问原生图与相应源（有则保存）。不能只存聊天缩略图。未选方案、失败稿和未获认可的变体分开。
2. **追溯**：记录原对话中对应生成输出和用户认可原话/可信引用、时间、页面/批次/编号、认可范围、实际生成模式（知道才标GPT Instant、具体图像引擎；未知不推断）、原生文件宽高/格式/SHA256、可编辑源与实际版本，确认是否还有后续未通过项。
3. **共享安全**：本UI GitHub为 public，知识库不是私密存储。用户本轮要求建立认可图案例库，不代表每张含客户、账号、内部业务、第三方素材的图都可公开披露；按私有公约每批确认允许归档的范围。可优先固定引用已获批准的私有共享文件，访问范围与员工授权一致；必要时经批准脱敏、去标识，另标“教学衍生图”，不冒充原生金样。无公开授权则不上传原图/私密链接/令牌；只提交安全的状态与必要学习摘要。链接失效或权限不匹配为不可用，不能算入已验证GOLD。
4. **形成案例卡**：一张图可有多个教学ROI，原图不被改写。将视觉观察、可测几何、制作方法、失败诊断与实际验收分开，不编色值、间距、提示词或源层。原图像素可访问且真正测量后才填写数值。原图来源不明确时保留来源未知或待收录。
5. **入库**：执行者提交有证据的候选登记/Issue；000审查授权、重复项、真实文件与教学内容，在获授权范围通过PR更新索引。原图已在安全存储时用稳定版本引用而非重复上传；不同版或新认可ROI用新案例版本，不覆盖原件。每次实际认可继续登记，定期从员工本人可访问历史逐批补录，不虚构跨会话访问、不全量导出无关历史。
6. **实际使用**：真实任务按需打开适用案例，提炼抽象原则和工艺、对照审美品质。案例库不是素材库，自主创作须按新任务独立构思布局、组件及专属资产，禁止裁取、描摹、近似复刻案例独特图标/背景/卡片等再跨图拼贴、换皮。临摹训练隔离；无适用案例不阻塞设计。指定金样、冻结范围、同系列及明确授权复用、合法通用组件按授权保留。真实候选与来源证据核对，不编原创率。
7. **案例升级与回归**：记录实际工艺、可验证产物、用户最终评价；通过的可复用方法补案例卡，失败例补原因与限制。对照候选按「方向可取 / 画面未达标」单独记录可复用机制与待改进项，不整图升为GOLD、不作为锁定基线，也不因整体未达标丢弃可提炼的通用原则。用户新认可可升级为GOLD；撤回、失效或发现敏感信息时暂停引用，按授权处理，不擅自改写Git历史。

## 四、每个案例的知识卡模板（不是已测结果）

```yaml
case_id: UI-CASE-待分配
version: 1
status: PENDING
page_type: 系统首页/登录/工作台/导航/查询/大屏/组件
tags: [] # 深浅、风格、材质、行业、密度、任务类型；仅真实观察
origin:
  author_employee: unknown
  platform: unknown
  chat_mode: unknown
  image_engine: unknown
  source_ref: unknown
approval:
  scope: unknown
  evidence_ref: unknown
  approved_at: unknown
  archive_batch: unknown
  access_scope: unknown
image:
  stable_ref: unknown
  sha256: unknown
  width: unknown
  height: unknown
  native_or_derivative: unknown
  editable_source_ref: unknown
learning:
  business_and_layout: ""
  hierarchy_and_spacing: ""
  color_and_area_relationship: ""
  geometry_depth_material: ""
  lighting_reflection_shadow: ""
  typography_icon_chart: ""
  representative_roi: []
  observed_vs_measured: ""
  transferable_methods: []
  non_transferable_constraints: []
  negative_examples: []
production:
  actual_tools: []
  reproducible_sources: []
  asset_role_anchor_and_dpr: ""
  unknown_details: []
validation:
  visual_review: UNVERIFIED
  geometry: UNVERIFIED
  business: UNVERIFIED
  assets_and_html: UNVERIFIED
  user_acceptance: UNVERIFIED
```

关键ROI卡应附原图对应位置、观察与实测区别、同尺度局部对照、制作工艺步骤及实际前后图，图像文件仍受共享和授权限制。不要把填完模板当作训练成功。

## 五、索引维护原则

不把大图、教材、全部历史在每次迁移中注入上下文。索引先按页面/材质/问题筛选，正文和原图按需读取。GOLD计数以真实审批及文件核验为准；候选/反例/待收录不混入。知识库不参与项目打包和运行时依赖。后续训练状态见[全员实训计划](../DESIGN_EMPLOYEE_TRAINING.md)，当前尚无004新黑色首页同题实际结果。
