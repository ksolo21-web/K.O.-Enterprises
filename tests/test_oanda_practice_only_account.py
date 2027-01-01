"""Practice-only account resolver tests: no real HTTP requests."""
import io
import json
import unittest
from urllib.error import HTTPError
from experiments.oanda_demo.practice_only_account import resolve_practice_only
from experiments.oanda_demo.lab import LabError

class FakeResponse:
    def __init__(self, data):
        self.data=io.BytesIO(json.dumps(data).encode())
    def __enter__(self): return self
    def __exit__(self, *args): self.data.close()
    def read(self, size=-1): return self.data.read(size)

class FakeOpener:
    def __init__(self, fail=False):
        self.urls=[]
        self.fail=fail
    def open(self, request, timeout=0):
        self.urls.append(request.full_url)
        if self.fail:
            raise HTTPError(request.full_url,401,"Unauthorized",{},None)
        return FakeResponse({"accounts":[{"id":"101-001-1234567-001"}]})

class PracticeOnlyTests(unittest.TestCase):
    def test_valid_practice_only(self):
        opener=FakeOpener()
        self.assertEqual(resolve_practice_only("token","101-001-1234567-001",opener=opener),"101-001-1234567-001")
        self.assertEqual(len(opener.urls),1)
        self.assertTrue(opener.urls[0].startswith("https://api-fxpractice.oanda.com/"))
    def test_practice_401_does_not_try_live(self):
        opener=FakeOpener(fail=True)
        with self.assertRaises(LabError):
            resolve_practice_only("token","101-001-1234567-001",opener=opener)
        self.assertEqual(len(opener.urls),1)
        self.assertNotIn("api-fxtrade",opener.urls[0])
    def test_wrong_account_fails(self):
        opener=FakeOpener()
        with self.assertRaises(LabError):
            resolve_practice_only("token","101-001-1234567-999",opener=opener)
        self.assertEqual(len(opener.urls),1)
    def test_bad_token_fails_before_network(self):
        opener=FakeOpener()
        with self.assertRaises(LabError):
            resolve_practice_only("invalid token","101-001-1234567-001",opener=opener)
        self.assertFalse(opener.urls)

if __name__=="__main__":
    unittest.main()
