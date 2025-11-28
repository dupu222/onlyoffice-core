# docx_table_context 映射分析

**源文件**: `OdfFile/Reader/Converter/docx_table_context.cpp`
**核心功能**: ODF -> OOXML 表格、行、单元格属性及合并逻辑的转换。

## 1. 属性映射表

| C++ 函数 (Function) | OOXML 属性 | ODT 属性 | 转换逻辑 (Code Logic) | 涉及测试文件 | 状态 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `start_covered_cell` | `w:tc/w:tcPr/w:vMerge/@w:val` | `table:number-rows-spanned` | `val="continue"` if inside span | N/A | [待确认] |
| `start_covered_cell` | `w:tc/w:tcPr/w:gridSpan/@w:val` | `table:number-columns-spanned` | `column_spanned() + 1` | N/A | [待确认] |
| `start_covered_cell` | `w:tc/w:tcPr` | `style:table-cell-properties` | via `style_instance->content()->docx_convert()` | `61364.odt` (implied) | [通过] |

## 2. 详细逻辑分析

### 2.1 单元格合并 (`start_covered_cell`)
- **ODF 模型**: 使用 `table:number-rows-spanned` 和 `table:number-columns-spanned` 定义跨度。
- **OOXML 模型**: 使用 `w:vMerge` (restart/continue) 和 `w:gridSpan`。
- **转换逻辑**:
    - `docx_table_state` 维护 `rows_spanned_` 向量来跟踪当前列的行合并状态。
    - 如果检测到是被覆盖的单元格 (`rows_spanned_[col].num() > 0`)：
        - 输出 `<w:vMerge w:val="continue" />`。
        - 如果还有列合并 (`column_spanned() > 0`)，输出 `<w:gridSpan ... />`。
        - 调用 `style_instance->content()->docx_convert` 转换单元格样式。
- **注意**: 起始单元格的处理逻辑（`w:vMerge="restart"`）似乎不在此函数中显式处理，可能在 `start_cell` 或样式转换中处理，或者默认为 restart。需要进一步检查 `style_table_cell_properties`。

### 2.2 样式转换
- 核心样式转换委托给 `style_instance`。
- `61364.odt` 的分析显示 `styles.xml` 中包含 `style:table-properties` 和 `style:table-row-properties`，验证了 ODF 表格样式的存在。

## 3. 遗留问题
- 需要分析 `style_table_properties.cpp` 和 `style_table_cell_properties.cpp` 以获取具体的边框、背景色、宽高等属性映射。
- `docx_table_context.cpp` 主要处理合并逻辑的拓扑结构转换。
