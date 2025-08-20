import cherrypy
class MyApp:
    @cherrypy.expose
    def text(self):
        return "This is a plain text response!"
    @cherrypy.expose
    def html(self):
        return """
        <!DOCTYPE html>
        <html>
        <head>
        <title>CherryPy HTML Page</title>
        </head>
        <body>
            <h1>Welcome to CherryPy!</h1>
            <p>This is an HTML page served by CherryPy.</p>
            </body>
            </html>
            """
    @cherrypy.expose
    def external_html(self):
        try:
            return open('external_page.html').read()
        except FileNotFoundError:
             return "Error: external_page.html not found."
    if __name__ == '__main__':
            cherrypy.quickstart(MyApp())