# Game-space 投稿助手

把一个游戏项目整理成可在 [Game-space 投稿页](https://game-space.app/submit) 导入的 `submission.zip`。适合 Game Jam 交稿，也适合独立游戏作者准备作品页。支持中文和英文。

**你负责确认内容和提交。** 支持 Skill 的编程助手负责读项目、尝试截取实机画面、整理玩法与操作说明、制作封面和图标，并在本地打包。它不会替你登录或发布作品。

[下载整套工具](https://github.com/CYTE-LAB/game-space-upload/archive/refs/heads/open-source.zip) · [查看 SKILL.md](./SKILL.md) · [打开投稿页](https://game-space.app/submit)

## 第一次使用

1. 下载上面的工具 ZIP 并解压。在编程助手中打开**你自己的游戏项目**，将解压后的 `SKILL.md` 作为附件交给助手。若工具支持安装本地 Skill，也可以将整个目录命名为 `game-space-upload` 后按工具说明导入。
2. 复制下面这段话。若游戏无法在本机运行，附上 2–4 张干净、不同场景的实机截图。
3. 检查助手交付的封面、图标和文字。进入 [投稿页](https://game-space.app/submit)，在第一步导入生成的 **`submission.zip`**，核对后自行提交。GitHub 下载的工具 ZIP 不能直接用于投稿。

> 请按附件里的 game-space-upload Skill 为当前游戏准备 Game-space 投稿包。先检查项目和运行方式，尽量进入实际可玩场景，截取 2–4 张不同画面。整理中英文标题、玩法、操作和已确认的署名，生成封面、图标及 submission.zip。缺少的信息一次问我。请展示封面预览，告诉我 ZIP 的位置和还需要补填的字段。不要登录或发布。

想换封面时可以直接说「用第 2 张截图做封面，保留角色和标题，另存为 submission-v2.zip」。

## 参加这场 Vibe Jam

[打开 mushenzhen × CYTE 活动页](https://game-space.app/topics/mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours?lang=en)。参加本场活动的作者可把下面这段和 `SKILL.md` 一起发给编程助手。

> 请用 game-space-upload 为当前游戏制作本场 Game Jam 的投稿 ZIP。活动链接是 https://game-space.app/topics/mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours?lang=en 。在 submission.json 顶层写入 `"topicSlug": "mushenzhen-vibe-jam-cyte-build-a-game-in-8-hours"`。请用实机截图做封面和图标，核对可试玩版本、主题契合、AI 使用、预制内容、署名和备用演示视频链接，并向我确认是否愿意上台演示。不要编造资料或填写账号和队伍 ID。打包后展示封面和待补项，我会自己在网站提交。

只在参加本场活动时使用这个标识。其他活动请换成对应页面的地址，普通投稿省略 `topicSlug`。是否开放投稿和队伍资格以网站为准。

## 我的游戏适合哪种方式？

| 游戏情况 | 怎么交 |
| --- | --- |
| 已有在线试玩页 | 提供公开 HTTPS 试玩链接，选择 `url`。 |
| 单文件 HTML 或小型网页游戏 | 选择 `zip`，可附自包含 HTML 或最终静态导出 ZIP。内部 ZIP 根目录应有唯一的 `index.html`，资源使用相对路径。 |
| Unity、Unreal、Godot 原生客户端或大型作品 | 投稿包只放图文资料。自行上传本体，在第 3 步填下载链接与平台（`drive`）或商店链接（`store_only`）。 |
| 还未发布 | 可用 `coming_soon` 和 `url` 准备图文资料。活动投稿需提供可试玩的作品。 |

参加 Game Jam 时，给助手活动页面链接，并确认玩法、主题契合、AI 使用、预制内容、署名、60 秒以内的备用演示视频 HTTPS 链接。线下活动还要确认是否愿意上台演示。队伍归属由网站核对，无需填写数据库 ID。

## 生成的投稿包

```text
submission.zip
├── submission.json
├── icon.jpg             1024 × 1024
├── cover.jpg            940 × 430
├── screenshot-01.jpg
├── screenshot-02.jpg
├── background.jpg       可选
└── game.html            可选，也可以是 game.zip，二选一
```

外层 ZIP 使用扁平的小写文件名，压缩前后均不超过 16 MiB。每张图不超过 4 MiB，截图 1–12 张。内层网页 ZIP 最多 128 项，压缩后最多 8 MiB，解压后最多 16 MiB，单文件最多 8 MiB。过大时可单独上传合规的网页包，或使用外部试玩链接。

## 可选 · 自己运行打包脚本

已将 [SKILL.md](./SKILL.md) 里的 Python 脚本和 JSON 示例单独放在仓库根目录。脚本只处理明确指定的文件。手动使用时自行准备截图、填写资料，并先确认电脑上有 Python 3 和 Pillow。

```bash
git clone --branch open-source --single-branch https://github.com/CYTE-LAB/game-space-upload.git
cd game-space-upload
mkdir my-submission
cd my-submission
cp ../submission.example.json submission.json
```

将真实资料填入 `submission.json`，替换示例中的虚构游戏和下载地址。将两张截图复制到当前目录并命名为 `frame1.png`、`frame2.png`，然后执行

```bash
python3 ../pack.py frame1.png frame2.png
```

可用 `--cover art.png`、`--icon logo.png` 或 `--background bg.png` 指定图片。网页模式先将 `playLinkMode` 改为 `zip` 并移除下载示例字段，再运行

```bash
python3 ../pack.py frame1.png frame2.png --web dist.zip --output submission-web.zip
```

脚本拒绝覆盖已有文件。它会做基础尺寸、大小和 ZIP 完整性检查。请自行检查素材授权、裁切、链接、可玩性和活动必填项，最终以网站校验为准。不要把项目仓库、密钥、私有配置、安装程序或视频本体装进投稿包。

## 许可

工具按 [MIT](./LICENSE) 开源。作者自己的游戏、截图、美术和音乐仍归各自权利人所有。
