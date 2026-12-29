<a href="https://room.huangzhenyang.cn/"><img src="docs/project-cover.png" width="100%" alt="卧室光照实验室 · Room Light Lab"></a>

<p align="center">
  <strong>固定机位和室内布局，比较天光与四盏灯对同一间卧室的影响。</strong><br>
  Blender 分层渲染各个光源，NumPy 将渲染结果合成为每个机位的 96 种光照方案。网页提供两个机位的分屏对照和 Three.js 模型查看器。
</p>

<p align="center">
  <a href="https://room.huangzhenyang.cn/"><b>进入实验室 ↗</b></a>　·　
  <a href="https://room.huangzhenyang.cn/?v=2">旋转三维模型</a>　·　
  <a href="#洞洞板上的五支球拍">球拍图集</a>　·　
  <a href="model/studio.blend">Blender 工程</a>　·　
  <a href="https://huangzhenyang.cn/room/">备用入口</a>
</p>

## 关掉吸顶灯，床边还能亮起来吗？

冬天晚上拉下卷帘，我常常只开屏幕挂灯。键盘看得清，转头看床边却很暗。于是我把自己的卧室搬进 Blender，试着让一盏向上照的落地灯把光反射到房间另一侧。

<a href="https://room.huangzhenyang.cn/?v=0&amp;s=85&amp;a=84"><img src="docs/study-whole-room.webp" width="100%" alt="A/B 拖动对照：左半边 A 仅开屏幕挂灯，房间很暗；右半边 B 再开落地灯，天花板、床面与床下收纳盒被照亮。"></a>

