from .invdashboard_service import InventoryDashboardService
#from .rtsdashboard_service import RTSDashboardService
from .invoperation_service import InventoryOperationService
from .invmanagement_service import InventoryManagementService
from .rtsmanagement_service import RTSManagementService
from .admin_service import AdminService

class ServiceContainer:

    def __init__(self):
        self.inventory_dashboard = InventoryDashboardService()
        #self.rts_dashboard = RTSDashboardService(session)
        self.inventory_operation = InventoryOperationService()
        self.inventory_management = InventoryManagementService()
        self.rts_management = RTSManagementService()
        self.admin_panel = AdminService()
