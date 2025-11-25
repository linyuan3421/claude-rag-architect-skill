# 步骤 4: 审计与交付 (Audit & Delivery)

在交付前，对照 `patterns/anti-patterns.md` 进行代码审查。

## 1. 鲁棒性检查
- [ ] **空结果处理**: 检索结果为空时，是否有兜底回复？
- [ ] **API 重试**: 关键 API 调用是否包裹了 `retry` 装饰器？
- [ ] **环境隔离**: API Key 是否全部通过 `os.getenv` 获取？

## 2. 性能检查
- [ ] **Token 控制**: 是否限制了 History 和 Context 的长度？
- [ ] **流式响应**: 生成函数是否正确使用了 `yield`？

## 3. 交付
输出完整的项目文件结构和代码。