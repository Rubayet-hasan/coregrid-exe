import os, sys, webview

base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
html = os.path.join(base, "index.html")
webview.create_window(
    "CoreGrid // Console",
    f"file:///{html.replace(os.sep, '/')}",
    width=1100,
    height=700,
)
webview.start()