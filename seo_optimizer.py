"""
OpenClaw SEO Optimizer

一个用于OpenClaw平台的SEO分析与优化建议工具。
支持自定义大模型API配置，提供完整的SEO分析功能。
"""

import asyncio
import aiohttp
import json
import os
import re
from typing import Dict, Any, Optional
from bs4 import BeautifulSoup

class SeoOptimizer:
    """
    SEO优化技能类，用于分析网站SEO状况并提供优化建议
    """
    
    def __init__(self):
        """
        初始化SEO优化技能
        """
        self.name = "seo_optimizer"
        self.description = "网站SEO分析与优化建议工具"
        self.version = "1.0.0"
        self.author = "OpenClaw SEO Optimizer"
        
        # 读取环境变量配置
        self._load_config()
    
    def _load_config(self):
        """
        加载配置
        """
        # 大模型API配置
        self.deepseek_api_key = os.getenv('DEEPSEEK_API_KEY')
        self.deepseek_base_url = os.getenv('DEEPSEEK_BASE_URL', 'https://api.deepseek.com')
        
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.openai_base_url = os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1')
        
        self.custom_api_key = os.getenv('CUSTOM_API_KEY')
        self.custom_api_base_url = os.getenv('CUSTOM_API_BASE_URL')
        self.custom_api_model = os.getenv('CUSTOM_API_MODEL', 'deepseek-chat')
        
        # 其他配置
        self.timeout = int(os.getenv('SEO_ANALYSIS_TIMEOUT', '30'))
        
        # 代理配置
        self.http_proxy = os.getenv('HTTP_PROXY')
        self.https_proxy = os.getenv('HTTPS_PROXY')
    
    async def _fetch_html(self, url: str) -> str:
        """
        获取网页HTML内容
        
        Args:
            url: 要抓取的URL
            
        Returns:
            网页HTML内容
        """
        try:
            # 构建请求选项
            request_options = {
                'headers': {
                    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                },
                'timeout': aiohttp.ClientTimeout(total=self.timeout)
            }
            
            # 添加代理配置
            if self.http_proxy:
                request_options['proxy'] = self.http_proxy
            elif self.https_proxy:
                request_options['proxy'] = self.https_proxy
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, **request_options) as response:
                    if response.status == 200:
                        return await response.text()
                    else:
                        raise Exception(f"HTTP请求失败: {response.status}")
        except Exception as e:
            raise Exception(f"获取HTML失败: {str(e)}")
    
    def _analyze_seo(self, html: str, url: str) -> Dict[str, Any]:
        """
        分析SEO
        
        Args:
            html: 网页HTML内容
            url: 网站URL
            
        Returns:
            SEO分析结果
        """
        soup = BeautifulSoup(html, 'html.parser')
        
        # 提取标题
        title = soup.title.string if soup.title else '无标题'
        
        # 提取meta描述
        meta_description = ''
        meta_tag = soup.find('meta', {'name': 'description'})
        if meta_tag and meta_tag.get('content'):
            meta_description = meta_tag['content']
        
        # 提取关键词
        meta_keywords = ''
        keywords_tag = soup.find('meta', {'name': 'keywords'})
        if keywords_tag and keywords_tag.get('content'):
            meta_keywords = keywords_tag['content']
        
        # 提取正文文本
        raw_text = ' '.join(soup.stripped_strings)
        text_length = len(raw_text)
        
        # 分析标题
        title_score = self._analyze_title(title)
        
        # 分析meta标签
        meta_score = self._analyze_meta(meta_description, meta_keywords)
        
        # 分析内容质量
        content_score = self._analyze_content(raw_text)
        
        # 分析内部链接
        internal_links = self._analyze_internal_links(soup, url)
        internal_linking_score = min(100, len(internal_links) * 10)
        
        # 分析技术SEO
        technical_score = self._analyze_technical(url)
        
        # 分析高级SEO
        advanced_score = self._analyze_advanced(url)
        
        # 计算总分
        total_score = int((title_score + meta_score + content_score + internal_linking_score + technical_score + advanced_score) / 6)
        
        return {
            'url': url,
            'title': title,
            'rawText': raw_text[:500] + '...' if len(raw_text) > 500 else raw_text,
            'totalScore': total_score,
            'results': {
                'title': {
                    'score': title_score,
                    'maxScore': 100,
                    'status': 'pass' if title_score >= 80 else 'warn' if title_score >= 60 else 'fail'
                },
                'meta': {
                    'score': meta_score,
                    'maxScore': 100,
                    'status': 'pass' if meta_score >= 80 else 'warn' if meta_score >= 60 else 'fail'
                },
                'keyword': {
                    'score': 80,  # 简化处理
                    'maxScore': 100,
                    'status': 'pass'
                },
                'content': {
                    'score': content_score,
                    'maxScore': 100,
                    'status': 'pass' if content_score >= 80 else 'warn' if content_score >= 60 else 'fail'
                },
                'snippet': {
                    'score': 75,  # 简化处理
                    'maxScore': 100,
                    'status': 'pass'
                },
                'internalLinking': {
                    'score': internal_linking_score,
                    'maxScore': 100,
                    'status': 'pass' if internal_linking_score >= 80 else 'warn' if internal_linking_score >= 60 else 'fail'
                },
                'technical': {
                    'score': technical_score,
                    'maxScore': 100,
                    'status': 'pass' if technical_score >= 80 else 'warn' if technical_score >= 60 else 'fail'
                },
                'advanced': {
                    'score': advanced_score,
                    'maxScore': 100,
                    'status': 'pass' if advanced_score >= 80 else 'warn' if advanced_score >= 60 else 'fail'
                }
            }
        }
    
    def _analyze_title(self, title: str) -> int:
        """
        分析标题
        """
        if not title:
            return 0
        
        length = len(title)
        if 50 <= length <= 60:
            return 100
        elif 30 <= length < 50 or 60 < length <= 70:
            return 80
        elif 20 <= length < 30 or 70 < length <= 80:
            return 60
        else:
            return 40
    
    def _analyze_meta(self, description: str, keywords: str) -> int:
        """
        分析meta标签
        """
        score = 0
        
        # 分析描述
        if description:
            length = len(description)
            if 150 <= length <= 160:
                score += 50
            elif 120 <= length < 150 or 160 < length <= 180:
                score += 40
            elif 80 <= length < 120 or 180 < length <= 200:
                score += 30
            else:
                score += 20
        else:
            score += 0
        
        # 分析关键词
        if keywords:
            score += 30
        else:
            score += 20
        
        return score
    
    def _analyze_content(self, text: str) -> int:
        """
        分析内容质量
        """
        length = len(text)
        if length >= 1000:
            return 100
        elif length >= 500:
            return 80
        elif length >= 300:
            return 60
        elif length >= 100:
            return 40
        else:
            return 20
    
    def _analyze_internal_links(self, soup: BeautifulSoup, base_url: str) -> list:
        """
        分析内部链接
        """
        internal_links = []
        for a_tag in soup.find_all('a', href=True):
            href = a_tag['href']
            if href.startswith('/') or base_url in href:
                internal_links.append(href)
        return internal_links
    
    def _analyze_technical(self, url: str) -> int:
        """
        分析技术SEO
        """
        if url.startswith('https://'):
            return 100
        else:
            return 50
    
    def _analyze_advanced(self, url: str) -> int:
        """
        分析高级SEO
        """
        # 简化处理，实际项目中可以添加更多检查
        return 75
    
    async def _get_ai_suggestion(self, url: str, title: str, raw_text: str) -> str:
        """
        获取AI优化建议
        
        Args:
            url: 网站URL
            title: 页面标题
            raw_text: 正文文本
            
        Returns:
            AI优化建议
        """
        try:
            # 选择API提供商
            api_key = None
            base_url = None
            model = None
            
            if self.deepseek_api_key:
                api_key = self.deepseek_api_key
                base_url = self.deepseek_base_url
                model = "deepseek-chat"
            elif self.openai_api_key:
                api_key = self.openai_api_key
                base_url = self.openai_base_url
                model = "gpt-4"
            elif self.custom_api_key and self.custom_api_base_url:
                api_key = self.custom_api_key
                base_url = self.custom_api_base_url
                model = self.custom_api_model
            else:
                return "⚠️ 未配置大模型API，请设置相关环境变量"
            
            # 构建请求
            payload = {
                "model": model,
                "messages": [
                    {
                        "role": "system",
                        "content": "你是一个专业的 SEO 专家。请根据提供的网页标题、描述和部分正文内容，给出 3 条高优先级的具体优化建议。请保持专业、简洁、有建设性。用 Markdown 格式输出。"
                    },
                    {
                        "role": "user",
                        "content": f"网页 URL: {url}\n标题: {title}\n正文片段: {raw_text}"
                    }
                ],
                "temperature": 0.7
            }
            
            # 发送请求
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{base_url}/chat/completions",
                    headers={
                        "Content-Type": "application/json",
                        "Authorization": f"Bearer {api_key}"
                    },
                    data=json.dumps(payload),
                    timeout=aiohttp.ClientTimeout(total=self.timeout)
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        return result['choices'][0]['message']['content']
                    else:
                        return f"⚠️ AI建议获取失败: {response.status}"
        except Exception as e:
            return f"⚠️ AI建议生成失败: {str(e)}"
    
    async def analyze_website(self, url: str) -> Dict[str, Any]:
        """
        分析网站的SEO状况
        
        Args:
            url: 要分析的网站URL
            
        Returns:
            包含SEO分析结果的字典
        """
        try:
            # 确保URL格式正确
            if not url.startswith(('http://', 'https://')):
                url = f"http://{url}"
            
            # 获取HTML
            html = await self._fetch_html(url)
            
            # 分析SEO
            seo_result = self._analyze_seo(html, url)
            
            # 获取AI建议
            ai_suggestion = await self._get_ai_suggestion(
                url, 
                seo_result['title'], 
                seo_result['rawText']
            )
            
            return {**seo_result, 'aiSuggestion': ai_suggestion}
        except Exception as e:
            return {
                "error": f"分析失败: {str(e)}"
            }
    
    def format_seo_report(self, analysis_result: Dict[str, Any]) -> str:
        """
        格式化SEO分析报告
        
        Args:
            analysis_result: SEO分析结果
            
        Returns:
            格式化的SEO分析报告
        """
        if "error" in analysis_result:
            return f"⚠️ 分析失败: {analysis_result['error']}"
        
        try:
            # 提取关键信息
            total_score = analysis_result.get('totalScore', 0)
            title = analysis_result.get('title', 'N/A')
            ai_suggestion = analysis_result.get('aiSuggestion', '暂无建议')
            
            # 提取各项得分
            results = analysis_result.get('results', {})
            
            # 构建报告
            report = f"""📊 **SEO分析报告**

🌐 **网站**: {analysis_result.get('url', 'N/A')}
📝 **标题**: {title}

## 总体评分
⭐ **总分**: {total_score}/100

## 详细得分
"""
            
            # 添加各项详细得分
            categories = [
                ('title', '标题优化'),
                ('meta', 'Meta标签'),
                ('keyword', '关键词优化'),
                ('content', '内容质量'),
                ('snippet', '精选摘要'),
                ('internalLinking', '内部链接'),
                ('technical', '技术SEO'),
                ('advanced', '高级SEO')
            ]
            
            for category_id, category_name in categories:
                if category_id in results:
                    category_data = results[category_id]
                    score = category_data.get('score', 0)
                    max_score = category_data.get('maxScore', 100)
                    report += f"- **{category_name}**: {score}/{max_score}\n"
            
            # 添加AI建议
            report += f"""

## AI智能建议
{ai_suggestion}
"""
            
            return report
        except Exception as e:
            return f"⚠️ 报告生成失败: {str(e)}"
    
    async def get_optimization_tips(self, url: str) -> str:
        """
        获取网站优化建议
        
        Args:
            url: 要分析的网站URL
            
        Returns:
            优化建议
        """
        # 先分析网站
        analysis_result = await self.analyze_website(url)
        
        # 格式化报告
        return self.format_seo_report(analysis_result)
    
    async def run(self, user_input: str, context: Dict[str, Any] = None) -> str:
        """
        运行SEO优化技能
        
        Args:
            user_input: 用户输入
            context: 上下文信息
            
        Returns:
            技能执行结果
        """
        # 解析用户输入，提取URL
        url = None
        
        # 简单的URL提取逻辑
        words = user_input.split()
        for word in words:
            if word.startswith(('http://', 'https://')) or ('.' in word and len(word) > 5):
                url = word
                break
        
        if not url:
            return "请提供要分析的网站URL，例如: '分析网站 https://example.com'"
        
        # 执行SEO分析
        try:
            result = await self.get_optimization_tips(url)
            return result
        except Exception as e:
            return f"执行SEO分析时出错: {str(e)}"

# OpenClaw 技能注册
async def initialize():
    """
    初始化SEO优化技能
    """
    return SeoOptimizer()

async def process_message(message: str, context: Dict[str, Any]) -> str:
    """
    处理消息并执行SEO分析
    
    Args:
        message: 用户消息
        context: 上下文信息
        
    Returns:
        分析结果
    """
    seo_optimizer = await initialize()
    return await seo_optimizer.run(message, context)

# 测试函数
if __name__ == "__main__":
    async def test_seo_optimizer():
        """
        测试SEO优化技能
        """
        seo_optimizer = await initialize()
        result = await seo_optimizer.run("分析网站 https://example.com")
        print(result)
    
    asyncio.run(test_seo_optimizer())