**[拖动分隔线看全屋变化 →](https://room.huangzhenyang.cn/?v=0&s=85&a=84)**　左 A 仅开屏幕挂灯，右 B 再开落地灯。先看天花板，再看床面和床下收纳盒。

## 换到桌前，长臂灯能补到哪里？

<a href="https://room.huangzhenyang.cn/?v=1&amp;s=86&amp;a=84"><img src="docs/study-desk.webp" width="100%" alt="A/B 拖动对照：左半边 A 仅开屏幕挂灯，桌面与左侧书写区偏暗；右半边 B 再开长臂灯，左侧书写区与桌面被照亮。"></a>

**[对照左侧书写区 →](https://room.huangzhenyang.cn/?v=1&s=86&a=84)**　左 A 仅开屏幕挂灯，右 B 再开长臂灯。留意笔记本上的亮度和笔投下的阴影。

## 亲手试一组

从下面任选一个场景，打开后已处于对照状态：左侧 A 是改动前的基准，右侧 B 是只改变一项后的结果。你可以继续切换灯光或卷帘、拖动分隔线；复制链接，就能把两组条件一起分享出去。

| 想观察什么 | 只改变一项 |
| --- | --- |
| 北窗能引入多少自然光？<br><sub>晴天 · 四灯全关</sub> | [升&#8288;起&#8288;卷&#8288;帘&nbsp;↗](https://room.huangzhenyang.cn/?v=0&s=0&a=16) |
| 阴天时，房间深处有多暗？<br><sub>卷帘升起 · 四灯全关</sub> | [切&#8288;到&#8288;阴&#8288;天&nbsp;↗](https://room.huangzhenyang.cn/?v=0&s=32&a=0) |
| 两盏灯都开了，主灯还有多大作用？<br><sub>夜间放下卷帘 · 挂灯和落地灯开启</sub> | [打&#8288;开&#8288;主&#8288;灯&nbsp;↗](https://room.huangzhenyang.cn/?v=0&s=93&a=85) |

## 洞洞板上的五支球拍

[![五支球拍正面展示，从左到右分别为战戟 8000、77 Pro、亮剑 12L、波力魔塔和 100ZZ 藏青](docs/lineup-small.jpg)](docs/lineup.jpg)

从左到右依次为 **战戟 8000、天斧 77 Pro、亮剑 12L、波力魔塔、天斧 100ZZ 藏青**。上图是临时并排展示，房间里五支拍侧挂在洞洞板上。点击缩略图查看原图。

<p align="center">
  <a href="docs/rack.jpg"><img width="49%" src="docs/rack-small.jpg" alt="球拍侧挂，拍摄时隐藏了椅子"></a>
  <a href="docs/detail.jpg"><img width="49%" src="docs/detail-small.jpg" alt="分段涂装"></a><br>
  <a href="docs/grips.jpg"><img width="49%" src="docs/grips-small.jpg" alt="中杆与螺旋手胶"></a>
  <a href="docs/strings.jpg"><img width="49%" src="docs/strings-small.jpg" alt="线床与护钉"></a>
</p>

上排是洞洞板侧挂和拍框涂装，拍摄时隐藏了办公椅。下排展示锥盖、螺旋手胶、线床与护钉。

[建模脚本](scripts/rackets.py)用参数曲线控制拍框的肩宽、弧度和截面，再计算拍线与轮廓的交点。五款统一使用 22 × 21 的示意线床。轮廓、手胶及配色为视觉近似，未按实物测绘。[拍摄脚本](scripts/photos.py)只改变渲染时的场景，不覆盖工程。

<details>
<summary>重新生成球拍与照片</summary>

在仓库根目录执行。第一行会重新生成五支球拍并保存公开模型，如已手动调整模型，请先另存副本，或仅执行第二行拍照。更新网页时，继续执行下方的光照合成和网格导出步骤。

```sh
blender -b model/studio.blend --python-exit-code 1 -P scripts/rackets.py
blender -b model/studio.blend --python-exit-code 1 -P scripts/photos.py
```

[战戟配色参考](https://www.shopnings.com/pub/media/descriptions/2025fallwinter.pdf#page=45) · [77 Pro](https://www.yonex.com/products/astrox-77-pro) · [亮剑 12L](https://cacheapp.aiyuke.com/content/news/nb704b75a842.htm) · [魔塔](https://www.badmintoncn.com/cbo_eq/view.php?eid=23427) · [100ZZ](https://yonex.ba/wp-content/uploads/2025/03/Yonex-Badminton-Katalog-2025-A5-Web_updated.pdf#page=18)

</details>

## 从 Blender 到浏览器

<a href="https://room.huangzhenyang.cn/"><picture><source media="(max-width: 600px)" srcset="docs/pipeline-mobile.webp"><img src="docs/pipeline.webp" width="100%" alt="渲染流程：Blender Cycles 把四盏灯分别渲染为 32 位浮点 EXR；在线性空间合成 3 种天空、2 种卷帘与 16 种灯光组合，每个机位 96 个状态；两个机位共 192 张 1200×800 渲染图，最后在浏览器中拖动二维对照，或用 Three.js 旋转三维剖视。"></picture></a>

**光照对比**用 Blender Cycles 分别渲染每个光源的贡献，保存为浮点 EXR。脚本在线性空间合成，再统一做色彩变换。3 种天空 × 2 种卷帘状态 × 16 种灯光组合，两个机位共生成 **192 张 1200 × 800 渲染图**。

**[三维剖视](https://room.huangzhenyang.cn/?v=2)** 用 Three.js 加载压缩网格，支持旋转、平移和缩放。为了看清家具布局，预览隐藏了部分墙体和天花，使用简化材质与固定展示光。完整场景见 [studio.blend](model/studio.blend)。

> [!NOTE]
> **这组实验适合比较相对亮暗，不是照度计。** 灯具输出和窗外光照采用估计值，缺少现场配光与逐时气象数据，不能从图片直接读出实际照度。

<details>
<summary><b>实验参数与场景编号</b></summary>

以江苏南通冬季的北向卧室为原型，房间尺寸为 2.55 × 3.40 m。玻璃透光率设为 70%，屏幕内容始终保持点亮，夜晚不计室外街灯。低采样和降噪会影响细微差异。

| 变量 | 模拟值 | 编号权重 |
| --- | --- | ---: |
| 天空 | 晴天 9000 lx、阴天 3000 lx、夜晚 0 lx | 0 / 32 / 64 |
| 卷帘 | 升起 / 放下 | 0 / 16 |
| 吸顶灯 | 约 3000 lm | 8 |
| 屏幕挂灯 | 约 200 lm | 4 |
| 长臂灯 | 约 520 lm | 2 |
| 落地灯 | 约 1800 lm | 1 |

将天空、卷帘和已开启灯具的权重相加，得到当前场景 `s`。可选参数 `a` 指定对照基准，`v` 选择全屋（0）、桌面（1）或三维模型（2）。

例如 `?v=0&s=85&a=84` 中，基准为夜晚放下卷帘、只开屏幕挂灯（64 + 16 + 4），当前多开了落地灯（+1）。文件编号为场景编号加 21，补齐三位，对应 `web/frames/0-106.jpg`。

</details>

## 本地运行

需要 Node.js 20+ 和 Python 3。仓库已包含预渲染图与压缩网格，预览网页无需安装 Blender。

```sh
git clone https://github.com/pythonwalden/room-light-lab.git
cd room-light-lab
npm ci
npm test
npm run build
python -m http.server 8080 --directory dist
```

打开 [localhost:8080](http://localhost:8080/)。部署时直接托管 `dist/`，无需外部 CDN。

<details>
<summary><b>修改模型后，重新渲染与导出</b></summary>

使用 Blender 4.5 LTS。在仓库根目录安装依赖后执行以下命令。默认使用 CPU，兼容的 NVIDIA GPU 可设置环境变量 `USE_OPTIX=1`。

```sh
blender -b model/studio.blend --python-exit-code 1 -P scripts/render.py
blender -b model/studio.blend --python-exit-code 1 -P scripts/combine.py
blender -b model/studio.blend --python-exit-code 1 -P scripts/export.py
node scripts/pack.mjs
npm test
npm run build
```

[渲染光源](scripts/render.py) · [合成图片](scripts/combine.py) · [导出几何](scripts/export.py) · [压缩网格](scripts/pack.mjs) · [三维查看器](scripts/viewer.js)

</details>

---

公开模型已移除私人照片、真实窗景与屏幕截图。原创代码、公开模型和渲染图采用 [MIT 许可](LICENSE)。Three.js 和 meshoptimizer 保留各自的许可声明。

<p align="center"><a href="https://huangzhenyang.cn/">黄震阳</a>　 /　 <a href="https://room.huangzhenyang.cn/">Room Light Lab ↗</a></p>
