---
name: majia-android-release
description: 用于 majia 仓库中新 Flutter 应用首次接入 Android 签名、配置 GitHub Actions Secrets、构建并验收签名 AAB、继续已有云构建或复验本地 AAB。适用于“为新应用打签名 AAB”等请求。仅限 Android，不处理商店上架。
---

# majia Android 签名云打包

在用户指定的可信 majia 项目中运行 `git rev-parse --show-toplevel`，切换到该根目录。先读项目内的 `docs/android-packaging.md`（[在线说明](https://github.com/use032026/majia/blob/main/docs/android-packaging.md)），核对 `./android-release` 和 `.github/scripts/android_release/cli.py`。技能安装目录只提供操作说明。缺少上述文件时，先定位完整项目，不在 Skills 仓库或其他应用中尝试打包。

新电脑需准备 Python 3.9+、Git、JDK、bundletool。联网操作（含远端预检）还需已登录并具备相应权限的 GitHub CLI，确认 origin 的拉取和推送地址都唯一指向 `use032026/majia`。不自动更改远端地址或切换账号。

## Android 操作流程

- 取用户指定的登记键或 `apps/...` 路径。版本默认使用 pubspec，用户给出的 1.0.0（1）转为 `--version 1.0.0+1`，不要沿用示例应用的身份或版本。
- 先运行 `./android-release APP`。退出码 2 时区分参数错误和待办项。单纯检查、要求缺项清单时只报告结果。已有签名目录名与应用名不同，核对身份后传 `--signing-dir`。有历史发布记录时先确认原上传证书，不能借首次接入重建旧密钥。
- 用户授权新应用完整接入时，用 `./android-release apps/NEW --bootstrap`。它会写入本地签名、补齐缺失的仓库 Secrets、提交接入配置和应用已暂存的文件、按需推送 main 并打包。审阅 git diff 和未跟踪文件，仅将本次获授权的应用源码按精确路径暂存。绝不提交签名、凭据、产物或其他任务的修改。若用户要求保留提交或推送给自己，只做只读检查并提供计划。
- 已接入应用用 `./android-release APP --build`。只有用户同时授权发布代码时才加 `--push`。不要因为已有签名或之前推送过就推断本次授权。脚本不上传 Google Play。
- 触发后等待验收。连接中断或未返回唯一链接时，先在 Actions 核对应用、main 提交及运行编号，使用 `--resume RUN_ID` 加原版本继续。不要盲目再次触发。已有产物用 `--verify /path/to/file.aab` 离线复验。
- 汇报实际提交、运行链接、AAB 和 verification.json 路径、包名、版本、证书匹配、告警和未验证范围。不要输出密码或密钥。遵循项目的 post-build-cleanup 要求，保留签名、交付物和验证证据。
