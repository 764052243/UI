# 局部精准修改的几何测量与发布门禁

适用范围：已认可UI图稿的精确像素位置、可见边框粗细、直角、指定参照物净空、垂直居中、占容器比例、局部颜色。补充 skills/precise-local-edit/SKILL.md V2.1，不引入具体页面、品牌色或坐标的公共规则。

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

## 图表可见净空与业务语义验收

适用于系统首页、数据大屏及其它含图表的页面。先登记分类、系列、顺序、单位、图例和数据真实性，再在最终 PNG/浏览器实际渲染中测量每根柱的可见边界、宽度、相邻柱和组间净空、标签遮挡与画布裁切。相邻柱应按实际呈现顺序命名，每一对都核验，不以组间空白冒充组内净空；用户要求柱间留缝时贴靠或重叠判失败。净空/宽度按任务设定，不采用全局固定数值。纯色柱可复用 horizontal_gap 断言与 entities 的可见 bbox；渐变、复杂透视或抗锯齿边界须用可信渲染几何或准确掩码并人工核对，不能任意缩小 ROI 让贴靠柱通过。现有脚本只检查声明的几何，不能自动识别所有柱、数据语义、标签可读性或审美；另外核查业务分类无删减、模拟数据标识和全图视觉。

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

## 多任务PNG精修：输入身份与可信缺陷ROI检查

对多张已认可PNG分别精修、共享已认可组件且有可信无缺陷参考ROI的场景，使用 scripts/audit_refinement_batch.py。它复用 verify_micro_edit.py，校验实际输入和输出字节SHA256，逐任务比较原底图与最终PNG、其他批准源的保护ROI及已知干净参考ROI。输入角色为 approved_source、annotation、reference；后两者不允许被用作批准源。任务数、文件路径、输出ID、画布、方法声明、计划SHA、输出字节和解码像素去重均参与检查。

在实际调用前保存 plan.json，并运行：

    python scripts/audit_refinement_batch.py --root delivery --plan plan.json --report preflight.json

实际调用后记录真实输出和计划SHA，运行：

    python scripts/audit_refinement_batch.py --root delivery --plan plan.json --execution execution.json --report postflight.json

plan.json 须有 schema_version: "1.0"、expected_count、inputs（id/path/sha256/role）、tasks。每个任务具有 id/baseline_id/canvas/output_path/method/blocked_methods/edit/protected_sources/repair_targets。edit 复用微变更检查器的完整计划格式（baseline_reference_id 等于 baseline_id，target_id 等于任务ID，pixel_tolerance 为0）；protected_sources 与 repair_targets 分别声明 id/source_id/rect/source_rect，矩形为同尺度 [x,y,w,h]。前者核对真实源的保护区域，后者核对事先认可的干净修复参考，并且修复区必须处于允许区域、不能与冻结区重叠、不能与缺陷底图完全相同。方法支持 layer_composite、local_pixel_edit、vector_render、dom_render；blocked_methods 记录该任务已失败且不适用的实际方法，不得重复。execution.json 有 plan_sha256 和 outputs（每项 id/baseline_id/method/path/sha256），一一对应实际任务。合成示例与负向测试见 tests/test_audit_refinement_batch.py。

此工具仅支持同画布严格PNG精修及有可信干净参考的精确ROI检查，不负责生成、不自动识别美学缺陷，也不替代几何或透明源层/新背景复合检查。正常高光与异常滤镜需人工诊断；无可信干净参考或不能分离半透明层时，采用其他适用门禁并记录未验证部分，不虚造数据。预检通过不证明之后执行了该方法；postflight仅证明所声明的文件身份、像素与绑定关系通过，不独立证明真实调用、用户认可、审美、客户端预览；release_verified 始终 false。保留原始预检计划与真实工具记录，不能事后扩大ROI或改写输入身份求通过。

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
