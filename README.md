# Game-space 投稿助手 · Game-space Submission Skill

[中文指南](#中文指南) · [English guide](#english-guide) · [下载工具 / Download](https://github.com/CYTE-LAB/game-space-upload/archive/refs/heads/open-source.zip) · [SKILL.md](./SKILL.md)

用游戏项目和实机截图，在本地制作可导入 Game-space 的投稿包。

Turn your project and gameplay screenshots into a Game-space submission ZIP on your computer.

## 中文指南

1. **下载并解压**上面的工具包。在编程助手中打开你自己的游戏项目，附上 [SKILL.md](./SKILL.md)。如果助手支持本地 Skill，也可以将解压目录改名为 `game-space-upload` 后按其说明导入。
2. **选一段提示词**发给助手。它会查看项目、尝试运行游戏并截图，整理中英文介绍、封面和图标。游戏无法在本机运行时，请附上 2–4 张不同场景的实机截图。
3. **检查后提交**。打开 [Game-space 投稿页](https://game-space.app/submit)，在第一步导入助手生成的 **`submission.zip`**，核对内容后自行提交。请保留从 GitHub 下载的工具包供下次使用，别把它当成投稿包。

### 参加 mushenzhen × CYTE Vibe Jam

[打开活动页](https://game-space.app/topics/mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours?lang=en)，把下面这段和 `SKILL.md` 一起发给助手。

> 请用 game-space-upload 为我的游戏准备本次 Vibe Jam 投稿包。活动链接是 https://game-space.app/topics/mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours?lang=en 。请在 submission.json 顶层写入 `"topicSlug": "mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours"`。请整理中英文标题、玩法和操作说明，用实机画面制作封面和图标。向我一次确认试玩方式、作品如何呼应主题、AI 使用、预制内容、署名，以及是否愿意上台演示。录屏链接选填，已有录屏无需重复提供。不要编造信息或填写账号和队伍 ID。请在本地生成 submission.zip，给我看封面并列出待补项。我会自己登录和提交。

仅本场活动使用这个标识。其他活动请改用对应活动页，普通投稿省略 `topicSlug`。网站会核对投稿时间和队伍资格。

### 普通投稿

> 请按附件中的 game-space-upload Skill 为当前游戏准备 Game-space 投稿包。先查看运行说明，进入可玩场景，截取 2–4 张不同画面。整理中英文标题、玩法、操作和已确认的署名，生成封面、图标及 submission.zip。缺少的信息一次问我。请展示封面预览，说明 ZIP 的位置和待补字段。不要登录或发布。

想换封面可以说「用第 2 张截图做封面，保留角色和标题，另存为 submission-v2.zip」。

### 选择试玩方式

| 游戏情况 | 如何准备 |
| --- | --- |
| 已有在线试玩页 | 选择 `url`，提供公开 HTTPS 试玩链接。 |
| 单个 HTML 或小型网页游戏 | 选择 `zip`，附自包含 HTML 或静态导出 ZIP。内层 ZIP 根目录放唯一的 `index.html`，资源用相对路径。 |
| 原生客户端或大型作品 | 只打包图文。游戏本体单独上传，第 3 步填下载链接与平台（`drive`）或商店链接（`store_only`）。 |
| 尚未发布 | 使用 `coming_soon` 和 `url` 准备图文。活动投稿需要可玩版本。 |

## English guide

1. **Download and unzip** the toolkit above. Open your game project in a coding assistant and attach [SKILL.md](./SKILL.md). If your assistant supports local skills, you can also rename the extracted folder to `game-space-upload` and import it following the assistant’s instructions.
2. **Choose a prompt below.** The assistant inspects your project, tries to run the game and capture gameplay, then prepares the listing, cover and icon. If it can’t run the game locally, provide 2–4 screenshots from different playable scenes.
3. **Review and submit.** Import the generated **`submission.zip`** in step 1 on the [Game-space submission page](https://game-space.app/submit). Check the details and submit it yourself. Keep the GitHub download for future use. It contains the tools, so uploading it as your entry won’t work.

### Enter the mushenzhen × CYTE Vibe Jam

[Open the event page](https://game-space.app/topics/mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours?lang=en). Send this prompt with `SKILL.md`.

> Use game-space-upload to prepare my game for the Vibe Jam at https://game-space.app/topics/mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours?lang=en . Set the top-level field `"topicSlug": "mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours"` in submission.json. Prepare English and Simplified Chinese titles, gameplay and controls, and make the cover and icon from actual gameplay. Ask me in one message about anything missing, including the playable build or link, how the game fits the theme, AI use, prebuilt assets, credits, and whether I want to present on stage. The recording link is optional. Skip it if a video is already provided. Don’t invent facts or include account or team IDs. Create submission.zip locally, show me the cover and list anything I still need to supply. I’ll sign in and submit it myself.

Use this slug only for this event. For another jam, provide its event page. Omit `topicSlug` for a regular submission. The website checks the submission window and team eligibility.

### Regular submission

> Use the attached game-space-upload Skill to prepare a Game-space submission for my current game. Check the run instructions, enter a playable scene and capture 2–4 distinct screenshots. Write the title, gameplay description and controls in English and Simplified Chinese, and include verified credits. Make the cover, icon and submission.zip. Ask about any missing facts together. Show me the cover, the ZIP location and any fields I still need to complete. Don’t sign in or publish anything.

To change the cover, try “Use screenshot 2, keep the character and title visible, and save the new package as submission-v2.zip.”

### Choose how people will play

| Game | What to provide |
| --- | --- |
| Playable online | Choose `url` and provide a public HTTPS play link. |
| Single HTML file or small web game | Choose `zip` and include a self-contained HTML file or a static web export ZIP with one root `index.html` and relative asset paths. |
| Native or large build | Package only the listing and images. Upload the build separately. In step 3, provide a download URL and platforms (`drive`) or a store link (`store_only`). |
| Coming soon | Use `coming_soon` with `url` for listing materials. Jam entries need a playable version. |

## 投稿包内容 / Package contents

```text
submission.zip
├── submission.json
├── icon.jpg             1024 × 1024
├── cover.jpg            940 × 430
├── screenshot-01.jpg
├── screenshot-02.jpg
├── background.jpg       可选 / optional
└── game.html            可选，也可用 game.zip / optional, or game.zip
```

| 项目 / Item | 上限 / Limit |
| --- | --- |
| 投稿 ZIP / Submission ZIP | 16 MiB，压缩前后均适用 / both packed and unpacked |
| 图片 / Images | 每张 4 MiB，1–12 张截图 / 4 MiB per image, 1–12 screenshots |
| 网页 ZIP / Web build ZIP | 128 项，压缩后 8 MiB，解压后 16 MiB，每项 8 MiB / 128 entries, 8 MiB packed, 16 MiB unpacked, 8 MiB per file |
| `submission.json` | UTF-8，最多 60,000 字节 / UTF-8, up to 60,000 bytes |

外层 ZIP 的文件名使用小写，直接放在根目录。若合并后过大，可在第 3 步单独上传符合限制的网页包。网页包本身超限时，请使用外部试玩链接。

Keep lowercase filenames at the root of the outer ZIP. If the combined package is too large, upload the qualifying web build separately in step 3. If the web build itself exceeds the limits, provide an external play link.

## 手动打包 / Manual packaging

可选步骤。准备好 Python 3 和 Pillow，再使用 [打包脚本](./pack.py) 和 [示例资料](./submission.example.json)。脚本只处理指定文件，不会自己截图或生成文案。

This step is optional. Use Python 3 and Pillow with the [packaging script](./pack.py) and [sample listing](./submission.example.json). The script processes the files you supply. Capture your own screenshots and write the listing first.

```bash
git clone --branch open-source --single-branch https://github.com/CYTE-LAB/game-space-upload.git
cd game-space-upload
mkdir my-submission
cd my-submission
cp ../submission.example.json submission.json
```

用真实资料替换 `submission.json` 中的虚构游戏和示例链接。将截图复制到当前目录，命名为 `frame1.png` 和 `frame2.png`，执行以下命令。

Replace the fictional game and example URL in `submission.json` with your details. Copy two gameplay screenshots into the current folder as `frame1.png` and `frame2.png`, then run the command below.

```bash
python3 ../pack.py frame1.png frame2.png
```

自定义图片可加 `--cover art.png`、`--icon logo.png` 或 `--background bg.png`。附网页包时，先将 `playLinkMode` 改成 `zip` 并移除下载示例字段，再运行下面的命令。

To supply custom images, add `--cover art.png`, `--icon logo.png` or `--background bg.png`. To include a web build, set `playLinkMode` to `zip`, remove the example download fields and run the following command.

```bash
python3 ../pack.py frame1.png frame2.png --web dist.zip --output submission-web.zip
```

脚本会检查基本大小限制和 ZIP 完整性，且不会覆盖已有文件。请自行核对素材授权、图片裁切、试玩链接和活动必填项。不要放入项目仓库、密钥、私有配置、安装包或演示视频原文件。

The script checks basic size limits and ZIP integrity and won’t overwrite an existing file. Check artwork permissions, crops, playable links and required jam fields before submitting. Leave out the project repository, credentials, private settings, installers and the original demo video.

## 许可 / License

本工具采用 [MIT 许可证](./LICENSE)。游戏、截图、美术和音乐仍归各自权利人所有。

The toolkit uses the [MIT License](./LICENSE). Games, screenshots, artwork and music remain the property of their respective rights holders.
