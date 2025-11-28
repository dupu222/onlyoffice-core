# Mapping Source File To-Do List

此清单基于项目源代码结构 (`OdfFile/Reader/Converter` 和 `OdfFile/Writer/Converter`) 整理。

## Reader (ODF -> OOXML)
| 源文件 (Source File) | 对应功能 (Functionality) | 状态 (Status) | 备注 (Remarks) |
| :--- | :--- | :--- | :--- |
| `docx_conversion_context.cpp` | 文档结构、分栏、大纲 | [已完成] | 核心属性委托给 style 类处理 |
| `docx_table_context.cpp` | 表格结构与属性 | [已完成] | 重点处理合并逻辑 |
| `docx_drawing.cpp` | 绘图、图片、形状 | [待开始] | |
| `ConvertOO2OOX.cpp` | 文档级结构、分发逻辑 | [待开始] | |

## Writer (OOXML -> ODF)
| 源文件 (Source File) | 对应功能 (Functionality) | 状态 (Status) | 备注 (Remarks) |
| :--- | :--- | :--- | :--- |
| `DocxConverter.cpp` | 核心文档结构、段落、文本 | [待开始] | |
| `XlsxConverter.cpp` | 电子表格结构 | [待开始] | |
| `PptxConverter.cpp` | 演示文稿结构 | [待开始] | |

## 更新日志
- 2024-05-22 - 重置任务清单，基于源代码分析。
- 2024-05-22 - 完成 `docx_conversion_context.cpp` 分析。
- 2024-05-22 - 完成 `docx_table_context.cpp` 分析。
