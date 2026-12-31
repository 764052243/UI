# UI 设计师｜规范与设计资料库

本仓库用于保存 UI设计师项目的正式规范、专业 SKILL，以及经用户明确批准归档的设计资料。**指定存储位置不等于自动归档授权**；设计稿、历史图片和代码只有获得该批次明确批准后才能上传。

## 正式文档入口（以当前分支的实际文件为准）

- [UI设计与语义切图实战手册 V1.0](.workutil/knowledge/2026-12-25-UI设计与语义切图实战手册V1.0.md)：001～003真实案例及可迁移的分步生产知识，覆盖需求、参考解构、系统/大屏设计、材质工艺、批量预览、精修、语义资产、无源重建、HTML复合、验收及较弱智能体实训。新员工学习、跨工具/档位迁移或实际遇到设计/切图能力不足时按当前阶段查阅；不代替正式公私公约和适用SKILL，不强制每轮全文加载，不把教材发布当真实训练通过。
- [新会话启动索引](.workutil/SESSION_BOOTSTRAP.md)与[知识库迁移学习卡](.workutil/knowledge/README.md)：独立迁移及首次入职按公私公约有界恢复并实际读学习卡，保留正文读取凭证；首次真实任务按职责/当前问题读取教材相应段落，执行具体制作方法并用实际产物验收，不自动出图或全量学习。
- [用户认可设计案例库](.workutil/knowledge/design-cases/README.md)与[全员实训计划](.workutil/knowledge/DESIGN_EMPLOYEE_TRAINING.md)：所有现有及新增获授权员工共同使用，优先逐批收录用户认可GPT即时模式原图，区分正例、候选、反例和待收录；按当前任务实际查看适用图与工艺并用真实作品回归。004黑色业务首页为首个试点；不得将公开仓库当私密图库或未经授权上传图片。

