# docx_conversion_context 映射分析

**源文件**: `OdfFile/Reader/Converter/docx_conversion_context.cpp`
**核心功能**: ODF -> OOXML 转换上下文，负责文档结构、段落/文本/表格属性的序列化。

## 1. 属性映射表

| C++ 函数 (Function) | OOXML 属性 | ODT 属性 | 转换逻辑 (Code Logic) | 涉及测试文件 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `process_section` | `w:cols/@w:num` | `style:columns/@fo:column-count` | `style_columns->fo_column_count_` -> `w:num` | `61364.odt` | [通过] |
| `process_section` | `w:cols/@w:sep` | `style:column-sep` | `style:column-sep` not "none" -> `w:sep="true"` | `61364.odt` (implied) | [待确认] |
| `process_section` | `w:cols/w:col/@w:w` | `style:column/@style:rel-width` | 计算逻辑: `page_width * percent` -> twips | `61364.odt` | [通过] |
| `dump_settings_core` | `dcterms:created` | `meta:creation-date` | `DocProps().creation_date_` -> `dcterms:created` | N/A | [无测试] |
| `dump_settings_core` | `dc:creator` | `meta:initial-creator` | `DocProps().dc_creator_` -> `dc:creator` | N/A | [无测试] |
| `serialize_paragraph_style` | `w:pPr/w:pStyle/@w:val` | `style:style/@style:parent-style-name` | `ParentId` -> `w:pStyle` | `61364.odt` | [通过] |
| `serialize_paragraph_style` | `w:pPr/w:outlineLvl/@w:val` | `text:p/@text:outline-level` | `Attr->outline_level_` -> `w:outlineLvl` | `61364.odt` | [通过] |

## 2. 详细逻辑分析

### 2.1 分栏 (`process_section`)
代码位于 `docx_conversion_context.cpp` 的 `process_section` 函数。
- **输入**: `odf_reader::style_columns` 对象。
- **逻辑**:
    - 如果存在 `fo:column-count`，直接写入 `w:num`。
    - 如果存在 `style:column-sep` 且样式不为 "none"，设置 `w:sep` 为 true。
    - 遍历 `style:column` 子元素，计算每一栏的宽度 (`w:w`) 和间距 (`w:space`)。
        - 宽度计算依赖于页面总宽 (`fo:page-width`) 减去页边距 (`fo:margin-left/right`)，然后按百分比分配。
- **测试验证**: `61364.odt` 包含 `<style:columns fo:column-count="2">`，验证了该逻辑的覆盖。

### 2.2 段落属性 (`process_paragraph_attr` / `serialize_paragraph_style`)
虽然 `docx_conversion_context.cpp` 负责序列化 `w:pPr` 标签，但具体的属性（如 `w:jc`, `w:spacing`）是通过调用 `get_styles_context().paragraph_nodes()` 获取的。
- 这意味着 `docx_conversion_context` 依赖 `style_paragraph_properties::docx_convert` (在 `style_paragraph_properties.cpp` 中) 来生成具体的 XML 片段。
- `docx_conversion_context` 主要处理结构性的属性，如 `w:pStyle` (继承) 和 `w:outlineLvl` (大纲级别)。

### 2.3 文档属性 (`dump_settings_core`)
- 直接读取 `odf_document_->odf_context().DocProps()` 中的元数据。
- 映射关系明确：`creation_date_` -> `dcterms:created`。

## 3. 遗留问题
- 具体的文本属性（加粗、斜体）和段落属性（对齐、缩进）的**生成逻辑**不在本文件中，而是在 `OdfFile/Reader/Format/` 下的 `style_paragraph_properties.cpp` 和 `style_text_properties.cpp` 中。需要后续分析这些文件。
- 本文件主要作为调度器和结构生成器。
