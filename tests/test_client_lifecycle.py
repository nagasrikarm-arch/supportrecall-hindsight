import unittest
from unittest.mock import Mock, patch

import app


class ClientLifecycleTests(unittest.TestCase):
    def test_service_factory_creates_a_fresh_sdk_client_each_call(self):
        clients = []

        def create_client(settings):
            client = Mock()
            clients.append(client)
            return client

        with patch.object(app, "create_hindsight_client", side_effect=create_client):
            first = app.get_cached_service("key", "https://example.test", "supportrecall")
            second = app.get_cached_service("key", "https://example.test", "supportrecall")

        self.assertIsNot(first, second)
        self.assertIs(first.client, clients[0])
        self.assertIs(second.client, clients[1])
        self.assertIsNot(first.client, second.client)


if __name__ == "__main__":
    unittest.main()
