from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import parse_qs, urlparse


HOST = "127.0.0.1"
PORT = 8000
VALID_TOKEN = "local-demo-token"

bookings = {
    1: {
        "firstname": "FantianSleeping",
        "lastname": "DemoUser",
        "totalprice": 199,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-06-01",
            "checkout": "2026-06-05",
        },
        "additionalneeds": "Breakfast",
    }
}
next_booking_id = 2


class BookingHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path, _ = self._path_and_query()

        if path == "/ping":
            self._send_text(201, "Created")
            return

        if path == "/booking":
            self._send_json(200, [{"bookingid": booking_id} for booking_id in bookings])
            return

        booking_id = self._booking_id_from_path(path)
        if booking_id is not None:
            booking = bookings.get(booking_id)
            if booking is None:
                self._send_text(404, "Not Found")
                return
            self._send_json(200, booking)
            return

        self._send_text(404, "Not Found")

    def do_POST(self):
        global next_booking_id

        path, _ = self._path_and_query()
        body = self._read_json_body()

        if path == "/auth":
            if body.get("username") == "admin" and body.get("password") == "password123":
                self._send_json(200, {"token": VALID_TOKEN})
            else:
                self._send_json(200, {"reason": "Bad credentials"})
            return

        if path == "/booking":
            if not self._is_valid_booking(body):
                self._send_json(400, {"reason": "Invalid booking data"})
                return
            booking_id = next_booking_id
            bookings[booking_id] = body
            next_booking_id += 1
            self._send_json(200, {"bookingid": booking_id, "booking": body})
            return

        self._send_text(404, "Not Found")

    def do_PUT(self):
        path, _ = self._path_and_query()
        booking_id = self._booking_id_from_path(path)
        if booking_id is None:
            self._send_text(404, "Not Found")
            return
        if not self._has_valid_token():
            self._send_text(403, "Forbidden")
            return

        body = self._read_json_body()
        if not self._is_valid_booking(body):
            self._send_json(400, {"reason": "Invalid booking data"})
            return
        if booking_id not in bookings:
            self._send_text(404, "Not Found")
            return

        bookings[booking_id] = body
        self._send_json(200, bookings[booking_id])

    def do_PATCH(self):
        path, _ = self._path_and_query()
        booking_id = self._booking_id_from_path(path)
        if booking_id is None:
            self._send_text(404, "Not Found")
            return
        if not self._has_valid_token():
            self._send_text(403, "Forbidden")
            return
        if booking_id not in bookings:
            self._send_text(404, "Not Found")
            return

        body = self._read_json_body()
        bookings[booking_id].update(body)
        self._send_json(200, bookings[booking_id])

    def do_DELETE(self):
        path, _ = self._path_and_query()
        booking_id = self._booking_id_from_path(path)
        if booking_id is None:
            self._send_text(404, "Not Found")
            return
        if not self._has_valid_token():
            self._send_text(403, "Forbidden")
            return
        if booking_id not in bookings:
            self._send_text(404, "Not Found")
            return

        del bookings[booking_id]
        self._send_text(201, "Created")

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args))

    def _path_and_query(self):
        parsed = urlparse(self.path)
        return parsed.path, parse_qs(parsed.query)

    def _booking_id_from_path(self, path):
        parts = path.strip("/").split("/")
        if len(parts) == 2 and parts[0] == "booking" and parts[1].isdigit():
            return int(parts[1])
        return None

    def _read_json_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if length == 0:
            return {}
        raw_body = self.rfile.read(length).decode("utf-8")
        try:
            return json.loads(raw_body)
        except json.JSONDecodeError:
            return {}

    def _has_valid_token(self):
        cookie = self.headers.get("Cookie", "")
        return f"token={VALID_TOKEN}" in cookie

    def _is_valid_booking(self, data):
        required_fields = ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"]
        if not all(field in data for field in required_fields):
            return False
        if not isinstance(data.get("totalprice"), int):
            return False
        if not isinstance(data.get("depositpaid"), bool):
            return False
        dates = data.get("bookingdates", {})
        return "checkin" in dates and "checkout" in dates

    def _send_json(self, status_code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_text(self, status_code, text):
        body = text.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), BookingHandler)
    print(f"Local booking API running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop.")
    server.serve_forever()
