# Photo Archive Shrinker：批量压缩 JPG 照片文件夹，可撤销

![一张踏板摩托车的老照片，背后是 Photo Archive 字样](images/banner.png)

[English](README.md) · **中文** · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Photo Archive Shrinker 能把已经交付的 JPG 照片缩小到原来的约三分之一，让照片存档少占空间。它在你自己的 Windows 电脑上使用 Google 的 jpegli 编码器，保留像素尺寸、EXIF、星级和色彩配置文件，并把每张原图移到单独的文件夹。

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="下载 Windows 版 (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="打赏支持" height="46"></a>
</p>

**为什么选它**

- **整个文件夹可撤销**：原图会移到一旁，一条命令即可恢复
- **又快又小**：在我的测试中比 Caesium 快 1.6 倍，在测得画质基本相同的情况下文件小 10%
- **默认安全**：先模拟，并保留 EXIF 数据

> [!NOTE]
> **早期版本 (0.1)。** 压缩整个存档之前，请先以 100% 大小对比几张样片。

![演示: Photo Archive Shrinker](images/demo.gif)

## 测试情况

| 环境 | 结果 |
| --- | --- |
| 90 张修过的照片，尼康 Z 6II，2400 万像素 | 14 秒内从 0.75 GB 降到 0.20 GB。元数据不变，撤销后文件与原来完全一致。 |
| 36,606 张已交付的照片，使用我之前的脚本和相同的编码设置 | 从 148.7 GB 降到 39.4 GB，没有错误 |
| 其他相机的照片 | 未测试 |

## 功能

- 在所有子文件夹中查找以极高质量保存的 JPG。
- 以质量 80 重新保存。我以 100% 大小对比时，很难看出差别。
- 跳过已经很小的照片，所以再次运行也不会重复压缩。
- 跳过损坏的文件、动态照片，以及缩小不到 10% 的照片。

## 系统要求和依赖

| 项目 | 是否必需 | 获取方式 |
| --- | --- | --- |
| Windows 10 / 11 | 是 | 已在 Windows 11 上测试 |
| cjpegli 0.11.2 | 是 | 已包含在 ZIP 中。从源代码运行时，`get-cjpegli.ps1` 会从 libjxl 官方版本下载（52 MB）。 |
| 可用空间 | 是 | 约为照片大小的三分之一，直到你删除原图 |
| Python 3.11+ | 否 | 仅在直接运行源代码时需要：Python 3.11 或更高版本。ZIP 版不需要。 |

## 快速开始

![四个步骤：对比、模拟、压缩、撤销](images/steps.png)

1. 下载并解压 ZIP，打开 **shrink.exe**。
2. 把照片文件夹拖到窗口中，按回车键。第一次只是统计，不会更改任何内容。
3. 输入 `YES` 开始压缩。
4. 检查结果。满意后，自己删除 `_originals` 文件夹，这时空间才会释放。

## 如何保护你的数据

- 原图会移到 `<文件夹>_originals`，本工具绝不会删除它们。
- `--undo` 会把原图放回去。压缩后又编辑过的照片不会被改动。
- 可以随时停止，再次运行即可继续。
- 不会上传任何内容。

## 命令行

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

## 配合 Claude Code、Codex 或其他 AI 命令行工具使用

[`AGENTS.md`](AGENTS.md) 会告诉 AI 如何安全操作。在克隆的文件夹中打开你的工具，然后粘贴：

> 阅读 AGENTS.md。先运行模拟，向我解释结果，在做任何更改之前先问我。

## 与其他工具对比

| 工具 | 价格 | Windows 版下载大小 |
|---|---|---|
| **Photo Archive Shrinker** | **免费** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | 免费 | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | $59（未打折） | – |

核对日期：2026 年 12 月 30 日。Caesium 和 JPEGmini 有图形窗口，支持更多格式。Photo Archive Shrinker 专为整个 JPG 存档设计：原图会移到一旁，一条命令即可恢复。

速度测试：40 张 2400 万像素照片，共 340 MB。Photo Archive Shrinker 用时 4.9 秒，得到 40 MB；Caesium（命令行版 1.5.0，质量 83）用时 7.6 秒，得到 44 MB，两者用 SSIMULACRA2 测得的画质基本相同。AMD Ryzen 5 5600X，Windows 11。

## 常见问题

**画质会下降吗？** 会有一点：JPG 压缩无法逆转。需要大幅打印或再次编辑的照片，请保留原图。

**为什么磁盘空间没有变多？** 因为原图还在。检查照片并删除 `_originals` 文件夹后，空间才会释放。

**支持 RAW 文件吗？** 不支持，只处理 JPG。

**可以选择质量吗？** 可以，`--quality` 的范围是 60 到 95，默认为 80。

## 更多免费工具

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.zh-CN.md): 将 SD 卡复制到两个硬盘并校验每个文件
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.zh-CN.md): 在 Lightroom Classic 中批量调整曝光和白平衡，从你自己的修图中学习
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.zh-CN.md): 找出从未导出的 RAW 照片并移到单独的文件夹
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.zh-CN.md): 通过 USB 将安卓手机照片复制到电脑并校验
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.zh-CN.md): 通过 ADB 停用安卓预装软件，无需 root，可恢复
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.zh-CN.md): 为已 root 的 LG webOS 电视释放内存
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.zh-CN.md): 在电脑上把外语广播转成文字，并为 Claude 提供 MCP 服务器
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.zh-CN.md): 用 Git 保存 WordPress 页面和文章的历史记录

## 参与贡献

请提交 [issue](../../issues)，写明相机型号、导出 JPG 的软件和看到的提示。请不要发布客户的照片。

有问题或想法？欢迎到 [Discussions](../../discussions) 交流。

## 许可证

[PolyForm Noncommercial 1.0.0](LICENSE)。 可免费使用，包括用于你自己的收费摄影和视频工作。如果要出售、作为服务提供或集成到商业产品中，请先通过 [issue](../../issues) 联系。 本项目为独立项目，与 Google, Adobe, Nikon 无关。使用风险由你自行承担。 ZIP 中包含 libjxl 的 cjpegli，适用其自身的 BSD 许可证。

横幅中的两张照片来自 Pixabay（[主图](https://pixabay.com/photos/bike-porto-portugal-3875191/)、[竖起大拇指的手](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)），仍适用 [Pixabay 内容许可](https://pixabay.com/service/license-summary/)。
