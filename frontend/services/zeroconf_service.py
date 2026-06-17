from zeroconf.asyncio import AsyncZeroconf

async def discover_swims_server():
    async with AsyncZeroconf() as zeroconf:

        service = await zeroconf.async_get_service_info(
            "_http._tcp.local.",
            "swims._http._tcp.local."
        )

        if service is None:
            return None

        ip = service.parsed_addresses()[0]

        if ip == "0.0.0.0":
            ip = "127.0.0.1"

        port = service.port

        return f"http://{ip}:{port}"