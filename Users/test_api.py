from server import open_server
import hashlib, http.client, json, tempfile, threading, os, sqlite3
from contextlib import closing

def request(method, url, code, payload=None):
    con = http.client.HTTPConnection("127.0.0.1", api.server_port, timeout=5)
    con.request(method, url, json.dumps(payload) if payload else None,
                {"Content-Type":"application/json"})
    response = con.getresponse()
    data = json.loads(response.read())
    con.close()
    print(method, url, response.status, json.dumps(data))
    assert response.status == code and "PassHash" not in data
    return data

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "test.db")
    with open_server(path,0) as api:
        threading.Thread(target=api.serve_forever, daemon=True).start()
        try:
            user = {"Login":"example_user","PassHash":hashlib.sha256(b"demo").hexdigest()}
            assert request("POST","/user",201,user)["Id"] == 1
            request("POST","/user",409,dict(user,Login="EXAMPLE_USER"))
            request("POST","/user",400,{"Login":"bad","PassHash":"plain"})
            assert request("GET","/user/1",200)["Login"] == "example_user"
            user.update(Login="new_user",PassHash=hashlib.sha256(b"changed").hexdigest())
            request("PUT","/user/1",200,user)
            assert request("GET","/user/1",200)["Login"] == "new_user"
            with closing(sqlite3.connect(path)) as db:
                assert db.execute("SELECT PassHash FROM User").fetchone()[0] == user["PassHash"]
            request("DELETE","/user/1",200)
            request("GET","/user/1",404)
        finally:
            api.shutdown()
