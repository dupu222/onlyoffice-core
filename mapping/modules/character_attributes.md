# 字符属性映射 (Character Attributes)

| OOXML 属性 (XPath/Element) | ODT 属性 (XPath/Element) | 转换逻辑 (Logic) | 状态 (Status) | 备注 (Remarks) |
| :--- | :--- | :--- | :--- | :--- |
| `w:rPr/w:b` | `style:text-properties/@fo:font-weight` | `on`/`true` -> `bold`, otherwise `normal` | [空白] | |
| `w:rPr/w:i` | `style:text-properties/@fo:font-style` | `on`/`true` -> `italic`, otherwise `normal` | [空白] | |
| `w:rPr/w:u/@w:val` | `style:text-properties/@style:text-underline-style` | `single` -> `solid`, `double` -> `double`, etc. | [空白] | 线型映射需完善 |
| `w:rPr/w:sz/@w:val` | `style:text-properties/@fo:font-size` | Half-points (1/144 inch) -> Points (pt) | [空白] | |
| `w:rPr/w:color/@w:val` | `style:text-properties/@fo:color` | Hex RGB -> Hex RGB (#RRGGBB) | [空白] | 需处理 `auto` 值 |
| `w:rPr/w:highlight/@w:val` | `style:text-properties/@fo:background-color` | Word preset colors (e.g. `yellow`) -> Hex RGB | [空白] | ODF 没有 highlight 只有 background |
| `w:rPr/w:rFonts/@w:ascii` | `style:text-properties/@style:font-name` | Font name string | [空白] | |
| `w:rPr/w:vertAlign/@w:val` | `style:text-properties/@style:text-position` | `superscript` -> `super`, `subscript` -> `sub` | [空白] | 往往伴随字号缩小 |
| `w:rPr/w:caps` | `style:text-properties/@fo:text-transform` | `on` -> `uppercase` | [空白] | |
| `w:rPr/w:smallCaps` | `style:text-properties/@fo:font-variant` | `on` -> `small-caps` | [空白] | |
| `w:rPr/w:strike` | `style:text-properties/@style:text-line-through-style` | `on` -> `solid` | [空白] | |
| `w:rPr/w:dstrike` | `style:text-properties/@style:text-line-through-type` | `on` -> `double` | [空白] | 需组合 text-line-through-style=solid |
| `w:rPr/w:vanish` | `style:text-properties/@text:display` | `on` -> `none` (or similar mechanism) | [待确认] | ODF 隐藏文本机制不同 |
| `w:rPr/w:lang/@w:val` | `style:text-properties/@fo:language` | ISO language code | [空白] | |
| `w:rPr/w:shd/@w:fill` | `style:text-properties/@fo:background-color` | Hex -> Hex | [空白] | 字符底纹 |
