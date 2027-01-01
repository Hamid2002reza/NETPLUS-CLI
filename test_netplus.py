import unittest
from unittest.mock import patch, MagicMock
import NETPLUS

class TestNetPulse(unittest.TestCase):
    
    def test_scan_port_open(self):
        with patch('socket.create_connection') as mock_conn:
            mock_conn.return_value = MagicMock()
            self.assertTrue(NETPLUS.scan_port('example.com', 80))
    
    def test_scan_port_closed(self):
        with patch('socket.create_connection', side_effect=Exception):
            self.assertFalse(NETPLUS.scan_port('example.com', 9999))
    
    def test_resolve_dns_success(self):
        with patch('socket.gethostbyname', return_value='93.184.216.34'):
            result = NETPLUS.resolve_dns('example.com')
            self.assertEqual(result['ip'], '93.184.216.34')
    
    def test_http_health_check_success(self):
        with patch('urllib.request.urlopen') as mock_urlopen:
            mock_response = MagicMock()
            mock_response.status = 200
            mock_urlopen.return_value.__enter__.return_value = mock_response
            result = NETPLUS.http_health_check('example.com', 80, '/')
            self.assertTrue(result['healthy'])
            self.assertEqual(result['status'], 200)

if __name__ == '__main__':
    unittest.main()
