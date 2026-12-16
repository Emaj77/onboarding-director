# Onboarding Director

用一句产品描述，生成三幕手绘新手引导。手指往回拖，动画就沿原路倒放。

以 **Claude 的简约手绘风格** 为灵感，为你的产品绘制原创插画。暖白纸面上，几笔墨线勾出轮廓，四周留足空白。一抹品牌色跟着主角走过三幕，让用户看清每一步发生了什么。

[下载离线交互演示](https://github.com/Emaj77/onboarding-director/releases/latest/download/onboarding-examples.html) · [下载 Skill](https://github.com/Emaj77/onboarding-director/releases/latest/download/onboarding-director.zip) · [更多提示词](references/prompts.md)

## 复制给 Agent 安装

把下面这段发给 Codex 或支持 `SKILL.md` 的本地 Agent。

```text
请下载并安装 onboarding-director 技能包。
https://github.com/Emaj77/onboarding-director/releases/latest/download/onboarding-director.zip

安装到当前 Agent 的用户级技能目录。如果已有同名 Skill，保留原版本，直接检查。
确认 onboarding-director/SKILL.md 和它引用的文件都能读取。
告诉我安装路径、检查结果，并给我一句能直接试用的提示词。
```

<details>
<summary>手动安装到 Codex</summary>

将 [下载包](https://github.com/Emaj77/onboarding-director/releases/latest/download/onboarding-director.zip) 里的 `onboarding-director` 文件夹放到 `~/.codex/skills/`，也可以运行下面的命令。

```sh
git clone --depth 1 https://github.com/Emaj77/onboarding-director.git ~/.codex/skills/onboarding-director
```

</details>

![折页中的摘录带着页码回到原文，听芽中的四颗绿芽落上五线谱，随乐谱滑进音箱](https://raw.githubusercontent.com/Emaj77/onboarding-director/v1.0.0/docs/onboarding.gif)

**折页**和**听芽**仅作演示，单独提供[离线体验](https://github.com/Emaj77/onboarding-director/releases/latest/download/onboarding-examples.html)。安装包里只保留空白交互模板、设计指引和验证工具。

## 接入已有项目

在应用工程里发送这段，让 Agent 直接修改项目。

```text
用 $onboarding-director 读当前项目，选一件新用户最想完成的小事，
制作三幕手绘引导，接入现有首启流程。保留跳过和重看，避免打断已有用户。
检查 iOS 和 Android 的返回行为，运行相关测试，并告诉我怎样重新触发引导。
```

## 这套方法怎样工作

1. **选一件小事。** 把三句标题连起来读。调换顺序仍然说得通，就再找一次因果关系。
2. **画出交接。** 先定三个画面，再画两个半程。手指停住时，用户仍然能认出上一幕留下的物件。
3. **给出可体验的结果。** 让最后一次点击打开原文、播放示例，或进入产品真正支持的下一步。

> 如果你喜欢这两段手绘动画，或用 Onboarding Director 做出了自己的新手引导，欢迎给这个仓库点个 **⭐ Star**。谢谢你的支持！

## License

[MIT](LICENSE)
