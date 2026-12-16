# Onboarding Director

给 Codex 一句话，让它为你的产品写三句标题、画一组原创插画，再用两段能跟着手指倒放的动画串起来。

[下载 Skill](https://github.com/Emaj77/onboarding-director/releases/latest/download/onboarding-director.zip) · [下载离线交互演示](https://github.com/Emaj77/onboarding-director/releases/latest/download/onboarding-examples.html) · [直接复制提示词](references/prompts.md)

![折页中的摘录带着页码回到原文，听芽中的四颗绿芽落上五线谱，随乐谱滑进音箱](docs/onboarding.gif)

**折页**让同一句话从书页进入摘录卡，再带着页码回到原文。**听芽**让哼出的四颗芽长成音符。下载上面的演示，用浏览器打开，点任意一格就能拖动。试试点听芽最后一幕里的播放键。

## 一句话试用

把仓库克隆到本机的 Codex 技能目录，或把下载包中的 `onboarding-director` 文件夹解压到同一个位置。

```sh
git clone https://github.com/Emaj77/onboarding-director.git ~/.codex/skills/onboarding-director
```

新开一次 Codex 会话，发送这句话。

> 用 $onboarding-director 给「拾叶」做一版手绘引导。拍下路边的树叶，认出树种，存进自己的图鉴。直接给我可滑动的预览。

没有现成工程时，默认交付离线可打开的 HTML 文件。要接入已有应用，可以在项目里这样说。

> 用 $onboarding-director 读当前项目，选一件新用户最想完成的小事，做一段手绘 onboarding，接入现有首启流程。保留跳过和重看，检查 iOS 与 Android 的返回行为并运行测试。

## 这套方法怎样工作

1. **选一件小事。** 把三句标题连起来读。调换顺序仍然说得通，就再找一次因果关系。
2. **画出交接。** 先定三个画面，再画两个半程。手指停住时，用户仍然能找到那句摘录、那颗芽。
3. **给出可体验的结果。** 让最后一次点击打开原文、播放示例，或进入产品真正支持的下一步。

[听芽的分镜拆解](references/storyboard.md) · [动作与工程做法](references/motion.md) · [Skill 指令](SKILL.md)

## 本地验证

直接用浏览器打开 [折页源码](assets/preview.html) 或 [听芽源码](assets/tingya.html) 对应的本地文件即可体验。两个示例都使用内联 SVG。听芽播放固定的四音示例，不访问麦克风。

可选的自动检查需要 Python 和 Playwright。安装后在仓库根目录运行以下命令。

```sh
python3 -m pip install playwright
python3 -m playwright install chromium webkit
python3 scripts/verify_preview.py assets/preview.html --out frames/reading
python3 scripts/verify_preview.py assets/tingya.html --engine webkit --out frames/music
```

脚本检查拖动、停顿、反向、连续点击、跳过、重看、减少动画与小屏大字，并保存定帧和过渡截图。接入原生工程后，还要在目标设备上检验手势、安全区与实际导航。

## License

[MIT](LICENSE)
