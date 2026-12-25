import asyncio
import json
from datetime import datetime, timezone

active =  0

async def handle_client(reader, writer):
    global active

    if active >= 32:
        writer.close()
        return

    active += 1
    ip, port = writer.get_extra_info("peername")[:2]
    timestamp = datetime.now(timezone.utc).isoformat()

    try:
        data = await asyncio.wait_for(
            reader.read(1024), timeout=2
        )

        parts = data.split(b"\n", 1)[0].split()

        method = ""
        path = ""

        if len(parts) >= 2 and parts[0] in (
            b"GET", b"POST", b"HEAD", b"PUT", b"OPTIONS"
        ):
            method = parts[0].decode()
            path = parts[1].split(b"?")[0][:200].decode(
                errors="replace"
            )

        print(json.dumps({
            "time": timestamp,
            "ip": ip,
            "port": port,
            "method": method,
            "path": path
        }), flush=True)

        writer.write(
            b"HTTP/1.1 404 Not Found\r\n"
            b"Content-Length: 0\r\n"
            b"Connection: close\r\n\r\n"
        )

        await asyncio.wait_for(writer.drain(), timeout=2)

    except (TimeoutError, OSError):
        print(json.dumps({
            "time": timestamp,
            "ip": ip,
            "event": "connection"
        }), flush=True)

    finally:
        writer.close()
        active -= 1


async def main():
    server = await asyncio.start_server(
        handle_client, "0.0.0.0", 8080
    )

    print("Honeypot listening on port 8080", flush=True)

    async with server:
        await server.serve_forever()


asyncio.run(main())
