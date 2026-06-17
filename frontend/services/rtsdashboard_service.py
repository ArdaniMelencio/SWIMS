import requests

class RTSDashboardService:
    def __init__(self, session):
        self.session = session

    def rts_rate(self):
        return {
            "Shopify": 155,
            "Shopee": 255,
            "Lazada": 122
        }
        
    def daily_rts(self):
        pass

    def weekly_rts(self):
        pass

    def monthly_rts(self):
        pass