- [项目提示词 V3.0](PROJECT_INSTRUCTIONS_V3.0.md)：精简的任务调度入口；只有用户在 ChatGPT 项目设置实际保存后才成为项目指令。
- [公共协作公约](.workutil/WORKUTIL_CONTEXT.md)：WorkUtil 同步的适用通用规则与安全、权限底线。
- [UI 项目私有公约（共同设计公约 V2.0）](.workutil/WORKUTIL_PRIVATE_CONTEXT.md)：本项目唯一权威完整正文，包含项目级读取门禁、职责、设计及交付规则；[旧公约路径](UI_DESIGN_CONVENTION.md)只保留兼容入口，不维护第二份正文。
- [严格1:1原图还原与资产证据 SKILL](skills/strict-one-to-one-fidelity/SKILL.md)：对“图标/立体底托仍与原图严重失真”等反馈，优先回真正原始PNG/源图层、锁定7处关键ROI并逐件对照，不得拿含看图器窗口或箭头的比较截图当原生金样；[零容差ROI检查器](scripts/audit_strict_1to1.py)、[PP-01～PP-14回归](docs/STRICT_1TO1_FIDELITY_REGRESSION.md)。**高清/重建/相似不等于1:1通过，静态整图像素一致也不等于HTML语义交付**。
- [局部精准修改与防需求倒退 SKILL](skills/precise-local-edit/SKILL.md)：跨001/002/003通用PLE0～PLE6最小变更契约；累计保留所有未通过属性，精准限定授权范围，验证目标确实改变及非目标冻结；[PNG微变更检查器](scripts/verify_micro_edit.py)支持旧/新位置变化、错误方向和越界修改检查。**具体页面/图标返工在对应设计师任务记录中处理，不写入公共SKILL。**
- [局部精准修改的几何测量与双门禁](docs/PRECISE_GEOMETRY_GATE.md)：003反馈反复生成图但按钮位置和边框不变时，先核对认可原始图、真实定位参照线与可执行工具能力；[可见像素几何检查器](scripts/audit_ui_geometry.py)核验边框厚度、指定参照物净空、垂直居中、比例及原图SHA，需与既有微变更差分检查共同PASS。图稿实际精修仍由获授权的003完成，未得到用户真实原图及候选时000不冒称已修复。
- [共用需求理解 SKILL](skills/design-requirement-understanding/SKILL.md)：001/002/003 都需先定位用户指代、反馈问题、变更维度和验收边界。
- [复杂设计分层 SKILL（Instant 优先）](skills/complex-design-instant/SKILL.md)：多参考图、多页面、多状态、严格还原、复杂大屏及连续纠错时加载；把复杂任务拆成可验收阶段。**若已明确后续需要切图/独立PNG/HTML/ZIP，在正式效果图前增加资产先行计划，最终视觉稿由实际资产复合生成。**
- [整体装饰边框PNG与HTML叠层门禁](docs/ORNAMENTAL_FRAME_ASSET_QA.md)：原稿中具有切角、明暗过渡、金属高光及四边连续结构的面板框应按完整视觉单元切`assets/components/frame_*.png`，不得直接用普通CSS `border`替代；仍保留CSS用于简单规则描边。[交付检查器](scripts/verify_ui_delivery.py)支持`ornamental_frame`**纯边框PNG不带背景色、不带图标**，图标另交独立透明PNG；检测窄周边带外Alpha必须为0、框/图标文件分离、完整四边四角、资源引用和9-slice参数；**面板内大范围金属反射/漫射光不能因纯边框而删除**，复杂效果独立`effect_*.png`或等价CSS，实际HTML通过[局部光影亮度保留ROI检查](scripts/verify_visual_reconstruction.py)与人工原图对照。
- **完整连续材质组件及独立背景显露验收**：固定形体的边缘/玻璃/光影确需保持整体时，按[语义切图SKILL](skills/semantic-asset-export/SKILL.md)分流`material_panel`（非纯框）；纯框与独立图标仍遵守FBG规则。交付检查器校验声明、锚点、透明PNG、独立图标和原位/隐藏/四向移动截图文件，实际浏览器背景显露与材质金样逐ROI仍须人工验收。
- [图标原图色彩、脏黑描边和HTML可见主体居中专项](docs/COLOR_FIDELITY_HTML_ALIGNMENT.md)：新增CF0～CF7和CR-01～CR-12；[颜色与DOM视觉中心检查器](scripts/audit_color_layout.py)、[真实浏览器PNG Alpha与slot几何采集脚本](scripts/capture_ui_alignment.js)，防止“PNG很高清但色彩发灰/破败、CSS框居中但图形偏心”。
- [立体底座光晕裁断与黑边专项验收](docs/VISUAL_UNIT_GLOW_REGRESSION.md)：针对底部业务完整视觉单元的真实角度、暗色实体侧壁、外发光安全边、错位和金样ROI差异；[图层复合与原图ROI检查器](scripts/audit_visual_unit_composite.py)需要同视口原图与隐藏目标图层的浏览器underlay，不再用全页RGB均值掩盖底部错误。
- [无PSD高清切图与重建 SKILL](skills/source-free-hd-reconstruction/SKILL.md)：仅有合成图/低清RGBA位图、没有PSD/原生分层源时**必须执行**，优先 §1.1 **像素级保真路线**（原像素上限内做无损裁切、Alpha蒙版精修与去边，不重画形体、不插值冒称原生高清）；矢量重绘/程序化3D仅为用户允许且不劣于原图的条件候选，用户否定矢量后禁用；**不能因为没有Photoshop停止制作，脚本PASS也不能替代用户视觉验收**。[重建资源结构验证](scripts/verify_reconstruction_assets.py)、[无PSD高清重建回归](docs/NO_PSD_HD_RECONSTRUCTION_REGRESSION.md)。
- [Photoshop级精细切图与完整视觉单元 SKILL](skills/photoshop-grade-asset-extraction/SKILL.md)：用户指出图形只剩半截、底托分离后缺上方图标、PNG不清晰/毛边时强制加载；优先PSD/PSB/矢量/3D原生分层源非破坏导出，无PS时按无PSD SKILL §1.1像素级保真路线替代，不能把小图插值放大或矢量重绘冒充高清。配套[原生像素与组合完整性检查器](scripts/audit_cutout_source_quality.py)、[真实底托测量与回归](docs/PS_CUTOUT_REGRESSION.md)、[软阴影完整范围与复合无缝检查器](scripts/audit_soft_shadow_preservation.py)。**此SKILL是工作流程，不等于已连接Photoshop编辑器。**
- [语义切图、PNG资源与HTML交付 SKILL](skills/semantic-asset-export/SKILL.md)：用户要求切图、透明图标、独立背景、HTML/ZIP，**或明确本轮新设计完成后还要切图/实现HTML时，必须在正式效果图制作前读取**；先规划可分离资产并保留源、共同画布/锚点，再由实际资产复合形成正式金样；禁止先做扁平最终图再假称无损分层或用矩形截图冒充素材。[交付契约](docs/SEMANTIC_SLICING_DELIVERY.md)、[资产是否需要PNG、背景与毛边专项](docs/ASSET_ROLE_AND_EDGE_QA.md)、[PNG边缘诊断与三底色预览](scripts/audit_asset_edges.py)、[SL回归案例（含SL-22设计与切图一体化）](docs/SEMANTIC_SLICING_REGRESSION.md)、[逐图标紧裁/居中标准](docs/ICON_ASSET_ALIGNMENT.md)、[非破坏性图标检查与归一化工具](scripts/normalize_ui_icons.py)、[金样视觉一致性与RV回归](docs/ASSET_FIDELITY_REGRESSION.md)、[静态验证器](scripts/verify_ui_delivery.py)、[实际HTML截图差异检测](scripts/verify_visual_reconstruction.py)。
- [高清与锁定区域保护 SKILL](skills/visual-fidelity-lock/SKILL.md)：**凡交付设计图或编辑已认可版本都必须执行**，核对真实清晰度、正确画布及无关设计冻结；[回归案例](docs/VISUAL_FIDELITY_REGRESSION.md)与[只读校验脚本](scripts/verify_ui_artifact.py)提供实际检测。
- [复杂设计分层方法论](docs/COMPLEX_DESIGN_METHOD.md)：ANCHOR→MAP→LAYOUT→VISUAL→VERIFY 的详细操作方式。
- [复杂设计回归案例](docs/COMPLEX_DESIGN_REGRESSION.md)：13项高风险场景，用真实设计输出检验，而非静态文档自称效果。
- [即时模式质量门禁 V1.7](docs/INSTANT_DESIGN_QUALITY_GATE.md)：风险分层、Q0～Q3验收、失败回退；复杂设计、严格还原和交付时按需读取。
- [即时模式设计回归用例](docs/INSTANT_DESIGN_REGRESSION.md)：VQ-01～VQ-32共32个待实测用例；VQ-15～20整合003真实反馈的连续短指令、语义反转、局部背景冻结、成对PNG可见主体/镜像、合法柔光、预览同文件回归；VQ-21～22补充局部修改时背景/主视觉保护及系统表单几何/文字基线回归；VQ-23～25覆盖单张编号批量预览、选定成图/局部修改、独立成品例外、否定造型及图表几何/业务语义门禁；VQ-26～27补充混合重设计的真实组件复用、授权范围变更及累计约束和品质回归；VQ-28～29补充多图任务身份、标注图隔离与缺陷消除证据；VQ-30～32覆盖设计精修与技术精修分流、品质对照、授权联动及冻结；VQ-24/27/30～32含重复失败的隔离、真实负例对照及同题回归要求；[批量精修检查器](scripts/audit_refinement_batch.py)核验预检计划、真实PNG及可信修复ROI。2026-12-30通用性修订：多方案区分「同系列变体」与「发散概念探索」，不展示风格菜单不等于不内部发散；执行验收卡去编号化、按所选媒介条件化门禁并设风格坍缩阻断；多方案冻结批次内组件家族与信息层级不变量、先写共同组件规格块并逐字复用、并排核对批次一致性，非写实主视觉须满足受光/体块/材质或尺度参照三要素与结构锚点，并具备实体化厚度与承托尺度参照；容器沿结构关系发散、模块间净空与模块内密度分列、面向用户的编号预览须单张总图先行；按信息架构约束度分层发散，主视觉与组件语义/视觉语言同源，视觉设计品质与业务可用性/信息密度两轴独立验收且结构断言通过不等于设计达标；按信息密度预算固定数据表达形态与视觉层级锚点，按整页四层整体设计与展示带/背景层/容器层覆盖强化视觉丰度，光与氛围作独立发散维度并设「太素」反向判据；效果图命题默认采用完整 UI 整图一体生成（A 路线）以保证连续光感与材质同源，实体化分具象实体与抽象渐变光场两条合法路径，先判视觉路线与光感再修补字段一致性，均按用户目标与媒介条件化，公共规则不写单命题参数、固定纹理占比或光效强度。**003历史单件像素验证不等于Instant已实测通过**，不另建同义SKILL。
- [大屏设计 SKILL](skills/big-screen-design/SKILL.md)：数据驾驶舱、指挥中心、数据图表、工业监控。
- [系统 UI 设计 SKILL](skills/system-ui-design/SKILL.md)：登录、导航、门户、工作台、表单、查询、后台。
- **设计图聊天内直接预览交付门禁**：用户要求图片/改稿时先用当前聊天可见的图像输出展示最终图，再按需提供下载链接/ZIP，二者不能互相替代；具体执行见[共同设计公约第十章](.workutil/WORKUTIL_PRIVATE_CONTEXT.md)、[系统 UI SKILL 第11节](skills/system-ui-design/SKILL.md)和[VQ-13～VQ-14回归](docs/INSTANT_DESIGN_REGRESSION.md)。对应 [003 通知 Issue #27](https://github.com/764052243/UI/issues/27)；仓库静态规则通过不等于用户客户端实际已看到图片。
- [风格参考图目录](assets/style-previews/README.md)：仅存真实且已获授权的样图；暂无图片时不伪造链接。
- [V3.0 迁移说明](docs/V3.0_MIGRATION.md)：旧约束保留、文件映射与验证事项。
- [原 V1.0 公约留档](docs/archive/UI_DESIGN_CONVENTION_V1.0.md)：保留全文备查。

**独立图标质量及回退门禁**：图标切出后发虚/少笔画，首先区分资源管理器缩略图插值与PNG文件本身缺失；有清楚的原源图标应保留复用，不从低清截图二次切出。详见[图标原生源、完整形体与锐度验收](docs/ICON_ASSET_ALIGNMENT.md)，对于真独立RGBA源图层可用[无损可见像素检查](scripts/audit_cutout_source_quality.py)阻断二次模糊/裁断/变色；无源层仍须逐图金样人工验收。**000只提升通用规则/工具，具体系统图标修复归负责该页面的设计师。**

## PNG 图标裁边与居中验收

用户反馈导出的 `assets/icons` PNG **仍有冗余空白、主体偏心、大小不统一或黑色底块残留**时，优先读取 [图标紧裁、背景分离与居中规范](docs/ICON_ASSET_ALIGNMENT.md)，使用 [不覆盖源图的批量检查/紧裁工具](scripts/normalize_ui_icons.py) 对**实际原PNG**逐个检查和归一化，再运行 [完整切图包验证器](scripts/verify_ui_delivery.py)；最后还要与用户认可视觉金样进行人工逐图标/浏览器对照，不能将“Alpha/像素框合格”说成高保真完成。

切图验证脚本的合成单元测试可运行 `python -m unittest discover -s tests -p "test_*.py" -v`。相关 PR/主分支改动按 [.github/workflows/ui-asset-quality.yml](.github/workflows/ui-asset-quality.yml) 配置自动测试；**只有实际运行并取得结果才能声称 CI 通过**，仓库没有用户真实素材也就不能替001/002验收真实切图。

## 000 / 001 / 002 / 后续设计员工职责边界

- **000（公共规范维护）**：只负责总结跨任务共性根因，维护README、共同设计公约、通用/专业SKILL、项目提示词归档、通用测试工具和质量门禁；对规则最小修改、运行可复核测试、在授权范围内集成。**不因每次个别画面反馈持续给公共SKILL增加品牌名、像素坐标、色值或单张设计的补丁条款。**
- **001（系统UI执行）**：负责具体登录、门户、后台等系统页的真实图稿/源码修改、浏览器验证、交付和用户验收；具体缺陷继续留在其任务Issue或设计记录中。
- **002（大屏UI执行）**：负责具体大屏图稿、PNG/HTML切图与复现、原图对照、实际运行及用户验收；具体缺陷继续留在其任务Issue或设计记录中。
- **003及后续获授权设计执行者**：按各自实际项目职责处理具体页面、图稿和源码，沿用共同公约与精准修改门禁；本次Issue #28的实际工作台按钮返工由003执行，000负责通用工具与规则，不代替具体图稿验收。
- 000发现反复失败时优先判断是否存在**跨场景可复用的机制缺陷**；若只是某页未执行、任务没有读取、或源文件缺失，应投递/更新原Issue，**不新建同义SKILL，不用改规则替代设计师真实返工**。Issue通知不自动唤醒任何设计师。

## 双模式读取与任务优先级

**统一任务路由（本节是加载入口，不按链接递归加载全部文档）**：新任务先核验本项目身份、授权及当前公约分支，固定远端提交，实际读取同一提交的公共公约 `.workutil/WORKUTIL_CONTEXT.md`、UI私有公约 `.workutil/WORKUTIL_PRIVATE_CONTEXT.md` 完整正文、README、共用需求理解和当前页面对应专业SKILL；同一会话已实际读取且Blob未变化的版本复用，仅重新定位本轮约束。按私有公约第零章记录实际读取回执；旧入口、摘要、缺失/关闭的附加 Git Skill 开关均不能替代公私公约及适用UI SKILL。正式开工绑定或员工STATUS未核验时如实保留阻断，不伪造回执或跨项目身份。根据任务卡按需增加下面适用的流程；混合任务按区域分别路由，不重复建卡。硬性保护、实际验收和用户明确要求始终有效。

| 本轮设计任务 | 执行路径（可组合） |
|---|---|
| 新设计、获授权区域设计精修/重设计 | 专业SKILL主导；允许授权区内造型、配色关系、材质、排版等必要变量联动，不把像素检查或最小局部修改当设计方法；若已知后续切图/HTML，先读取语义切图SKILL并完成资产先行计划，再制作正式效果图；明确图片/背景主导或相应图像材质品质时，独立触发图像工艺计划及Q2验收，即使仅交图片，不以低保真DOM截图替代；效果图命题默认 A 路线整图一体生成，严格还原/局部精修/语义切图按专项工艺例外执行 |
| 明确单属性修改、技术缺陷、精确几何或严格保留局部 | 精准局部修改SKILL及实际适用工具；保护其他属性与区域 |
| 严格1:1、语义切图/源码、原生资产缺陷 | 按相应专项SKILL和证据门禁；新设计明确后续切图时在正式图前做资产计划，不将专项要求泛化到无切图需求的自主设计 |
| 批量成图（任意数量、风格/方案/页面/组件） | 面向用户一次交付单张编号预览总图（生成过程可逐格独立整图一体生成后排入总图，结构级发散或高文字锐度时优先逐格独立）；N=5默认六格：01～05等大设计图＋第六格五条对应设计提示；任选编号可原样独立输出或指定局部修改，按[共同公约第十章第3节](.workutil/WORKUTIL_PRIVATE_CONTEXT.md)与复杂设计/高清保护SKILL执行；明确独立最终成品要求仍独立交付 |
| 连续纠错、多参考或其他复杂约束 | 加载复杂设计分层SKILL，复用同一任务卡；失败隔离和真实方案比较 |
| 实际图稿交付/认可稿修改 | 高清与锁定区域保护SKILL必执行；Q0～Q3按交付/风险核验，缺证据不称通过；只在命中专项时执行专项检查 |

| 专业模式 | 范围 | 应加载 |
| --- | --- | --- |
| 大屏设计 | 驾驶舱、指挥中心、工业监控、态势分析 | 大屏 SKILL |
| 系统设计 | 登录、门户、系统导航、工作台、表单与管理后台 | 系统 UI SKILL |
| 混合任务 | 同项目中同时存在上述页面 | 按页面分别加载，统一品牌但不重复构图 |

本轮用户明确指令、已认可的整张图片与源文件基线优先。**F01—F12** 是固定的主风格编号，**L0—L3** 是独立的立体等级；**BS/SU** 仅为场景分类标签，不能改写既有主风格含义。

仅在自主创作且用户明确要求「选择风格」时开启菜单，F01—F12 统一在一张编号预览总图内展示完整可辨识参考，不逐张生成原图。所有其他批量成图同样面向用户先交付一张总图、选编号后只对选定方案成图或局部修改，生成过程与预览交付形态分离；正式交付与预览分别验收。用户明确认可某个完整分区时锁定该设计，不能换皮。

## 归档和历史保护

规范更新与设计成果归档是不同授权。本次仅处理规则和 SKILL，不上传或重排历史设计成果。既有归档分支 archive/ui-platform-v2-v4-v5-20261109 以及 projects 下的历史文件保持不变。

项目提示词 V3.0 规范文件已通过 [PR #2](https://github.com/764052243/UI/pull/2) 合入 main；公共需求理解 SKILL 已通过 [PR #3](https://github.com/764052243/UI/pull/3) 合入。后续规范改动继续采用独立分支检查；UI000 对本人负责的规范/Skill 已获持续自动合并授权，完成必要验证后可合并，不能覆盖他人改动、越权提交或跳过风险检查。用户已说明曾在 ChatGPT 项目设置保存项目提示词，但仓库文件更新并不会自动同步到该设置；GitHub SKILL 可读不等于工具自动安装，更不等于001/002实际设计已经通过用户验收。
