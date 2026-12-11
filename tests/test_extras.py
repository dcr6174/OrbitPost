import unittest, base64
from urllib.parse import urlsplit, parse_qs
import extras
class ExtrasTests(unittest.TestCase):
    def test_media_rejects_invalid(self):
        with self.assertRaises(ValueError):
            extras.media_check({"type":"image/png","data":"YQ=="})
    def test_media_multipart(self):
        media=extras.media_check({"type":"image/png","data":base64.b64encode(b"\x89PNG\r\n\x1a\nexample").decode()})
        body, content_type=extras.multipart({"chat_id":"123"},"photo",media)
        self.assertIn(b'name="photo"',body)
        self.assertIn("multipart/form-data",content_type)
    def test_oauth_pkce(self):
        pending={}
        callback="http://127.0.0.1:8765/oauth/callback"
        query=parse_qs(urlsplit(extras.begin({"platform":"X","client_id":"test"},callback,pending)).query)
        self.assertEqual(query["code_challenge_method"],["S256"])
        self.assertEqual(query["redirect_uri"],[callback])
        self.assertNotIn("code_verifier",query)
        self.assertIn(query["state"][0],pending)
        with self.assertRaises(ValueError):
            extras.exchange(None,{},callback)
