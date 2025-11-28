# 字段映射表规范

| OOXML 属性 (XPath/Element) | ODT 属性 (XPath/Element) | 转换逻辑 (Logic) | 状态 (Status) | 备注 (Remarks) |
| :--- | :--- | :--- | :--- | :--- |
| `w:p/w:pPr/w:jc/@w:val` | `style:paragraph-properties/@fo:text-align` | `left` -> `start`, `right` -> `end`, `center` -> `center`, `both` -> `justify` | [空白] | 需确认 ODT 版本兼容性 |
| `w:r/w:rPr/w:b` | `style:text-properties/@fo:font-weight` | 存在则为 `bold`, 否则 `normal` | [空白] | |

## 说明
- **OOXML 属性**: 填写具体的 XML 路径或属性名。
- **ODT 属性**: 填写对应的 ODF XML 路径 or 属性名。
- **转换逻辑**: 描述值如何转换，或者结构如何变换。
- **状态**: `[通过]`, `[待确认]`, `[未通过]`, `[空白]`。
- **备注**: 任何附加信息，包括样张中未体现的情况。
