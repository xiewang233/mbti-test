<div align="center">

# 🧠 MBTI 人格测试
### MBTI Personality Test · 详细版 40 题

一个用 Python + Tkinter 编写的桌面 MBTI 人格测试程序,**纯本地、零依赖、双击即用**。

测试完成后会给出你的 MBTI 类型、四维度偏好强度可视化,以及完整个性化分析报告。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-windows-lightgrey.svg)](#-使用方法)
[![Stars](https://img.shields.io/github/stars/xiewang233/mbti-test?style=social)](https://github.com/xiewang233/mbti-test/stargazers)

**[下载 exe](#-下载安装) · [快速开始](#-使用方法) · [使用说明书](./使用说明书.md) · [截图预览](#-截图预览)**

</div>

---

## 📌 项目简介

这是一个 **MBTI(Myers-Briggs Type Indicator)人格类型测试** 工具,特色是:

- 🖥️ **桌面端 GUI** — 基于 Python Tkinter,原生体验,无浏览器依赖
- 🔒 **完全本地** — 不联网、不上传数据,你的答案只属于你自己
- 📦 **零配置** — 提供独立 `exe`,普通用户**无需安装 Python**
- 📝 **40 道题完整版** — MBTI 四维度(E/I、S/N、T/F、J/P)各 10 题
- 📊 **可视化偏好强度** — 直观看出你每个维度是强偏好还是接近平衡
- 🌐 **附带网页版** — `index.html` 可直接浏览器打开,移动端友好

---

## ✨ 功能特性

- **40 道精心设计的题目** — MBTI 四维度各 10 题,覆盖完整
  - **E / I**(外向 / 内向)— 精力来源
  - **S / N**(感觉 / 直觉)— 信息获取方式
  - **T / F**(思考 / 情感)— 决策方式
  - **J / P**(判断 / 知觉)— 生活方式
- **可视化四维度偏好强度** — 显示每个维度是 70/30 还是 55/45
- **16 型人格完整个性化分析**,每个类型包含:
  - 人格概述与性格标签
  - 核心优势(4 条)
  - 潜在盲点(4 条)
  - 职业建议
  - 人际与亲密关系分析
  - 同类名人代表
- **支持上一题 / 下一题切换**,中途可以修改答案
- **进度条实时显示**答题进度
- **支持鼠标滚轮**滚动查看完整结果
- **可复制结果**到剪贴板,方便分享

---

## 📥 下载安装

### 方式 1:下载 exe(普通用户推荐)

前往 **[Releases 页面](https://github.com/xiewang233/mbti-test/releases)** 下载最新的 `MBTI测试.exe`,双击即可运行。

> ⚠️ **首次运行 Windows SmartScreen 提示**
>
> Windows 可能弹出蓝色"Windows 已保护你的电脑"窗口:
> 1. 点击 **"更多信息"**
> 2. 点击 **"仍要运行"**
>
> 这是因为程序没有花钱购买代码签名证书,文件本身是安全的(源代码 `mbti_test.py` 完全公开,可自行审计)。

### 方式 2:运行 Python 源码

```bash
git clone https://github.com/xiewang233/mbti-test.git
cd mbti-test
python mbti_test.py
```

依赖:Python 3.7+(Tkinter 是 Python 标准库,无需单独安装)。

### 方式 3:网页版

直接用浏览器打开 `index.html` 即可,无需任何环境。适合手机或临时使用。

---

## 🚀 使用方法

### 桌面版

1. 双击 `MBTI测试.exe`(或运行 `python mbti_test.py`)
2. 阅读欢迎页 → 点击 **「开始测试 →」**
3. 完成 40 道二选一题(可点「上一题」修改)
4. 查看结果,可滚动、复制、重新测试

详细操作见 **[📖 使用说明书](./使用说明书.md)**。

### 网页版

直接打开 `index.html`,在浏览器中答题。

---

## 📂 项目结构

```
mbti-test/
├── mbti_test.py        # Python 源代码(桌面版)
├── index.html          # 网页版(纯静态)
├── mbti_icon.ico       # 程序图标
├── README.md           # 项目说明(本文件)
├── 使用说明书.md        # 详细使用文档
├── LICENSE             # MIT 许可证
└── .gitignore
```

> 💡 可执行文件 `MBTI测试.exe` 不在仓库中,请到 [Releases](https://github.com/xiewang233/mbti-test/releases) 下载。

---

## 🎯 测试原理

MBTI(Myers-Briggs Type Indicator)基于 Carl Jung 的心理类型理论,通过四个维度上的偏好组合,得到 **16 种人格类型**。

| 位置 | 字母 | 含义 |
|------|------|------|
| 第 1 位 | **E** / **I**(Extraversion / Introversion) | 精力来源:外部社交 / 内心世界 |
| 第 2 位 | **S** / **N**(Sensing / Intuition) | 信息获取:具体事实 / 抽象可能 |
| 第 3 位 | **T** / **F**(Thinking / Feeling) | 决策方式:逻辑分析 / 价值感受 |
| 第 4 位 | **J** / **P**(Judging / Perceiving) | 生活方式:计划有序 / 灵活开放 |

**重要提示:**

- MBTI 测的是**偏好**,不是**能力**。喜欢外向不代表不能独处,喜欢思考不代表不会动情。
- 维度强度越接近 50%,说明你在这个维度上**越灵活、越平衡**。
- MBTI 是**自我觉察的工具**,不是定义你的标签或枷锁。
- 测试结果会受当天心情、答题状态影响,把它当作参考,而非教条。

更深入的解读见 **[使用说明书 · 如何理解你的结果](./使用说明书.md#三如何理解你的结果)**。

---

## 📸 截图预览

> 截图待补充。运行后可自行截图并提交 PR :)

| 欢迎页 | 答题页 | 结果页 |
|--------|--------|--------|
| _TODO_ | _TODO_ | _TODO_ |

---

## 🔧 自行打包(开发者)

如果想修改代码后重新生成 exe:

```bash
pyinstaller --onefile --windowed --name "MBTI测试" --icon mbti_icon.ico mbti_test.py
```

打包产物在 `dist/` 目录下。

---

## ❓ 常见问题

- **exe 打不开 / 闪退?** → 见 [使用说明书 · Q5](./使用说明书.md#q5-程序打不开--闪退)
- **每次测结果都不一样?** → 正常,MBTI 测的是偏好,心境会影响答案
- **能用于招聘 / 择偶 / 心理诊断吗?** → **不能。** 详见 [免责声明](#-免责声明)

完整 FAQ 见 **[使用说明书 · 常见问题](./使用说明书.md#四常见问题)**。

---

## 🤝 参与贡献

欢迎通过 Issue / PR 改进题目、分析文案或 UI:

- 发现题目表述不准 → 提 Issue
- 想补充某个人格类型的分析 → 直接 PR
- 想加新功能(导出 PDF、深色模式等)→ 欢迎讨论

---

## ⚠️ 免责声明

- 本测试是**自评工具**,**不能替代专业心理评估**。
- "MBTI" 商标归属 The Myers-Briggs Company,本项目与该公司**无任何关联**。
- 本程序免费、开源,仅供**学习与自我探索**使用。
- 请勿将测试结果用于**招聘筛选、歧视、贴标签**等场景。

---

## 📄 许可证

[MIT License](LICENSE) © 2026 [xiewang233](https://github.com/xiewang233)

可自由使用、修改、分发,请保留原作者署名。

---

<div align="center">

**如果这个项目对你有帮助,欢迎 ⭐ Star 支持!**

[提 Issue](https://github.com/xiewang233/mbti-test/issues) · [发 PR](https://github.com/xiewang233/mbti-test/pulls) · [看 Releases](https://github.com/xiewang233/mbti-test/releases)

</div>
