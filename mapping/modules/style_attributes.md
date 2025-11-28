# 样式属性映射 (Style Attributes)

| OOXML 属性 (XPath/Element) | ODT 属性 (XPath/Element) | 转换逻辑 (Logic) | 状态 (Status) | 备注 (Remarks) |
| :--- | :--- | :--- | :--- | :--- |
| `w:style/@w:type` | `style:style/@style:family` | `paragraph`->`paragraph`, `character`->`text`, `table`->`table` | [空白] | |
| `w:style/@w:styleId` | `style:style/@style:name` | Internal ID -> Style Name | [空白] | 需处理命名冲突 |
| `w:style/w:name/@w:val` | `style:style/@style:display-name` | User visible name -> Display Name | [空白] | |
| `w:style/w:basedOn/@w:val` | `style:style/@style:parent-style-name` | Inheritance reference | [空白] | |
| `w:style/w:next/@w:val` | `style:style/@style:next-style-name` | Next paragraph style | [空白] | |
| `w:style/w:qFormat` | N/A | Quick format flag, no direct ODF equivalent | [空白] | 用于 UI 显示 |
| `w:style/w:uiPriority` | N/A | UI sorting order | [空白] | 用于 UI 显示 |
| `w:style/w:hidden` | `style:style/@style:hidden` | `on` -> `true` | [空白] | |
| `w:style/w:semiHidden` | N/A | UI hiding | [空白] | |
| `w:style/w:unhideWhenUsed` | N/A | UI hiding | [空白] | |
