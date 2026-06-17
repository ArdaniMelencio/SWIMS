from .invdashboard_service import InventoryDashboardService
from .rtsdashboard_service import RTSDashboardService

class ServiceContainer:

    def __init__(self, session):
        self.inventory_dashboard = InventoryDashboardService(session)
        self.rts_dashboard = RTSDashboardService(session)