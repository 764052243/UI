# 局部精准修改的几何测量与发布门禁

适用范围：已认可UI图稿的精确像素位置、可见边框粗细、直角、指定参照物净空、垂直居中、占容器比例、局部颜色。补充 skills/precise-local-edit/SKILL.md V2.0，不引入具体页面、品牌色或坐标的公共规则。

## 失败根因与工具能力门禁

用户要求精确局部修改时，整图生成不是可靠的精修手段。即使显示了新图，也不能证明指定几何已达标或其它文字纹理没有漂移。开始前必须查找最后认可的原生图/编辑源，核验文件SHA256、画布和坐标系；分别命名目标与实际定位参照物（例如某条分隔线，不是邻近的首个标签），锁定旧/新位置允许ROI和剩余冻结区域。缺少这些事实即不得宣称严格精准。

优先选择源码HTML/CSS的目标选择器编辑、分层/矢量源图层调整、或对认可位图进行确定性局部合成。清除旧位置必须使用可信背景，禁止随意猜补。生成式编辑只能作为候选；如果平台自动展示/只能整图生成、无法先验收、或始终无法保留非目标像素，就停止重复该失败路径，明确能力边界并提供可测的源码或局部确定性编辑方案，不能声称覆盖平台工具规则。

完整发布前需同时运行：
- scripts/verify_micro_edit.py：针对认可源与候选，验证目标改动、旧/新位置必改与冻结区零差异。
- scripts/audit_ui_geometry.py：针对同一对文件，验证批准源SHA256以及候选可见边框、净空、居中、比例、取样颜色。

**两项均通过仍不等于图稿已经由用户验收。**

## 系统登录页与表单的关系几何

系统 UI 的表单验收不能只测单个输入框或按钮。以最后认可的页面/源码为基线，在相同浏览器、视口、缩放、字体加载与数据状态下，分别记录并比较：

| 关系对象 | 必须记录/核对的几何 |
|---|---|
| 登录面板 | 外边界、宽高、圆角/弧度、顶部及左右留白 |
| 面板内容区 | 内容宽度、左/右内边距、标题/副标题/字段的共同对齐线 |
| 表单控件 | 各输入框与按钮宽高、相互宽度关系、字段间距 |
| 纵向节奏 | 标题到副标题、说明到首字段、字段之间、末字段到按钮的垂直间距 |
| 文字基线 | 字体/字号/字重/字间距/颜色、基线位置与对齐方式 |

HTML/CSS 优先用真实 DOM getBoundingClientRect()、getComputedStyle() 和源 CSS diff 保存前后数值；PNG 则在同原生画布下按命名 ROI 比较可见轮廓、边界和间距。只改一个字段时，其余关系默认冻结；如果用户授权改变某个关系，仍须检查其余关系没有被连带重排。圆角/弧度、复杂面板边界和文字基线不能仅靠元素外接矩形推断，需另做同尺度 ROI 人工核对。缺少源图/源 DOM 或无法复现同视口时，相关关系标记未验证。

## 可复用的测量契约

按真正的原生画布像素标定[ x, y, width, height ]。水平净空 = 右实体可见bbox的左边界 - 左实体可见bbox的独占右边界；不允许改用另一个附近对象来代替指定参照物。用户要求“8px”的例子属于Issue #28，并非通用默认数字。

audit_ui_geometry.py 复用 verify_micro_edit.py 的 plan.json，在原字段之外增加：

    "approved_baseline_sha256": "<approved-original-PNG的64位小写SHA256>",
    "geometry": {
      "entities": {
        "target_border": {"roi":[35,15,67,70], "color_rgba":[241,121,34,255], "tolerance":0},
        "named_divider": {"roi":[107,0,3,100], "color_rgba":[50,60,70,255], "tolerance":0}
      },
      "constraints": [
        {"id":"border", "type":"rect_border", "entity":"target_border", "thickness_px":1},
        {"id":"clearance", "type":"horizontal_gap", "left":"target_border", "right":"named_divider", "expected_px":8},
        {"id":"center", "type":"vertical_center", "entity":"target_border", "container_rect":[20,10,85,80], "tolerance_px":0},
        {"id":"height", "type":"height_fraction", "entity":"target_border", "container_rect":[20,10,85,80], "expected":0.75},
        {"id":"fill", "type":"color_samples", "entity":"target_border", "color_rgba":[255,255,255,255], "offsets":[[2,2],[30,30]]}
      ]
    }

