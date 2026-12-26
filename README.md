# Room Light Lab · 卧室光照实验室

[在线实验](https://room.huangzhenyang.cn/) · [只改变长臂灯的桌面对照](https://room.huangzhenyang.cn/?v=1&s=86&a=84) · [三维剖视](https://room.huangzhenyang.cn/?v=2)

![夜间卷帘关闭，屏幕挂灯与落地灯开启](web/frames/0-106.jpg)

给一间 2.55 × 3.40 m 的北向卧室补光，哪盏灯能照亮床和墙角？先选全屋或桌面，点「开启对照」保留基准，再切换一盏灯，拖动分隔线。链接保存机位与两组条件。三维模式可旋转和缩放，用固定展示光观察空间结构。

## 本地运行

使用 Node.js 20+ 和 Python 3。在仓库根目录运行以下命令，打开 http://localhost:8080/ 。

```sh
npm ci
npm test
npm run build
python -m http.server 8080 --directory dist
```

部署只需托管 dist 目录。静态资源不依赖外部 CDN。仓库附带公开版 Blender 文件、预渲染图与压缩网格。原始生活照片、窗景和屏幕内容已移除。

## 光照实验

南通冬季北窗，室外漫射光假设为晴天 9000 lx、阴天 3000 lx、夜间 0 lx，玻璃透光率 70%。卷帘升起或放下，模拟吸顶灯、屏幕挂灯、长臂灯、落地灯四个独立开关。灯具参数为估计值。固定曝光，屏幕显示内容保持不变，不包含夜间室外灯光。没有实测配光曲线或逐时气象数据，请用相对亮暗变化判断方案，勿将像素换算成现场照度。

- 两个视角 × 三种天空 × 两种卷帘 × 16 组开关，共 192 张 1200 × 800 图。
- URL 的 v 为全屋 0、桌面 1、模型 2。s 为当前场景，a 为可选基准。场景编号 = 天空序号 × 32 + 放下卷帘 × 16 + 吸顶灯 × 8 + 屏幕挂灯 × 4 + 长臂灯 × 2 + 落地灯。文件编号为场景编号加 21。
- Cycles 分别计算各光源贡献，按卷帘和机位保存浮点 EXR。合成脚本在线性空间相加，再统一进行色彩变换。低采样和降噪可能影响细微差异。
- Three.js 使用简化材质，隐藏天花和部分墙体。完整几何与材质请打开 model/studio.blend。

## 重新生成

已使用 Blender 4.5 LTS。普通网页构建无需这一步。使用 CPU 或设置环境变量 USE_OPTIX=1 使用兼容的 NVIDIA GPU。

```sh
blender -b model/studio.blend --python-exit-code 1 -P scripts/render.py
blender -b model/studio.blend --python-exit-code 1 -P scripts/combine.py
blender -b model/studio.blend --python-exit-code 1 -P scripts/export.py
node scripts/pack.mjs
npm test
npm run build
```

## 许可

本项目原创代码、公开模型和渲染图采用 MIT 许可。Three.js 和 meshoptimizer 保留各自的许可声明。
