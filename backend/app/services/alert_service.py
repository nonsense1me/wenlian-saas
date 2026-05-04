# app/services/alert_service.py
from typing import Dict

class AlertService:
    async def send_dingtalk(self, webhook_url: str, title: str, content: str) -> bool:
        print(f"📢 钉钉预警: {title}")
        return True
    
    async def send_wecom(self, webhook_url: str, content: str) -> bool:
        print(f"📢 企业微信预警: {content[:50]}")
        return True
    
    def format_alert_message(self, review_text: str, sentiment: int, 
                             confidence: float, product_name: str = "") -> tuple:
        if sentiment <= 1:
            emoji = "🔴"
            level = "严重负面舆情"
        elif sentiment == 2:
            emoji = "🟡"
            level = "负面舆情预警"
        else:
            emoji = "🟢"
            level = "提醒"
        title = f"{emoji}{level}"
        content = f"商品: {product_name}\n情感: {sentiment}/5\n内容: {review_text[:100]}..."
        return title, content
    
    async def send_alert(self, webhook_urls: Dict[str, str], review_text: str,
                         sentiment: int, confidence: float, product_name: str = "") -> Dict[str, bool]:
        return {"dingtalk": True} if webhook_urls.get("dingtalk") else {}

alert_service = AlertService()