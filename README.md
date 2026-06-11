# Naturalize Academic Writing

> 让论文表达更自然，而不是把一种模板腔替换成另一种模板腔。

[![Codex Skill](https://img.shields.io/badge/Codex-Agent%20Skill-111827)](https://developers.openai.com/codex/skills)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-4%20passed-brightgreen)](tests/test_skill_scripts.py)

`naturalize-academic-writing` 是一套面向中文论文、课程设计、毕业设计和技术报告的 Codex Agent Skill。

它不会粗暴地对全文进行同义词替换，而是先分析每个段落中的专有名词、引用、数字和文档对象，再选择更合适的修改方式：

- 专有名词密集的句子：保留关键内容，压缩冗余表达。
- 普通分析性段落：适度展开，让论述更自然、更具体。
- 重复、机械的短句：调整句式和节奏，减少模板化表达。
- 已经自然准确的内容：尽量不改。

## 为什么做这个 Skill？

常见的论文改写工具容易出现这些问题：

- 把全文的“通过”统一替换成“借助”，产生新的固定模板。
- 为了改写而改写，导致专业术语、数字或引用丢失。
- 修改 `.docx` 时误删图片、公式或浮动对象。
- 连封面、目录、致谢和参考文献也一起改掉。
- 为追求所谓检测结果，加入语病、虚构内容或不准确表达。

这个 Skill 的核心目标很简单：

**让文字更像认真组织过的学术表达，同时守住事实与文档完整性。**

## 核心能力

### 自适应段落改写

根据段落特征选择压缩、展开、重构或保留，而不是对所有句子使用同一套替换规则。

### 专有名词与证据保护

自动识别并保护：

- `Spring Boot`、`Docker Compose`、`MySQL` 等专有名词
- `[1]`、`[2]` 等引用标记
- `120ms`、年份和其他数字
- 命令、API 路径、文件名与代码标识符

### DOCX 安全保护

在改写前识别正文范围和嵌入对象。包含图片、图表、公式或字段的段落默认不会被直接替换，避免图片锚点意外丢失。

### 改写后完整性校验

交付前自动比较源文件与输出文件，检查：

- 正文之外是否被修改
- 引用、数字和专有名词是否丢失
- 段落数、分节数是否一致
- 图片和媒体文件是否完整

如果校验失败，Skill 会要求修复后重新验证，而不是直接交付损坏的文档。

## 安装

### 安装到 Codex

```powershell
git clone https://github.com/bucai1011/naturalize-academic-writing.git `
  "$HOME\.codex\skills\naturalize-academic-writing"
```

重启 Codex 后即可使用。

### 安装脚本依赖

```powershell
pip install -r requirements.txt
```

## 使用方式

在 Codex 中直接输入：

```text
使用 $naturalize-academic-writing 修改这篇论文的正文。
适度调整句式，使表达更自然，同时严格保留专有名词、引用、数字、结论和原有排版。
文件地址为：C:\path\论文.docx
```

也可以指定更加明确的要求：

```text
使用 $naturalize-academic-writing 修改第 1 章至第 5 章。
专有名词密集的句子适当压缩，普通分析段落适度展开。
不要修改摘要、目录、致谢和参考文献。
```

## DOCX 分析工具

改写前分析正文范围、保护项和嵌入对象：

```powershell
python scripts/analyze_docx.py input.docx `
  --body-start "1 正文" `
  --body-end "致 谢" `
  --output analysis.json
```

## 完整性校验工具

改写完成后验证文档：

```powershell
python scripts/validate_integrity.py input.docx output.docx `
  --body-start "1 正文" `
  --body-end "致 谢" `
  --output integrity.json
```

校验成功时，报告中的 `valid` 为 `true`。

## 改写原则

| 文本情况 | 处理策略 |
|---|---|
| 专有名词、命令、数字和引用较多 | 压缩周围描述，完整保留保护项 |
| 抽象表达密集、专有名词较少 | 在原文支持范围内适度展开 |
| 高频重复“通过、实现、能够、提高” | 重构整句，而非机械替词 |
| 测试结果句式高度重复 | 直接陈述实际观察结果 |
| 段落含图片、公式或字段 | 默认保持不动 |
| 原文已经自然准确 | 最小化修改 |

## 项目结构

```text
naturalize-academic-writing/
├── SKILL.md
├── agents/openai.yaml
├── scripts/
│   ├── analyze_docx.py
│   ├── docx_common.py
│   └── validate_integrity.py
├── references/
│   ├── rewriting-strategies.md
│   └── docx-safety.md
└── tests/
    └── test_skill_scripts.py
```

## 运行测试

```powershell
python -m unittest discover -s tests -v
```

## 重要说明

- 本项目用于改善学术文本的自然度、清晰度与可读性。
- 不会虚构事实、文献、数据或实验结论。
- 不建议通过故意加入语病、错别字等方式修改论文。
- AIGC 检测工具存在波动和误判，本项目不承诺达到某个特定检测分数。
- 使用 AI 辅助修改论文时，请遵守所在学校、期刊或机构的学术诚信规范。

## License

[MIT License](LICENSE)
