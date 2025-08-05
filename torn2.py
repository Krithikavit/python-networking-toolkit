#!/usr/bin/env python
# Python Network Programming Cookbook, Second Edition -- Chapter - 3
# This program is optimized for Python 3.5.2.
# It may run on any other version with/without modifications.

import argparse
import datetime
import tornado.httpserver
import tornado.ioloop
import tornado.web
import asyncio  # Import asyncio for asynchronous sleep functionality
from tornado import gen

# AsyncUser class that simulates async requests
class AsyncUser(object):
    async def req1(self):
        # Use asyncio.sleep for a non-blocking delay
        await asyncio.sleep(0.1)  # Delay for 0.1 seconds
        result = datetime.datetime.utcnow()
        return result

    async def req2(self):
        await asyncio.sleep(0.2)  # Delay for 0.2 seconds
        result = datetime.datetime.utcnow()
        return result

# Tornado web application
class Application(tornado.web.Application):
    def __init__(self):
        handlers = [
            (r"/", UserHandler),  # Define route to UserHandler
        ]
        tornado.web.Application.__init__(self, handlers)

# UserHandler that will handle HTTP GET requests
class UserHandler(tornado.web.RequestHandler):
    async def get(self):
        user = AsyncUser()
        
        # Using 'await' to make asynchronous calls to req1 and req2
        response1 = await user.req1()
        response2 = await user.req2()
        
        # Log the results (you can remove this if you don't want to log)
        print("response1,2: %s %s" % (response1, response2))
        
        # Send an empty HTML page as the response
        self.set_header("Content-Type", "text/html")
        self.write("<html><body></body></html>")
        self.finish()

# Main function to start the server
def main(port):
    http_server = tornado.httpserver.HTTPServer(Application())
    print("Server listening at Port: ", port)
    http_server.listen(port)
    tornado.ioloop.IOLoop.instance().start()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Async Server Example')
    parser.add_argument('--port', action="store", dest="port", type=int, required=True)
    given_args = parser.parse_args()
    port = given_args.port
    main(port)
