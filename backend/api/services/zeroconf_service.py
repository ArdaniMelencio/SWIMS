from os import getenv
from asyncio import sleep
from shared.log_handler import LOG
from zeroconf.asyncio import AsyncZeroconf # type: ignore[misc]
from zeroconf import ServiceInfo           # type: ignore[misc] 

async def register_swims_service() -> None:
    
    ip_str = getenv("SWIMS_SERVER_IP", "127.0.0.1")
    port   = int(getenv("SWIMS_SERVER_PORT", "8000"))
    
    info = ServiceInfo(
        "_http._tcp.local.",
        "swims._http._tcp.local.",
        addresses=[ip_str],
        port=port,
        server="fastapi.local."
    )
    async with AsyncZeroconf() as zeroconf:
        await zeroconf.async_register_service(info)
        
        LOG.info(f"Service advertised as {info.name} on {ip_str}:{port}")
        
        await sleep(1000)
        
        
async def get_swims_service() -> ServiceInfo:
    
    async with AsyncZeroconf() as zero:
        service_info = await zero.async_get_service_info("_http._tcp.local.", "swims._http._tcp.local.")
    
    return service_info