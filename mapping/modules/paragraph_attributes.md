# 段落属性映射 (Paragraph Attributes)

| OOXML 属性 (XPath/Element) | ODT 属性 (XPath/Element) | 转换逻辑 (Logic) | 状态 (Status) | 备注 (Remarks) |
| :--- | :--- | :--- | :--- | :--- |
| `w:pPr/w:jc/@w:val` | `style:paragraph-properties/@fo:text-align` | `left`->`start`, `right`->`end`, `center`->`center`, `both`->`justify` | [空白] | ODF 使用 start/end 适应 Bidi |
| `w:pPr/w:spacing/@w:before` | `style:paragraph-properties/@fo:margin-top` | `w:before` (twips) -> `fo:margin-top` (cm/in). 1 twip = 1/20 pt. | [空白] | 需单位换算 |
| `w:pPr/w:spacing/@w:after` | `style:paragraph-properties/@fo:margin-bottom` | `w:after` (twips) -> `fo:margin-bottom` (cm/in) | [空白] | 需单位换算 |
| `w:pPr/w:spacing/@w:line` | `style:paragraph-properties/@fo:line-height` | 复杂逻辑: 如果 `w:lineRule` 是 `auto`，值为 240ths of a line; 如果 `exact`/`atLeast`，值为 twips。 | [待确认] | ODF通常用百分比或固定值 |
| `w:pPr/w:ind/@w:left` | `style:paragraph-properties/@fo:margin-left` | twips -> length | [空白] | |
| `w:pPr/w:ind/@w:right` | `style:paragraph-properties/@fo:margin-right` | twips -> length | [空白] | |
| `w:pPr/w:ind/@w:firstLine` | `style:paragraph-properties/@fo:text-indent` | twips -> length. 正值表示首行缩进。 | [空白] | |
| `w:pPr/w:ind/@w:hanging` | `style:paragraph-properties/@fo:text-indent` | twips -> length. 负值表示悬挂缩进 (`-value`). | [空白] | 需确认 ODF 处理悬挂的方式 |
| `w:pPr/w:outlineLvl/@w:val` | `text:p/@text:outline-level` | Direct integer mapping (0-9) | [空白] | |
| `w:pPr/w:keepNext` | `style:paragraph-properties/@fo:keep-with-next` | `on`/`true` -> `always` | [空白] | |
| `w:pPr/w:keepLines` | `style:paragraph-properties/@fo:keep-together` | `on`/`true` -> `always` | [空白] | |
| `w:pPr/w:widowControl` | `style:paragraph-properties/@fo:widows` | `on` -> `2` (default), `off` -> `0`? | [待确认] | ODF 是整数值 |
| `w:pPr/w:contextualSpacing` | `style:paragraph-properties/@style:contextual-spacing` | `on`/`true` -> `true` | [空白] | |
| `w:pPr/w:pBdr` | `style:paragraph-properties` (borders) | 需要映射 top/bottom/left/right border 属性，包括 width, color, style | [待确认] | 边框样式映射复杂 |
| `w:pPr/w:shd` | `style:paragraph-properties/@fo:background-color` | `fill` 颜色 -> background-color | [空白] | |
