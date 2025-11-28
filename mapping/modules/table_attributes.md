# 表格属性映射 (Table Attributes)

| OOXML 属性 (XPath/Element) | ODT 属性 (XPath/Element) | 转换逻辑 (Logic) | 状态 (Status) | 备注 (Remarks) |
| :--- | :--- | :--- | :--- | :--- |
| `w:tblPr/w:tblInd/@w:w` | `style:table-properties/@fo:margin-left` | twips -> length (Align table) | [空白] | 取决于表格对齐方式 |
| `w:tblPr/w:jc/@w:val` | `style:table-properties/@table:align` | `left`->`left`, `center`->`center`, `right`->`right` | [空白] | |
| `w:tblPr/w:tblBorders` | `style:table-properties` | Map top/bottom/left/right/inside borders to `@fo:border-*` | [待确认] | ODF 表格边框模型与 HTML 类似，OOXML 更复杂 |
| `w:tblPr/w:tblCellMar` | `style:table-cell-properties/@fo:padding` | Default cell margins -> cell padding | [空白] | 实际上是单元格属性的默认值 |
| `w:tblPr/w:tblW/@w:w` | `style:table-properties/@style:width` | twips/pct -> length/percentage | [空白] | |
| `w:tblPr/w:shd/@w:fill` | `style:table-properties/@fo:background-color` | Hex -> Hex | [空白] | 表格背景 |
| `w:trPr/w:trHeight/@w:val` | `style:table-row-properties/@style:row-height` | twips -> length | [空白] | 还有 rule 属性 (atLeast/exact) |
| `w:tcPr/w:gridSpan/@w:val` | `table:table-cell/@table:number-columns-spanned` | integer -> integer | [空白] | |
| `w:tcPr/w:vMerge` | `table:table-cell/@table:number-rows-spanned` | `restart` -> start counting, `continue` -> increment count | [待确认] | 逻辑转换非常不同，需在 Context 中处理 |
| `w:tcPr/w:tcBorders` | `style:table-cell-properties` | Cell level borders overriding table borders | [空白] | |
