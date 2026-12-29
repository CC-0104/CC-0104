[![欧阳文均 · AI 应用研发工程师，点击查看在线作品集](./assets/studio.png)](https://catcrafter.top/portfolio/)

我是欧阳文均，**AI 应用研发工程师**，有 3 年多 AIGC 经验。我从游戏美术做起，现在专注于图像算法、多模态检索和智能体开发。

做[室内效果图超分](https://catcrafter.top/portfolio/#demo/hd)时，我遇到过一张橡木地板图：放大后，平均像素误差更小了，木纹却和原图对不上。客户正在选地板，连木纹在哪儿分叉都很重要。我把纹理保真单独列为验收条件，这张图没通过。

**[在线作品集 ↗](https://catcrafter.top/portfolio/)** · [Agent 画布](https://catcrafter.top/portfolio/#demo/board) · [代码示例](./lab/README.md) · [测试用例](./lab/test_lab.py)

## 工作经历

- **暗壳科技 · 室内设计**　负责[全屋试材](https://catcrafter.top/portfolio/#demo/material)、高清放大和元素拆解的算法研发。换地板时，我让木纹顺着地面的透视铺开，同时保留桌椅的投影。我还开发了[图像与视频生成网关](https://catcrafter.top/portfolio/#demo/gateway)，支持多渠道切换、失败重试和异步任务回查。
- **云谷网络 · 跨境定制**　开发[肖像定制工作流](https://catcrafter.top/portfolio/#demo/batch)，支撑 **2,500+ 笔定制订单**交付。缺照片的订单先挂起，双幅套装里只有一幅需要返工时，另一幅直接保留。
- **极睿科技 · 电商视觉**　搭建 6 套 ComfyUI 工作流，覆盖商品换背景、模特换装和材质替换等任务，也参与海报与商品图精修。
- **克鲁 · 游戏美术**　为拼图游戏训练主题画风和角色 LoRA，累计交付 **2,200+ 份视觉资产**。

**常用技术**　Python · PyTorch · OpenCV · FAISS · ComfyUI · FastAPI · Docker

## 独立项目

### [Agent 节点画布 · 从抠图到 4K](https://catcrafter.top/portfolio/#demo/board)

“把图 A 里的扶手椅抠出来，再放大到 4K。”Agent 先把透明单品图放回画布，等设计师检查椅脚、扶手并确认费用，再调用云端 GPU。等待期间如果画布改了版，可以只补上结果，不必再次提交生成任务。

### [Hermes V2 · 多轮改稿](https://catcrafter.top/portfolio/#demo/agent)

反复改稿时，摘要容易漏掉最初的要求。我把文档按版本保存，让执行任务的智能体按需找回原句，再由另一个智能体独立核对。离开电脑后，也能在[移动端](https://catcrafter.top/portfolio/#demo/agent-mobile)查看进度、确认关键操作。

### [室内设计资产库 · 多模态检索](https://catcrafter.top/portfolio/#demo/search)

拿一张餐椅照片来搜，可以找同款、换颜色，也可以找替代品。要找替代品，我先按用途筛选，再按外观排序，避免吧椅挤占前排。在 18 件单品的离线对照中，前 6 个候选的用途一致率从 **68.5% 提升到 89.8%**。

### [RoomPlay · 手机走拍与 3DGS 重建](https://catcrafter.top/portfolio/#demo/room)

我把相机轨迹和拍摄范围叠在户型图上，方便离开现场前补拍门后和墙角。重建后，用没参与优化的视角检查墙角是否错位。校正墙长时，单独量过的门洞宽度保持不变。

### [RigGate · Unity 角色与家具接触测试](https://catcrafter.top/portfolio/#demo/riggate)

骑行动作能播完，手却可能悬在车把上方。我用 3 种体型和 4 件家具做了 12 组测试。所有动作都能播完，但只有 **10 组**通过接触检查，另有 2 组躺卧动作需要复核。

### [新鲜食光 · AI 食材管家小程序](https://catcrafter.top/portfolio/#demo/fresh)

买菜回家，拍小票就能用 OCR 批量入库；做饭用掉半个南瓜，拖一下滑杆就能更新余量。系统按临期食材和忌口推荐菜谱。推荐服务超时时，仍能按到期顺序查看库存。

## 代码与评测

**门边装得下 200 mm 的挂架吗？** 同一面墙，校正后总长都是 1,395 mm。把门洞一起缩放，左墙看起来还富余 3 mm；锁定实测门宽后，反而**差 7 mm**。[查看校尺算法](./lab/wall.py)

[![两种校尺结果对比：左墙从整体缩放时的 203 mm 变为锁定门宽后的 193 mm](./lab/wall.png)](./lab/wall.py)

**[玻璃抠图为什么保留旧模型？](https://catcrafter.top/portfolio/#demo/mask)** 我对比了微调前后的遮罩。新版减少了实心区域的透底，但 12 张参考图的半透明区域误差都变大了。于是我按材质选模型，玻璃继续用旧版。[查看分区评测](./lab/alpha.py)

**[本地听写怎样识别设计术语？](https://catcrafter.top/portfolio/#demo/asr)** 在 Apple Silicon 上，我用轻量模型实时出字，停顿后再用大模型复核。在同一批 114 条音频上对比两套方案，字符错误率从 **17.94% 降到 4.14%**。[查看错误率算法](./lab/cer.py)

这三个示例用构造数据演示算法，不复现完整项目指标。在仓库根目录运行，只需 Python 3.10+ 标准库：

```sh
python3 lab/wall.py
python3 lab/alpha.py
python3 lab/cer.py
python3 -m unittest discover -s lab -v
```
