# 节属性映射 (Section Attributes)

| OOXML 属性 (XPath/Element) | ODT 属性 (XPath/Element) | 转换逻辑 (Logic) | 状态 (Status) | 备注 (Remarks) |
| :--- | :--- | :--- | :--- | :--- |
| `w:sectPr/w:pgSz/@w:w` | `style:page-layout-properties/@fo:page-width` | twips -> length | [空白] | |
| `w:sectPr/w:pgSz/@w:h` | `style:page-layout-properties/@fo:page-height` | twips -> length | [空白] | |
| `w:sectPr/w:pgSz/@w:orient` | `style:page-layout-properties/@style:print-orientation` | `landscape` -> `landscape`, `portrait` -> `portrait` | [空白] | |
| `w:sectPr/w:pgMar/@w:top` | `style:page-layout-properties/@fo:margin-top` | twips -> length | [空白] | |
| `w:sectPr/w:pgMar/@w:bottom` | `style:page-layout-properties/@fo:margin-bottom` | twips -> length | [空白] | |
| `w:sectPr/w:pgMar/@w:left` | `style:page-layout-properties/@fo:margin-left` | twips -> length | [空白] | |
| `w:sectPr/w:pgMar/@w:right` | `style:page-layout-properties/@fo:margin-right` | twips -> length | [空白] | |
| `w:sectPr/w:cols/@w:num` | `style:page-layout-properties/style:columns/@fo:column-count` | integer -> integer | [空白] | |
| `w:sectPr/w:cols/@w:space` | `style:page-layout-properties/style:columns/@fo:column-gap` | twips -> length | [空白] | |
| `w:sectPr/w:docGrid/@w:linePitch` | `style:page-layout-properties` | 网格设置 -> 行高/网格配置 | [待确认] | 极难完美映射 |
| `w:sectPr/w:titlePg` | `style:master-page` context | First page header/footer logic | [待确认] | ODF 通过 master-page 切换实现 |
