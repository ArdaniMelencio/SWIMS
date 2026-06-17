from .invdashboard_service import InventoryDashboardService

class ServiceContainer:

    def __init__(self, session):
        self.inventory_dashboard = InventoryDashboardService(session)