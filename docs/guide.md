# 使用指南

[返回 README](../README.md) · [模拟课表](schedule-demo.html)

下载项目后，可直接用浏览器打开 `docs/schedule-demo.html`，无需登录。若已显示「已放假」，选第 9 周即可查看截图中的周课表。「今日课程」和「下一节课」会随实际日期变化。

## 生成个人课表

安装 Python 3 后，在项目根目录运行以下命令。Windows 命令提示符中用 `copy` 代替 `cp`。

```sh
python -m pip install -r requirements.txt
cp config.example.json config.json
```

在 `config.json` 中填写 `username`（学号或工号）和 `password`，再运行

```sh
python fetch_schedule.py
```

脚本通过学校统一身份认证查询本人课表，默认生成并打开 `schedule.html`。以后可直接打开网页，调课后重新运行脚本。网页自动更新日期，不会重新查询教务系统。

账号和密码也可分别用环境变量 `XMU_USER`、`XMU_PASS` 提供。每项按命令行参数（`--user`、`--password`）、环境变量、配置文件的顺序取第一个非空值。

`config.json` 含密码，`schedule.html` 含姓名、课程、教师和教室。仓库默认忽略这两个文件，自定义输出文件名时请另行检查，勿公开个人信息。

| 选项 | 用途 |
| --- | --- |
| `--term 20252` | 指定学年学期代码，覆盖 `term`。两者留空时取教务开放列表的第一项 |
| `--week 3` | 打开时选中第 3 周，覆盖 `week`，仍可手动切周 |
| `--no-open` | 只生成页面 |
| `--out out/my.html` | 指定输出文件，自动创建父目录 |

## 日期与周次

`start_date` 填第 1 周的**周一**，格式为 `YYYY-MM-DD`。厦大每周从周日开始，到周六结束。例如填 `2026-09-07`，第 1 周就是 9 月 6 日至 12 日，9 月 13 日进入第 2 周。配置中的日期优先于教务返回的日期，切换学期时记得一并更新。

- 有开学日期时，页面显示每周范围和每天的日期。未指定周次时，页面会跟随当前周，开学前和学期结束后分别显示「未开学」和「已放假」。
- 用 `week`、`--week` 指定周次或在页面上手动切周后，跨日仍保留所选周。打开「仅显示今天」会重新跟随当前周，并暂时禁用切周。
- 两处都没有开学日期时，默认使用生成时教务返回的周次，未取到则用第 1 周。页面不显示日期范围，也无法自动切周。「今日课程」只能按所选周中相同的星期几匹配，「下一节课」提示「未设置学期开始日期」。

## 查看课程

周视图显示周一至周五。「今日课程」和「仅显示今天」都包含周末。点击课程可查看教师、教室、班级、时间和周次。键盘选中课程后按 `Enter` 或空格打开详情，按 `Esc` 关闭。教务只返回节次时，页面按节次表补全上课和下课时间。

「下一节课」按实际时间在整个学期中查找，不受所选周次影响。正在上的课会保留到下课时刻，超过结束时间后自动切到下一节，可跨天、跨周。没有后续课程时显示「暂无后续课程」。

屏幕宽度不超过 720 像素时，若下一节课已在「今日课程」中，页面会直接标出这一节，隐藏顶部的重复卡片。

## 离线检查

脚本查询整学期课表时不传 `ZC`。课程数据嵌在 HTML 中，切周时页面按 `ZCBH` 过滤。生成页面需要保留 `templates/schedule.html`。

```sh
node test/week.mjs
node test/next-lesson.mjs
python test/build_html.py
python tools/build_demo.py
git diff --exit-code -- docs/schedule-demo.html
```

这些检查覆盖周日换周、学期边界、下一节课和嵌入数据。演示由同一模板和 `docs/schedule-demo.json` 生成，不读取个人配置或访问教务。修改模板后，请同步提交重新生成的演示。

浏览器回归需要 Playwright 和 Chromium。运行 `node test/ui.cjs`，也可用 `PLAYWRIGHT_MODULE` 指向已安装的 Playwright。CI 检查 320、390、561、768、900 和 1440 像素视口，覆盖单日模式、跨日换周、下课切换与弹窗键盘操作。

## 图标与示例字体

查看课表只需 HTML 文件。浏览器图标和主屏幕图标使用相对路径，移动页面或指定 `--out` 时，把 `assets/` 和 `manifest.json` 一并放到 HTML 旁。主屏幕应用从所在目录的 `./` 启动。

修改 `assets/icon-source.svg` 后，在装有 CairoSVG 的 Python 环境中运行 `python tools/make_icons.py`，可重新生成网站图标、Apple 触控图标和 Android 常规及自适应图标。

演示页由 `docs/demo-fonts.css` 加载[霞鹜文楷](https://github.com/lxgw/LxgwWenKai)和 [Maple Mono](https://github.com/subframe7536/maple-font)，普通生成页面使用模板默认字体。字体分片及许可文件在 `docs/fonts/`，字体采用 SIL OFL 1.1，文楷 webfont 打包采用 MIT 许可。新增演示文字时检查字形覆盖，截图前等待 `document.fonts.ready`。
