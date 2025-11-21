import asyncio
import threading

async def report_thread(name):
    print(f"Task {name} running on thread: {threading.get_ident()}")
    await asyncio.sleep(0.1)  # Yield control
    print(f"Task {name} resumed on thread: {threading.get_ident()}")

async def main():
    print(f"Main running on thread: {threading.get_ident()}")
    # Run two tasks "concurrently"
    await asyncio.gather(report_thread("A"), report_thread("B"), report_thread("C"))

if __name__ == "__main__":
    asyncio.run(main())