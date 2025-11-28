# 字段映射表规范

| C++ 函数 (Function) | OOXML 属性 (XPath/Element) | ODT 属性 (XPath/Element) | 转换逻辑 (Code Logic) | 涉及测试文件 (Test Files) | 状态 (Status) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ProcessParaProps` | `w:pPr/w:jc` | `fo:text-align` | Direct map: left/right/center/justify | `61364.odt` | [通过] |

## 说明
- **C++ 函数**: 执行转换的具体函数名。
- **OOXML 属性**: 目标 OOXML 属性。
- **ODT 属性**: 源 ODF 属性。
- **转换逻辑**: 描述代码中的转换规则。
- **涉及测试文件**: 包含该属性的 ODT/ODS/ODP 测试文件。
- **状态**: `[通过]`, `[待确认]`, `[无测试]`.
