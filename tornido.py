import argparse
import asyncio
import aiohttp
import logging

# Set up logging for better visibility
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger()

# Function to handle the HTTP request
async def fetch_url(url):
    async with aiohttp.ClientSession() as session:
        try:
            logger.info(f"Sending request to {url}")
            async with session.get(url) as response:
                if response.status == 200:
                    content = await response.text()
                    logger.info(f"Response: {content[:200]}...")  # Print only first 200 chars
                else:
                    logger.error(f"Failed to fetch URL, status code: {response.status}")
        except Exception as e:
            logger.error(f"Error occurred: {e}")

# Function to run the server and call fetch_url asynchronously
def run_server(url):
    loop = asyncio.get_event_loop()
    loop.run_until_complete(fetch_url(url))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Async HTTP Client with aiohttp')
    parser.add_argument('--url', action="store", dest="url", type=str, required=True)
    given_args = parser.parse_args()
    url = given_args.url

    run_server(url)
