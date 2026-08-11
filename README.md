# sci-feasibility-report-skill

![GitHub License](https://img.shields.io/github/license/cccsean/sci-feasibility-report-skill)
![GitHub stars](https://img.shields.io/github/stars/cccsean/sci-feasibility-report-skill)
![GitHub last commit](https://img.shields.io/github/last-commit/cccsean/sci-feasibility-report-skill)

一个用于撰写/修订科研课题**可行性报告**的 Codex Skill：把**生物信息学筛查**与
**湿实验规划**整合进同一份报告，并一键输出排版 PDF。

> A Codex skill for writing scientific research **feasibility reports** that
> integrate **bioinformatics screening** and **wet-lab planning**, and render a
> typeset PDF with one command.
>
> バイオインフォマティクス解析（スクリーニング）と**湿実験計画**を統合した
> 研究課題の**実現可能性報告書**を作成し、組版 PDF を出力する Codex スキル。

---

## ✨ 特点 / Features

- **标准十二节结构**：立项依据（含 PMID）→ 科学假说与机制图 → 生信验证全过程
  → 通路修正 → 新颖性与竞争力分析 → 湿实验设计 → 可行性分析 → 参考文献；
- **证据先于结论**：每个生信阶段都写明「目的 → 方法 → 为什么 → 结果」，
  每张图紧跟解释；
- **诚实呈现阴性结果**：相关性不显著、受体缺失等如实写入，并转化为湿实验问题；
- **主动回应新意质疑**：内置差异化对比模板（组织/细胞/信号方向/中间表型/
  证据层次），把新意只留在空白区；
- **一键 PDF**：内置 Markdown → 排版 PDF 工具（中文宋体、表格、图片、页码）；
- **开箱即用模板**：报告骨架模板 + 逐节撰写规范。

---

## 📥 下载方式 / Download

### 方式一：GitHub 页面下载 ZIP

打开仓库页，点绿色 **Code ▾ → Download ZIP**，解压即可。

### 方式二：git clone

```bash
git clone https://github.com/cccsean/sci-feasibility-report-skill.git
```

### 方式三：一键安装到 Codex（推荐）

```bash
curl -fsSL https://raw.githubusercontent.com/cccsean/sci-feasibility-report-skill/main/install.sh | bash
```

脚本会把 skill 安装到 `~/.codex/skills/feasibility-report/`，重启 Codex 或
新开会话后自动生效。

---

## 🚀 使用方法 / Usage

安装后直接对 Codex 说：

```text
写一份可行性报告
把这个课题做成可行性报告
修订一下可行性报告，加入新的生信结果
```

Codex 会自动触发本 skill，按标准结构生成中文 Markdown，并调用内置脚本
输出排版 PDF。

### 手动转 PDF

```bash
python3 md_to_pdf.py <报告.md> <输出.pdf> "报告标题" "页眉" "副标题"
```

---

## 📁 目录结构 / Structure

```text
sci-feasibility-report-skill/
├── SKILL.md                                  # 触发描述 + 工作流程 + 质量规则
├── agents/openai.yaml                        # 界面元数据（显示名/简介/默认提示词）
├── references/report-structure.md            # 十二节撰写规范（示例 + 常见错误）
├── scripts/md_to_pdf.py                      # Markdown → 排版 PDF 工具
├── assets/template-feasibility-report.md     # 报告骨架模板
├── install.sh                                # 一键安装脚本
└── LICENSE                                   # MIT License
```

---

## 🔄 更新方式 / Update

```bash
git -C ~/.codex/skills/feasibility-report pull origin main
```

---

## 📄 License

[MIT](LICENSE) © 2026 cccsean
