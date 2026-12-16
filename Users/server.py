import json
import re
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from contextlib import closing

def open_server(path="users.db", port=8080):
    with closing(sqlite3.connect(path)) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS User(
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            Login TEXT NOT NULL UNIQUE COLLATE NOCASE,
            PassHash TEXT NOT NULL CHECK(length(PassHash)=64))""")
    server = HTTPServer(("127.0.0.1", port), Handler)
    server.path = path
    return server

class Handler(BaseHTTPRequestHandler):
    def send(self, code, obj):
        data = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def fields(self):
        size = int(self.headers.get("Content-Length","0"))
        if self.headers.get_content_type() != "application/json" or not 0 < size <= 4096:
            raise ValueError()
        data = json.loads(self.rfile.read(size))
        if not isinstance(data, dict) or set(data) != {"Login","PassHash"}:
            raise ValueError()
        login, digest = data["Login"], data["PassHash"]
        if not isinstance(login,str) or not re.fullmatch(r"[a-zA-Z0-9_]{3,32}",login):
            raise ValueError()
        if not isinstance(digest,str) or not re.fullmatch(r"[0-9a-fA-F]{64}",digest):
            raise ValueError()
        return login, digest.lower()

    def handle_api(self):
        create = self.command == "POST"
        match = re.fullmatch(r"/user/([1-9][0-9]{0,17})",self.path)
        if (create and self.path != "/user") or (not create and not match):
            return self.send(404, {"error":"route"})
        try:
            with closing(sqlite3.connect(self.server.path)) as db:
                with db:
                    if create:
                        login, digest = self.fields()
                        key = db.execute("INSERT INTO User(Login,PassHash) VALUES(?,?)",
                                         (login,digest)).lastrowid
                    else:
                        key = int(match[1])
                        row = db.execute("SELECT Login FROM User WHERE Id=?", (key,)).fetchone()
                        if row is None:
                            return self.send(404, {"error":"missing"})
                        login = row[0]
                        if self.command == "PUT":
                            login, digest = self.fields()
                            db.execute("UPDATE User SET Login=?, PassHash=? WHERE Id=?",
                                       (login,digest,key))
                        elif self.command == "DELETE":
                            db.execute("DELETE FROM User WHERE Id=?", (key,))
            if self.command == "DELETE":
                return self.send(200, {"deleted":key})
            self.send(201 if create else 200, {"Id":key,"Login":login})
        except (ValueError, RecursionError):
            self.send(400, {"error":"invalid input"})
        except sqlite3.IntegrityError:
            self.send(409, {"error":"duplicate login"})
        except sqlite3.Error:
            self.send(500, {"error":"database"})

    do_POST = do_GET = do_PUT = do_DELETE = handle_api

if __name__ == "__main__":
    with open_server() as api:
        api.serve_forever()
