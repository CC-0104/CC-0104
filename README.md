[![欧阳文均 · AI 应用研发工程师，点击查看在线作品集](./assets/studio.png)](https://catcrafter.top/portfolio/)

我从游戏视觉设计转向 AI 应用研发，现在主要做图像处理、三维重建和智能体工具。**[浏览完整作品集 ↗](https://catcrafter.top/portfolio/)**

## 代表项目

### [RoomPlay](https://catcrafter.top/portfolio/#demo/path) · 手机走拍与 3DGS 重建

在房间里走了一圈，门后的墙角拍到了吗？我把相机轨迹和拍摄范围叠在户型图上，方便采集者当场发现盲区、补拍。拿到实测尺寸后，还能[校正墙长](https://catcrafter.top/portfolio/#demo/room)，不必连门洞一起缩放。

### [Hermes V2](https://catcrafter.top/portfolio/#demo/agent) · 多智能体协作

反复改稿时，摘要容易漏掉最初的要求。我做了文档版本管理，让负责改稿的智能体按需找回原句，再由另一个智能体独立核对结果。离开电脑后，也能在[手机上确认关键操作](https://catcrafter.top/portfolio/#demo/inbox)。

### [室内设计向量资产库](https://catcrafter.top/portfolio/#demo/search) · 多模态检索

找餐椅时，外形再像的吧椅也未必合适。我把找同款、换颜色和找替代品分开处理。找替代品时，先按用途筛选，再按外观相似度排序。在 18 件单品的离线对照中，前 6 个候选的用途一致率从纯视觉排序的 **68.5% 提升到 89.8%**。

### [Local Voice Studio](https://catcrafter.top/portfolio/#demo/asr) · 本地语音听写

我在 Apple Silicon 上把听写分成两步：说话时先显示草稿，停顿后再用较大的模型复核专业词。在同一批 114 条音频上对比两套方案，字符错误率从 **17.94% 降到 4.14%**。

## [玻璃抠图，为什么还用旧模型？](https://catcrafter.top/portfolio/#demo/mask)

我用 12 张参考图对比了微调前后的遮罩模型。新版减少了实心区域的透底现象，但每张图的半透明区域误差都变大了。于是我按材质选模型：实心商品用新版，玻璃等透光材质保留旧版。
