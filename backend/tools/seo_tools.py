"""SEO & Marketing Tools"""
from .base import BaseTool

class MetaTagGeneratorTool(BaseTool):
    async def execute(self, **params):
        title = params.get('title', '')
        desc = params.get('description', '')
        keywords = params.get('keywords', '')
        return {
            "meta_tags": f'<meta name="description" content="{desc}">\n<meta name="keywords" content="{keywords}">\n<title>{title}</title>',
            "og_tags": f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">'
        }

class SitemapGeneratorTool(BaseTool):
    async def execute(self, **params):
        urls = params.get('urls', [])  # List of URLs
        sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        for url in urls:
            sitemap += f'  <url><loc>{url}</loc><changefreq>daily</changefreq></url>\n'
        sitemap += '</urlset>'
        return {"sitemap": sitemap}

class RobotsGeneratorTool(BaseTool):
    async def execute(self, **params):
        allow_all = params.get('allow_all', True)
        sitemap_url = params.get('sitemap_url', '')
        robots = f"User-agent: *\n{'Allow' if allow_all else 'Disallow'}: /"
        if sitemap_url:
            robots += f"\nSitemap: {sitemap_url}"
        return {"robots_txt": robots}

class KeywordDensityTool(BaseTool):
    async def execute(self, **params):
        text = params.get('text', '')
        words = text.lower().split()
        word_count = {}
        for word in words:
            if len(word) > 3:
                word_count[word] = word_count.get(word, 0) + 1
        sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)[:10]
        return {"top_keywords": [{'word': w, 'count': c, 'density': f"{c/len(words)*100:.2f}%"} for w, c in sorted_words]}

class BacklinkCheckerTool(BaseTool):
    async def execute(self, **params):
        domain = params.get('domain', '')
        return {"domain": domain, "backlinks": "Mock: 1,234", "referring_domains": "Mock: 567", "note": "Real implementation needs API"}

class PageSpeedAnalyzerTool(BaseTool):
    async def execute(self, **params):
        url = params.get('url', '')
        return {"url": url, "load_time": "Mock: 2.3s", "score": "Mock: 85/100", "recommendations": ["Optimize images", "Minify CSS", "Enable caching"]}

class SchemaMarkupGeneratorTool(BaseTool):
    async def execute(self, **params):
        schema_type = params.get('type', 'Article')
        name = params.get('name', '')
        return {"schema": f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"{schema_type}","name":"{name}"}}</script>'}

class OpenGraphGeneratorTool(BaseTool):
    async def execute(self, **params):
        title = params.get('title', '')
        description = params.get('description', '')
        image = params.get('image', '')
        return {"og_tags": f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{description}">\n<meta property="og:image" content="{image}">'}

class TwitterCardGeneratorTool(BaseTool):
    async def execute(self, **params):
        title = params.get('title', '')
        description = params.get('description', '')
        return {"twitter_card": f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{title}">\n<meta name="twitter:description" content="{description}">'}

class CanonicalURLGeneratorTool(BaseTool):
    async def execute(self, **params):
        url = params.get('url', '')
        return {"canonical_tag": f'<link rel="canonical" href="{url}" />'}