以上数值和RGBA均为**合成说明**，不是用户真实图稿的测量。geometry.entities 使用真实候选PNG在预先锁定ROI中按RGBA匹配测出可见bbox，并非直接信任计划填写目标坐标。一个ROI中存在多个相近色物体会污染测量，应合理缩小ROI或回到真实DOM/图层测量；不能为了通过检查随意放宽阈值。

通用断言：
- rect_border：四边和直角完整，并检测四侧中点内侧是否超出目标边框厚度；复杂渐变/抗锯齿金属框须另行ROI和人工验收。
- horizontal_gap：左右实体的可见像素净空及方向。
- vertical_center：实体bbox中心相对容器中心偏差。
- height_fraction：实体可见高度占容器的比例。
- color_samples：实体内特定位置的实际RGBA，不能证明所有底色、透明纹理或光影已经正确。

## 图表几何与数据语义双验收（系统、大屏通用）

- 先锁定真实数据/分类/系列、单位、顺序、绘图区、目标尺寸、用户否定的造型及允许修改的属性。模糊或未提供的数字标明示意/未知，不为了留白删减业务项。
- 可测图表优先用 SVG/Canvas/DOM/程序化绘制；对最终同尺度 PNG 或实际浏览器渲染逐根识别可见柱体、标签和分组边界。横向柱宽采用 `width_range`，相邻柱/组间净空采用 `horizontal_gap_range`（以左实体可见右边界至右实体左边界的独占像素差为准），绘图区包含关系采用 `contained_in`；已有 `horizontal_gap` 仍支持指定值及容差。所有范围来自本任务，禁止设成全局固定柱宽/间距。水平条形图、堆叠柱、刻意相接的图形须按真实语义选用相应轴/约束，不机械要求正间距。
- 测量计划对每根需验的柱定义完整 ROI、可辨认的实际像素颜色与必要依据；ROI 不可裁掉柱的溢出部分，也不能把相邻贴靠的同色柱强行按配置切开当作真实净空。颜色不可区分、渐变/抗锯齿/阴影遮盖可见边界时，改用可信 DOM/SVG 实测或人工像素掩码并保留证据，不宣称工具可自动识别所有图表。检查所有相邻柱、组间边界，不能只抽一根或只核对 CSS/chart 配置。
- 额外保存实际输出的分类/系列/顺序/单位/标签逐项对照，检查文字可读、轴和绘图区无误导或裁切；数据与审美不由下列像素断言自动判定。使用同一基线的差分工具核验其它区域（如用户要求冻结）；全新创作无认可原图时，可直接调用 `measure(image, plan)` 做几何核验，不捏造认可基线 SHA；CLI 的 audit 路径仍要求真实认可原件。
- 断言字段：`width_range` 使用 entity, min_px, max_px；`horizontal_gap_range` 使用 left, right, min_px, max_px；`contained_in` 使用 entity, container_rect。min/max 为非负有限数，max >= min；矩形采用 [x,y,width,height]。这些是可复用测量工具，不是审美或业务自动验收。

## 命令与PASS条件

在项目根目录、Pillow可用的环境中运行：

    python scripts/verify_micro_edit.py --before approved.png --after candidate.png --plan plan.json
    python scripts/audit_ui_geometry.py --before approved.png --after candidate.png --plan plan.json

可用 --report 路径保存分别的JSON结果。几何检查器退出码：0表示本工具配置的断言PASS，1表示断言FAIL，2表示输入无效或执行错误。第一条工具的退出码以原脚本为准。

两份报告与认可源身份、被测候选、同倍率/字体/视口、源码diff、旧位置清除、新位置出现、非目标零差异、真实HTML交互检查应当共同保存。SHA256相同只说明文件字节匹配，是否是用户认可源仍需原始交接证据。不支持的渐变/透明材质/阴影/纹理需单独可复核人工对照；没有原图不允许声称图稿已修。

## 合成回归与业务边界

    python -m unittest discover -s tests -p "test_audit_ui_geometry.py" -v
    python -m unittest discover -s tests -p "test_verify_micro_edit.py" -v

合成测试覆盖正确/错误净空、边框粗细、直角、居中、比例、白底、参照物找不到、基线哈希不匹配、画布不符和ROI越界。测试不包含用户的工作台原稿。001、002及之后获授权的设计执行员工共享同一通用门禁；当前真实设计返工由003在自己的任务环境完成。问题与实例仍在 Issue #28 追踪：https://github.com/764052243/UI/issues/28
