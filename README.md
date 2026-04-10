# OpenClaw SEO Optimizer

一个用于OpenClaw平台的SEO分析与优化建议工具。

## 功能特性

- 🌐 网站SEO综合分析
- 📊 8个维度的详细评分
- 🤖 AI驱动的优化建议
- 🎯 支持自定义大模型API配置
- 📋 美观的Markdown格式报告

## 分析维度

1. **标题优化** - 分析页面标题的长度、关键词使用等
2. **Meta标签** - 检查描述、关键词等meta标签
3. **关键词优化** - 分析关键词密度和分布
4. **内容质量** - 评估内容长度和质量
5. **精选摘要** - 分析页面是否适合生成精选摘要
6. **内部链接** - 检查内部链接结构
7. **技术SEO** - 分析HTTPS状态等技术指标
8. **高级SEO** - 检查robots.txt、sitemap等

## 安装方法

### 方法1：直接复制技能文件

1. 将 `seo_optimizer.py` 文件复制到OpenClaw的技能目录
2. 配置环境变量（见下方配置部分）
3. 重启OpenClaw服务

### 方法2：通过OpenClaw技能管理器

1. 在OpenClaw技能管理器中添加技能
2. 输入技能URL：`https://github.com/yourusername/openclaw-seo-optimizer`
3. 配置环境变量

## 配置

需要设置以下环境变量：

### 必需配置

```bash
# 大模型API配置（选择一个）
# 选项1: DeepSeek API
DEEPSEEK_API_KEY=your_deepseek_api_key
DEEPSEEK_BASE_URL=https://api.deepseek.com

# 或选项2: OpenAI API
OPENAI_API_KEY=your_openai_api_key
OPENAI_BASE_URL=https://api.openai.com/v1

# 或选项3: 其他兼容OpenAI格式的API
CUSTOM_API_KEY=your_custom_api_key
CUSTOM_API_BASE_URL=https://your-api-endpoint
CUSTOM_API_MODEL=your-model-name
```

### 可选配置

```bash
# 超时设置（默认30秒）
SEO_ANALYSIS_TIMEOUT=30

# 代理设置（如果需要）
HTTP_PROXY=http://proxy.example.com:8080
HTTPS_PROXY=https://proxy.example.com:8080
```

## 使用方法

在OpenClaw支持的聊天应用中发送命令：

```
分析网站 https://example.com
```

或：

```
SEO分析 seo028.net
```

技能会返回完整的SEO分析报告，包括总体评分、详细得分和AI建议。

## 示例输出

```
📊 **SEO分析报告**

🌐 **网站**: https://example.com
📝 **标题**: Example Domain

## 总体评分
⭐ **总分**: 85/100

## 详细得分
- **标题优化**: 90/100
- **Meta标签**: 80/100
- **关键词优化**: 75/100
- **内容质量**: 85/100
- **精选摘要**: 80/100
- **内部链接**: 90/100
- **技术SEO**: 85/100
- **高级SEO**: 80/100

## AI智能建议
1. **标题优化**: 建议在标题中包含更多目标关键词，提高搜索相关性
2. **内容质量**: 增加页面内容长度，确保至少300字以上的高质量内容
3. **Meta标签**: 优化meta描述，确保包含目标关键词且长度在150-160字符之间
```

## 技术实现

- **异步处理**: 使用 `asyncio` 和 `aiohttp` 进行异步HTTP请求
- **错误处理**: 完善的错误捕获和处理机制
- **SEO分析**: 基于HTML内容的综合分析
- **AI集成**: 支持多种大模型API
- **格式化输出**: 美观的Markdown格式报告

## 依赖

```bash
# 安装依赖
pip install aiohttp beautifulsoup4
```

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License
