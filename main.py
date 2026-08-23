#!/usr/bin/env python3
"""Main entry point for LinkedIn Lead Generator scraper."""
import asyncio
from scraper import Scraper

async def main():
    scraper = Scraper()
    try:
        data = await scraper.fetch('https://linkedin.com')
        print(data)
    except Exception as error:
        print(f'Error: {error}')

if __name__ == '__main__':
    asyncio.run(main())